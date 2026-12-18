"""Synthetic populations for the Engaged California sortition denominator.

These rows are constructed for this test. They are not survey respondents,
and the counts are not estimates of a published report.
"""

from __future__ import annotations

RETIRED = "No, I'm retired or choose not to work"


def person(**kwargs):
    base = {
        "id": "x",
        "status": "published",
        "internal": False,
        "availability": "Yes",
        "region": "Bay Area",
        "age": "25-44",
        "gender": "Female",
        "work": "Yes, I work",
        "label": "pos",
        "has_label_row": True,
    }
    base.update(kwargs)
    return base


# Twelve people pass the eligibility predicates. Six do not.
# One more is not a draft, so the candidate predicate keeps the row even
# though the label model only classifies published responses.
ELIGIBLE = [
    person(id="A", age="18-24", gender="Female", label="pos"),
    person(id="B", age="18-24", gender="Female", label="neg"),
    person(id="C", age="18-24", gender="Male", label="mix"),
    person(id="D", age="25-44", gender="Female", label="pro"),
    person(id="E", age="25-44", gender="Male", label="anti"),
    person(id="F", age="25-44", gender="Female", label="neutral"),
    person(id="G", age="18-24", gender="Male", label="POS"),
    person(id="H", age="45-64", gender="Female", label="unclear"),
    person(id="I", age="45-64", gender="Male", label=None),
    person(id="J", age="65+", gender="Female", label=None, has_label_row=False),
    person(id="K", age="I don't want to say", gender="Female", label="pos"),
    person(id="L", age="25-44", gender=None, label="neg"),
]

INELIGIBLE = [
    person(id="M", age=None, label="pos"),
    person(id="N", age="Under 18", label="pos"),
    person(id="O", status="draft", label="pos"),
    person(id="P", availability="No", label="pos"),
    person(id="Q", region=None, label="pos"),
    person(id="R", work=RETIRED, label="pos"),
]

# publication_status <> 'draft' keeps this row. The label model does not,
# because it requires publication_status = 'published'.
STATUS_DRIFT = [
    person(id="S", status="archived", label=None, has_label_row=False),
]

EXACT_MAP = {"neutral": "mix", "pro": "pos", "anti": "neg"}
FOLDED_MAP = {
    "pos": "pos",
    "pro": "pos",
    "neg": "neg",
    "anti": "neg",
    "mix": "mix",
    "neutral": "mix",
}


def eligible(row: dict) -> bool:
    """Predicates in the candidates CTE, before any label join."""
    if row["id"] is None or row["status"] is None or row["status"] == "draft":
        return False
    if row["internal"]:
        return False
    if row["availability"] not in ("Yes", "Maybe"):
        return False
    if row["region"] is None:
        return False
    # NULL <> 'Under 18' is unknown, so a missing age is removed here.
    if row["age"] is None or row["age"] == "Under 18":
        return False
    if row["work"] is None or row["work"] in (RETIRED, "I don't want to say"):
        return False
    return True


def exact_mapped(raw):
    return EXACT_MAP.get(raw, raw)


def current_label(row: dict):
    """Label kept by the current WHERE, or None when the person is removed."""
    if not row["has_label_row"]:
        return None
    mapped = exact_mapped(row["label"])
    if mapped in ("pos", "neg", "mix"):
        return mapped
    return None


def coerce_to_mix(row: dict) -> str:
    """The comment's reading: an unexpected or missing label becomes mix."""
    if not row["has_label_row"]:
        return "mix"
    mapped = exact_mapped(row["label"])
    if mapped in ("pos", "neg", "mix"):
        return mapped
    return "mix"


def nonresponse_label(row: dict) -> str:
    """Known synonyms are kept. Every other label stays Non-response."""
    if not row["has_label_row"] or row["label"] is None or str(row["label"]).strip() == "":
        return "Non-response"
    return FOLDED_MAP.get(str(row["label"]).strip().lower(), "Non-response")


def age_group(age):
    if age is None or age == "I don't want to say":
        return "Non-response"
    return age


def gender_group(gender):
    if gender is None or gender == "I don't want to say (only)":
        return "Non-response"
    return gender


def pool(rows, label_of):
    """label_of returns a label, or None to drop the row."""
    kept = []
    for row in rows:
        if not eligible(row):
            continue
        label = label_of(row)
        if label is None:
            continue
        kept.append({**row, "stance": label, "age_group": age_group(row["age"]), "gender_group": gender_group(row["gender"])})
    return kept


def counts(rows, key):
    out = {}
    for row in rows:
        out[row[key]] = out.get(row[key], 0) + 1
    return out


def snowflake_round(value: float) -> int:
    """Snowflake ROUND half away from zero, for the integer target count."""
    if value >= 0:
        return int(value + 0.5)
    return int(value - 0.5)


def adjusted_target_pct(group_counts: dict, target_pct: dict) -> dict:
    """The formula in int_govocal_sortition_targets.sql."""
    total = sum(group_counts.values())
    nonresponse = group_counts.get("Non-response", 0)
    nonresponse_pct = (nonresponse / total) if total else 0.0
    adjusted = {}
    for answer in group_counts:
        if answer == "Non-response":
            adjusted[answer] = nonresponse_pct
        else:
            base = target_pct.get(answer)
            adjusted[answer] = None if base is None else base * (1 - nonresponse_pct)
    return adjusted


def progress_flag(candidate_count: int, adjusted_pct: float, num_participants: int) -> str:
    """The case expression in govocal_sortition_target_progress.sql."""
    target = snowflake_round(adjusted_pct * num_participants)
    if candidate_count < target:
        return "impossible to meet sortition targets"
    if candidate_count < target * 3:
        return "more would be good"
    return "probably have enough respondents"


def speaker_stance_string(label):
    """phase2_speaker_ai_survey.sql displays only pos, neg, and mix."""
    names = {"mix": "Mixed", "pos": "Positive", "neg": "Negative"}
    if label in names:
        return names[label] + " sentiment towards AI"
    return "None specified"
