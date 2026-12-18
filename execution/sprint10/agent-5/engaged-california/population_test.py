"""Quantify three label policies on the synthetic fixture.

Run: python3 population_test.py
"""

from __future__ import annotations

import unittest

from population_fixtures import (
    ELIGIBLE,
    INELIGIBLE,
    STATUS_DRIFT,
    adjusted_target_pct,
    coerce_to_mix,
    counts,
    current_label,
    eligible,
    nonresponse_label,
    pool,
    progress_flag,
    speaker_stance_string,
)


class EligibilityTests(unittest.TestCase):
    def test_the_twelve_synthetic_respondents_pass_and_the_six_filters_do_not(self):
        self.assertEqual([row["id"] for row in ELIGIBLE if eligible(row)], list("ABCDEFGHIJKL"))
        self.assertEqual([row["id"] for row in INELIGIBLE if eligible(row)], [])

    def test_a_missing_age_is_removed_before_the_nonresponse_mapping(self):
        missing_age = next(row for row in INELIGIBLE if row["id"] == "M")
        self.assertIsNone(missing_age["age"])
        self.assertFalse(eligible(missing_age))

    def test_an_archived_row_passes_the_candidate_predicate(self):
        archived = STATUS_DRIFT[0]
        self.assertTrue(eligible(archived))
        self.assertIsNone(current_label(archived))
        self.assertEqual(nonresponse_label(archived), "Non-response")


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.current = pool(ELIGIBLE, current_label)
        self.coerced = pool(ELIGIBLE, coerce_to_mix)
        self.kept = pool(ELIGIBLE, nonresponse_label)

    def test_pool_sizes(self):
        self.assertEqual(len(self.current), 8)
        self.assertEqual(len(self.coerced), 12)
        self.assertEqual(len(self.kept), 12)
        self.assertEqual(
            [row["id"] for row in self.current],
            ["A", "B", "C", "D", "E", "F", "K", "L"],
        )

    def test_malformed_and_missing_labels_are_the_four_dropped_rows(self):
        dropped = [row["id"] for row in ELIGIBLE if current_label(row) is None]
        self.assertEqual(dropped, ["G", "H", "I", "J"])

    def test_age_counts_change_when_the_dropped_rows_stay(self):
        self.assertEqual(
            counts(self.current, "age_group"),
            {"18-24": 3, "25-44": 4, "Non-response": 1},
        )
        self.assertEqual(
            counts(self.kept, "age_group"),
            {"18-24": 4, "25-44": 4, "45-64": 2, "65+": 1, "Non-response": 1},
        )
        # Gender null is already kept. The label filter is what removes people.
        self.assertEqual(counts(self.current, "gender_group")["Non-response"], 1)
        self.assertEqual(counts(self.kept, "gender_group")["Non-response"], 1)

    def test_coerce_to_mix_inflates_the_mixed_stratum(self):
        self.assertEqual(counts(self.current, "stance"), {"pos": 3, "neg": 3, "mix": 2})
        self.assertEqual(counts(self.coerced, "stance"), {"pos": 3, "neg": 3, "mix": 6})
        # POS case-folds to pos. unclear, a null, and a missing row stay Non-response.
        self.assertEqual(
            counts(self.kept, "stance"),
            {"pos": 4, "neg": 3, "mix": 2, "Non-response": 3},
        )
        self.assertEqual(nonresponse_label(next(row for row in ELIGIBLE if row["id"] == "G")), "pos")

    def test_stance_targets_scale_only_when_nonresponse_is_a_group(self):
        # The 0.25 / 0.25 / 0.50 values are an arithmetic assumption.
        # The published page says "25/25/50" and does not assign the 50
        # in the text extracted for this review.
        assumed = {"pos": 0.25, "neg": 0.25, "mix": 0.50}
        current_adjusted = adjusted_target_pct(counts(self.current, "stance"), assumed)
        kept_adjusted = adjusted_target_pct(counts(self.kept, "stance"), assumed)
        self.assertAlmostEqual(current_adjusted["pos"], 0.25)
        self.assertAlmostEqual(current_adjusted["mix"], 0.50)
        self.assertAlmostEqual(kept_adjusted["Non-response"], 3 / 12)
        self.assertAlmostEqual(kept_adjusted["pos"], 0.25 * (1 - 3 / 12))
        self.assertAlmostEqual(kept_adjusted["mix"], 0.50 * (1 - 3 / 12))
        self.assertAlmostEqual(sum(kept_adjusted.values()), 1.0)

    def test_a_progress_flag_can_change_on_these_counts(self):
        # Illustrative panel size. The model uses 120. This constant is not 120.
        illustrative_panel = 10
        age_target = {"45-64": 0.20}
        current_n = counts(self.current, "age_group").get("45-64", 0)
        kept_n = counts(self.kept, "age_group")["45-64"]
        self.assertEqual(current_n, 0)
        self.assertEqual(kept_n, 2)
        self.assertEqual(
            progress_flag(current_n, age_target["45-64"], illustrative_panel),
            "impossible to meet sortition targets",
        )
        self.assertEqual(
            progress_flag(kept_n, age_target["45-64"], illustrative_panel),
            "more would be good",
        )

    def test_speaker_text_does_not_call_nonresponse_mixed(self):
        self.assertEqual(speaker_stance_string("mix"), "Mixed sentiment towards AI")
        self.assertEqual(speaker_stance_string("Non-response"), "None specified")
        self.assertEqual(speaker_stance_string(None), "None specified")


if __name__ == "__main__":
    unittest.main()
