"""Semantic test for the Engaged California AI-label contract.

The test reimplements the current SQL predicates. It does not connect to
Snowflake and it does not use respondent text. The source SQL is the copy of
main eb56998838b8b5e7f42d5dd267283a76fd39853e saved beside this file.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABEL_SQL = (ROOT / "source" / "int_govocal_ai_response_label.sql").read_text()
SORTITION_SQL = (ROOT / "source" / "int_govocal_sortition_candidates.sql").read_text()
PROPOSED_SQL = (ROOT / "proposed_sortition_labels.sql").read_text()

SYNONYMS = {
    "pos": "pos",
    "pro": "pos",
    "neg": "neg",
    "anti": "neg",
    "mix": "mix",
    "neutral": "mix",
}


def current_map(raw: str | None) -> str | None:
    """The CASE in int_govocal_sortition_candidates.sql. Exact match only."""
    return {"neutral": "mix", "pro": "pos", "anti": "neg"}.get(raw, raw)


def current_sortition_label(raw: str | None, has_row: bool) -> str | None:
    """Return the label kept on the candidate, or None when the row is dropped.

    The WHERE clause references the mapped column and runs before the SELECT
    coalesce. A left join plus that WHERE drops missing rows. Null and any
    value outside pos/neg/mix are dropped. The coalesce to mix does not run
    for those rows.
    """
    if not has_row:
        return None
    mapped = current_map(raw)
    if mapped in ("pos", "neg", "mix"):
        return mapped
    return None


def proposed_sortition_label(raw: str | None, has_row: bool) -> str:
    """Keep the candidate. Map known synonyms. Record every other case as Non-response."""
    if not has_row or raw is None or raw.strip() == "":
        return "Non-response"
    return SYNONYMS.get(raw.strip().lower(), "Non-response")


def label_model_would_classify(status: str | None, texts: list[str]) -> bool:
    """Population predicate in int_govocal_ai_response_label.sql."""
    if status != "published":
        return False
    return any(text != "" for text in texts)


def mart_would_include(status: str | None) -> bool:
    """Population predicate in govocal_ai_survey_respondents.sql.

    Snowflake treats NULL <> 'draft' as unknown, so a null status is excluded.
    """
    if status is None:
        return False
    return status != "draft"


def parse_cortex_message(message: str) -> dict | None:
    """The extractor in int_govocal_ai_response_label.sql."""
    match = re.search(r"\{[^}]+\}", message)
    if not match:
        return None
    try:
        return json.loads(match.group(0))
    except json.JSONDecodeError:
        return None


class SortitionLabelTests(unittest.TestCase):
    def test_known_synonyms_are_kept_and_renamed(self):
        self.assertEqual(current_sortition_label("pos", True), "pos")
        self.assertEqual(current_sortition_label("pro", True), "pos")
        self.assertEqual(current_sortition_label("anti", True), "neg")
        self.assertEqual(current_sortition_label("neutral", True), "mix")

    def test_instruction_vocabulary_and_nulls_are_dropped(self):
        for raw in ("POS", "NEG", "MIX", "Pro", "Neutral", "unclear", "", None):
            self.assertIsNone(current_sortition_label(raw, True), raw)
        self.assertIsNone(current_sortition_label(None, False))

    def test_dropped_label_also_removes_the_person_from_demographic_counts(self):
        """Target counts unpivot age and the label from the same candidate rows."""
        candidates = [
            {"age": "25-44", "raw": "pos", "has_row": True},
            {"age": "45-64", "raw": "POS", "has_row": True},
            {"age": "65+", "raw": None, "has_row": False},
        ]
        kept = [
            row
            for row in candidates
            if current_sortition_label(row["raw"], row["has_row"]) is not None
        ]
        self.assertEqual([row["age"] for row in kept], ["25-44"])

    def test_proposal_keeps_those_people_and_does_not_call_them_mix(self):
        self.assertEqual(proposed_sortition_label("POS", True), "pos")
        self.assertEqual(proposed_sortition_label("Pro", True), "pos")
        self.assertEqual(proposed_sortition_label("neutral", True), "mix")
        self.assertEqual(proposed_sortition_label("unclear", True), "Non-response")
        self.assertEqual(proposed_sortition_label(None, True), "Non-response")
        self.assertEqual(proposed_sortition_label(None, False), "Non-response")
        self.assertNotEqual(proposed_sortition_label("unclear", True), "mix")

    def test_source_sql_still_has_the_current_contract(self):
        self.assertIn("when 'neutral' then 'mix'", SORTITION_SQL)
        self.assertIn("when 'pro' then 'pos'", SORTITION_SQL)
        self.assertIn("when 'anti' then 'neg'", SORTITION_SQL)
        self.assertIn(
            "where ai.ai_response_label in ('pos', 'neg', 'mix')",
            SORTITION_SQL,
        )
        self.assertIn("coalesce(ai.ai_response_label, 'mix')", SORTITION_SQL)
        self.assertIn('{"label": "pro|anti|neutral"', LABEL_SQL)
        self.assertIn("POS:", LABEL_SQL)
        self.assertIn("NEG:", LABEL_SQL)
        self.assertIn("MIX:", LABEL_SQL)
        self.assertIn("\\\\{[^}]+\\\\}", LABEL_SQL)

    def test_proposed_sql_uses_the_nonresponse_contract(self):
        self.assertIn("lower(trim(ai_response_label))", PROPOSED_SQL)
        self.assertIn("else 'Non-response'", PROPOSED_SQL)
        self.assertNotIn(
            "where ai.ai_response_label in ('pos', 'neg', 'mix')",
            PROPOSED_SQL,
        )
        self.assertNotIn("then 'mix'", PROPOSED_SQL.split("else null")[-1])


class PopulationPredicateTests(unittest.TestCase):
    def test_mart_and_label_model_do_not_select_the_same_rows(self):
        published_blank = {"status": "published", "texts": ["", "", ""]}
        archived_text = {"status": "archived", "texts": ["a note", "", ""]}
        self.assertTrue(mart_would_include(published_blank["status"]))
        self.assertFalse(
            label_model_would_classify(
                published_blank["status"], published_blank["texts"]
            )
        )
        self.assertTrue(mart_would_include(archived_text["status"]))
        self.assertFalse(
            label_model_would_classify(archived_text["status"], archived_text["texts"])
        )
        self.assertFalse(mart_would_include(None))


class ParserTests(unittest.TestCase):
    def test_rationale_containing_a_brace_fails_the_current_extractor(self):
        message = '{"label": "pos", "rationale": "a } b"}'
        self.assertIsNone(parse_cortex_message(message))
        self.assertEqual(
            json.loads(message),
            {"label": "pos", "rationale": "a } b"},
        )


if __name__ == "__main__":
    unittest.main()
