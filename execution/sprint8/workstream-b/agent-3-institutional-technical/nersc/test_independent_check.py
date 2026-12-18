"""Execute the quadrature example proposed for the NERSC coding-agents page.

The inequalities asserted here are the ones written in index.proposed.md.
"""

import math
import re
import unittest
from pathlib import Path


PAGE = Path(__file__).with_name("index.proposed.md")


def load_trap():
    text = PAGE.read_text()
    match = re.search(r"```python\n(def trap\(.*?)\n```", text, re.S)
    if match is None:
        raise AssertionError("proposed page has no python fence for trap")
    namespace = {}
    exec(match.group(1), namespace)
    return text, namespace["trap"]


def trap_once(f, a, b, n):
    h = (b - a) / n
    total = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        total += f(a + i * h)
    return total * h


class IndependentCheckTest(unittest.TestCase):
    def test_page_states_the_executed_bounds(self):
        text, trap = load_trap()
        self.assertIn("greater than 1.9", text)
        self.assertIn("less than\n0.0005", text)
        self.assertIn("assert trap(f, 0, 1, 8) == trap(f, 0, 1, 8)", text)

        self.assertEqual(trap(math.sin, 0, 1, 8), trap(math.sin, 0, 1, 8))
        bad = abs(trap(math.sin, 0, math.pi, 64) - 2)
        good = abs(trap_once(math.sin, 0, math.pi, 64) - 2)
        self.assertGreater(bad, 1.9)
        self.assertLess(bad, 1.91)
        self.assertFalse(bad < 1e-2)
        self.assertGreater(good, 0.0004)
        self.assertLess(good, 0.0005)
        self.assertLess(good, 1e-3)

    def test_existing_verification_paragraph_is_still_there(self):
        text = PAGE.read_text()
        self.assertIn("## Verification Is the Whole Game", text)
        self.assertIn("Trust should be proportional to evidence.", text)
        self.assertIn("permitted to operate unsupervised.", text)


if __name__ == "__main__":
    unittest.main()
