"""Checks the proposed coding-agents example.

Run from this directory:

    python3 test_independent_check.py
"""

import math
import re
import unittest
from pathlib import Path

PAGE = Path(__file__).with_name("index.proposed.md")


def load_example():
    text = PAGE.read_text()
    fences = re.findall(r"```python\n(.*?)```", text, re.S)
    if len(fences) < 2:
        raise AssertionError(f"expected two python fences, found {len(fences)}")
    namespace = {}
    exec(fences[0], namespace)
    return text, namespace["trap"], namespace["same_session_trap"]


class IndependentReferenceExample(unittest.TestCase):
    def test_same_session_check_passes_while_both_are_wrong(self):
        text, trap, same_session_trap = load_example()
        flat = re.sub(r"\s+", " ", text)
        def f(x):
            return math.sin(x)

        bad = abs(trap(f, 0, math.pi, 64) - 2)
        twin = abs(same_session_trap(f, 0, math.pi, 64) - 2)
        same_session_gap = abs(trap(f, 0, math.pi, 64) - same_session_trap(f, 0, math.pi, 64))
        self.assertLess(same_session_gap, 1e-12)
        self.assertAlmostEqual(bad, 1.901844944, places=6)
        self.assertAlmostEqual(twin, 1.901844944, places=6)
        self.assertIn("about 1.901845", flat)
        self.assertIn("about 0.000402", flat)
        self.assertNotIn("assert trap(f, 0, math.pi, 64) == trap(f, 0, math.pi, 64)", flat)

    def test_corrected_factor_matches_the_stated_error(self):
        _, trap, _ = load_example()
        source = Path(__file__).read_text()
        self.assertIn("return total * h * h", source)

        def f(x):
            return math.sin(x)

        def corrected(fn, a, b, n):
            value = trap(fn, a, b, n)
            h = (b - a) / n
            return value / h

        good = abs(corrected(f, 0, math.pi, 64) - 2)
        self.assertAlmostEqual(good, 0.000401611, places=6)

    def test_reference_boundary_is_qualified(self):
        text, _, _ = load_example()
        flat = re.sub(r"\s+", " ", text)
        self.assertIn("Check the effective permissions", flat)
        self.assertIn("If the agent can overwrite the expected value, the integrity of the independent check is not protected.", flat)
        self.assertIn("full-access", flat)


if __name__ == "__main__":
    unittest.main()
