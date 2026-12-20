"""Local checks for the label-model contract.

These tests read the SQL in this repository. They do not run Snowflake, Cortex,
or dbt. The extractor cases are a Python stand-in for the parse order in
int_govocal_ai_response_label.sql. They are not a warehouse result.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABEL_SQL = (
    ROOT
    / "transform/models/intermediate/go_vocal/int_govocal_ai_response_label.sql"
).read_text()
CANDIDATE_SQL = (
    ROOT
    / "transform/models/intermediate/go_vocal/int_govocal_sortition_candidates.sql"
).read_text()


def current_extract(message: str):
    match = re.search(r"\{[^}]+\}", message)
    if not match:
        return None
    try:
        return json.loads(match.group(0))
    except json.JSONDecodeError:
        return None


def proposed_extract(message: str):
    try:
        parsed = json.loads(message)
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        pass
    match = re.search(r"\{.*\}", message)
    if not match:
        return None
    try:
        parsed = json.loads(match.group(0))
    except json.JSONDecodeError:
        return None
    return parsed if isinstance(parsed, dict) else None


class LabelContractTest(unittest.TestCase):
    def test_prompt_schema_uses_documented_vocabulary(self):
        self.assertIn('{"label": "pos|neg|mix", "rationale": "one sentence"}', LABEL_SQL)
        self.assertNotIn("pro|anti|neutral", LABEL_SQL)
        self.assertIn("|| 'pos: The respondent views AI", LABEL_SQL)
        self.assertIn("|| 'neg: The respondent views AI", LABEL_SQL)
        self.assertIn("|| 'mix: The respondent is ambivalent", LABEL_SQL)
        self.assertNotIn("|| 'POS:", LABEL_SQL)
        self.assertNotIn("|| 'NEG:", LABEL_SQL)
        self.assertNotIn("|| 'MIX:", LABEL_SQL)

    def test_extractor_no_longer_stops_at_the_first_closing_brace(self):
        self.assertNotIn(r"\{[^}]+\}", LABEL_SQL)
        self.assertIn("TRY_PARSE_JSON(", LABEL_SQL)
        self.assertIn(r"\\{.*\\}", LABEL_SQL)

    def test_candidate_population_rule_is_unchanged(self):
        self.assertIn("where ai.ai_response_label in ('pos', 'neg', 'mix')", CANDIDATE_SQL)
        self.assertIn("coalesce(ai.ai_response_label, 'mix') as ai_response_label", CANDIDATE_SQL)
        self.assertIn("when 'neutral' then 'mix'", CANDIDATE_SQL)
        self.assertIn("when 'pro' then 'pos'", CANDIDATE_SQL)
        self.assertIn("when 'anti' then 'neg'", CANDIDATE_SQL)

    def test_current_extractor_fails_when_rationale_contains_a_brace(self):
        message = (
            '{"label": "pos", "rationale": "Supports AI if oversight } is required."}'
        )
        self.assertIsNone(current_extract(message))
        parsed = proposed_extract(message)
        self.assertEqual(parsed["label"], "pos")
        self.assertIn("}", parsed["rationale"])

    def test_proposed_extractor_reads_a_plain_json_message(self):
        message = '{"label": "mix", "rationale": "Ambivalent about expansion."}'
        self.assertEqual(current_extract(message)["label"], "mix")
        self.assertEqual(proposed_extract(message)["label"], "mix")

    def test_proposed_extractor_recovers_json_surrounded_by_text(self):
        message = 'Result: {"label": "neg", "rationale": "Opposes expansion."}'
        self.assertEqual(proposed_extract(message)["label"], "neg")

    def test_failed_parse_stays_empty(self):
        self.assertIsNone(proposed_extract("no json here"))
        self.assertIsNone(current_extract("no json here"))


if __name__ == "__main__":
    unittest.main()
