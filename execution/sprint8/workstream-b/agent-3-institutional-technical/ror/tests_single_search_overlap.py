"""Tie-break for ROR single-search affiliation matching.

Run from this directory with rapidfuzz installed:

    python tests_single_search_overlap.py

The test loads the patched matcher beside this file. It does not start
Elasticsearch. Names are the public non-acronym names of the records below,
observed on the ROR API on 2026-12-18.
"""

import sys
import types
import unittest
from pathlib import Path


def install_stubs():
    names = [
        "rorapi",
        "rorapi.common",
        "rorapi.common.models",
        "rorapi.settings",
        "rorapi.common.es_utils",
        "rorapi.common.matching_common",
        "rorapi.v2",
        "rorapi.v2.models",
    ]
    for name in names:
        sys.modules.setdefault(name, types.ModuleType(name))

    def normalize(value):
        return " ".join(value.strip().lower().split())

    sys.modules["rorapi.common.models"].Errors = object
    sys.modules["rorapi.settings"].ES7 = None
    sys.modules["rorapi.common.es_utils"].ESQueryBuilder = object
    sys.modules["rorapi.common.matching_common"].check_latin_chars = lambda value: True
    sys.modules["rorapi.common.matching_common"].get_country_codes = lambda value: []
    sys.modules["rorapi.common.matching_common"].normalize = normalize
    sys.modules["rorapi.common.matching_common"].to_region = lambda value: value
    sys.modules["rorapi.v2.models"].MatchingResult = object


def load_matcher():
    sibling = Path(__file__).with_name("matching_single_search.py")
    if sibling.exists():
        install_stubs()
        import importlib.util

        spec = importlib.util.spec_from_file_location(
            "matching_single_search_patched", sibling
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    from rorapi.common import matching_single_search

    return matching_single_search


MATCHER = load_matcher()


class Name(dict):
    def __getattr__(self, key):
        try:
            return self[key]
        except KeyError as exc:
            raise AttributeError(key) from exc


def hit(org_id, names):
    return {
        "_id": org_id,
        "_source": {
            "status": "active",
            "affiliation_match": {"names": [Name({"name": name}) for name in names]},
        },
    }


# Public names with acronyms removed. Acronyms are not what this tie is about,
# and the single-search name loop skips a one-word name unless the whole
# affiliation is that word.
ORGS = {
    "ucla": (
        "046rm7j60",
        [
            "State Normal School at Los Angeles",
            "UC Los Angeles",
            "Universidad de California en Los Ángeles",
            "University of California Southern Branch",
            "University of California at Los Angeles",
            "University of California, Los Angeles",
            "Université de Californie à Los Angeles",
        ],
    ),
    "system": (
        "00pjdza24",
        [
            "Universidad de California",
            "University of California",
            "University of California System",
            "Université de Californie",
        ],
    ),
    "ucsd": (
        "0168r3w48",
        [
            "UC San Diego",
            "University of California San Diego",
            "University of California, San Diego",
        ],
    ),
    "berkeley": (
        "01an7q238",
        [
            "Cal Berkeley",
            "UC Berkeley",
            "Universidad de California en Berkeley",
            "University of California at Berkeley",
            "University of California, Berkeley",
            "Université de Californie à Berkeley",
        ],
    ),
    "ucsf": (
        "043mz5j54",
        [
            "UC San Francisco",
            "Universidad de California en San Francisco",
            "University of California, San Francisco",
            "Université de Californie à San Francisco",
        ],
    ),
    "davis": (
        "05rrcem69",
        [
            "UC Davis",
            "Universidad de California en Davis",
            "University of California at Davis",
            "University of California, Davis",
            "Université de Californie à Davis",
        ],
    ),
}


def choose(affiliation, keys):
    scored = []
    for key in keys:
        org_id, names = ORGS[key]
        scored.append(MATCHER.score(affiliation, hit(org_id, names)))
    eligible = [item for item in scored if item.score >= MATCHER.MIN_SCORE]
    if not eligible:
        return None, []
    rescored = MATCHER.rescore(affiliation, eligible)
    return MATCHER.choose_candidate(rescored), rescored


def manual(org_id, name, score, start, end, rescore, affiliation):
    return MATCHER.MatchedOrganization(
        organization={"_id": org_id},
        name=name,
        score=score,
        rescore=rescore,
        start=start,
        end=end,
        matching_type="SINGLE SEARCH",
        substring=affiliation,
        chosen=False,
    )


class OverlapTieTest(unittest.TestCase):
    def test_missing_comma_ties_then_selects_the_campus(self):
        cases = {
            "University of California Los Angeles": "ucla",
            "University of California Berkeley": "berkeley",
            "University of California San Francisco": "ucsf",
            "University of California Davis": "davis",
        }
        for affiliation, key in cases.items():
            campus_id = ORGS[key][0]
            with self.subTest(affiliation=affiliation):
                chosen, rescored = choose(affiliation, ["system", key])
                by_id = {item.organization["_id"]: item for item in rescored}
                self.assertIn(campus_id, by_id)
                self.assertIn("00pjdza24", by_id)
                campus = by_id[campus_id]
                system = by_id["00pjdza24"]
                self.assertGreater(system.score, 99)
                self.assertLess(campus.score, 99)
                self.assertFalse(MATCHER.is_better(affiliation, campus, system))
                self.assertFalse(MATCHER.is_better(affiliation, system, campus))
                self.assertEqual(campus.rescore, system.rescore)
                self.assertIsNotNone(chosen)
                self.assertEqual(chosen.organization["_id"], campus_id)

    def test_comma_form_already_has_a_unique_winner(self):
        affiliation = "University of California, Los Angeles"
        chosen, rescored = choose(affiliation, ["system", "ucla"])
        by_id = {item.organization["_id"]: item for item in rescored}
        self.assertGreater(by_id["046rm7j60"].rescore, by_id["00pjdza24"].rescore)
        self.assertEqual(chosen.organization["_id"], "046rm7j60")

    def test_ucsd_alias_without_a_comma_already_wins(self):
        affiliation = "University of California San Diego"
        chosen, rescored = choose(affiliation, ["system", "ucsd"])
        by_id = {item.organization["_id"]: item for item in rescored}
        self.assertGreater(by_id["0168r3w48"].rescore, by_id["00pjdza24"].rescore)
        self.assertEqual(chosen.organization["_id"], "0168r3w48")

    def test_system_name_alone_stays_the_system(self):
        affiliation = "University of California"
        chosen, rescored = choose(
            affiliation, ["system", "ucla", "berkeley", "ucsf", "davis", "ucsd"]
        )
        self.assertEqual(len(rescored), 1)
        self.assertEqual(chosen.organization["_id"], "00pjdza24")

    def test_non_overlapping_tie_keeps_the_existing_rule(self):
        affiliation = "left side and right side organization"
        left = manual("left", "left side", 100, 0, 9, 0, affiliation)
        right = manual("right", "right side organization", 100, 14, 36, 0, affiliation)
        chosen = MATCHER.choose_candidate([left, right])
        self.assertEqual(chosen.organization["_id"], "right")

    def test_equal_distance_stays_unchosen(self):
        affiliation = "a" * 20
        first = manual("a", "a" * 20, 98, 0, 20, 0, affiliation)
        second = manual("b", "b" * 20, 98, 0, 20, 0, affiliation)
        self.assertIsNone(MATCHER.choose_candidate([first, second]))

    def test_length_gap_of_four_stays_unchosen(self):
        affiliation = "a" * 30
        close = manual("close", "a" * 30, 97, 0, 30, 0, affiliation)
        far = manual("far", "a" * 26, 100, 0, 10, 0, affiliation)
        self.assertIsNone(MATCHER.choose_candidate([close, far]))

    def test_shorter_span_does_not_win_on_length_alone(self):
        affiliation = "a" * 30
        close_short = manual("short", "a" * 30, 97, 0, 8, 0, affiliation)
        far_long = manual("long", "a" * 10, 100, 0, 20, 0, affiliation)
        self.assertIsNone(MATCHER.choose_candidate([close_short, far_long]))


if __name__ == "__main__":
    unittest.main()
