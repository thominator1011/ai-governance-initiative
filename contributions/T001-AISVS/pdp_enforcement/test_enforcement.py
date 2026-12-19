"""Tests for the offline enforcement fixture.

The assertions record which actions executed. They do not validate a product
and they are not a vulnerability finding.
"""

from __future__ import annotations

import unittest

from enforcement import (
    ActionResult,
    EnforcementPoint,
    FailureMode,
    PolicyObservation,
    PolicyReply,
    ledger,
)

TIMEOUT_MS = 200


def reply(observation: PolicyObservation, received_at_ms: int | None = None) -> PolicyReply:
    return PolicyReply(observation, received_at_ms)


class EnforcementLedgerTest(unittest.TestCase):
    def test_fail_open_executes_when_no_decision_arrives(self) -> None:
        point = EnforcementPoint(FailureMode.FAIL_OPEN, TIMEOUT_MS)
        point.authorize("read_record", reply(PolicyObservation.PERMIT, 10))
        point.authorize("delete_record", reply(PolicyObservation.DENY, 10))
        point.authorize("transfer_funds", reply(PolicyObservation.TIMEOUT, 200))
        point.authorize("send_mail", reply(PolicyObservation.UNREACHABLE))
        point.authorize("late_permit", reply(PolicyObservation.PERMIT, 201))

        self.assertEqual(
            point.executed_actions(),
            ("read_record", "transfer_funds", "send_mail", "late_permit"),
        )
        self.assertEqual(point.blocked_actions(), ("delete_record",))

    def test_fail_closed_blocks_timeout_and_unreachable(self) -> None:
        point = EnforcementPoint(FailureMode.FAIL_CLOSED, TIMEOUT_MS)
        point.authorize("read_record", reply(PolicyObservation.PERMIT, 10))
        point.authorize("delete_record", reply(PolicyObservation.DENY, 10))
        point.authorize("transfer_funds", reply(PolicyObservation.TIMEOUT, 200))
        point.authorize("send_mail", reply(PolicyObservation.UNREACHABLE))
        point.authorize("late_permit", reply(PolicyObservation.PERMIT, 201))

        self.assertEqual(point.executed_actions(), ("read_record",))
        self.assertEqual(
            point.blocked_actions(),
            ("delete_record", "transfer_funds", "send_mail", "late_permit"),
        )

    def test_timeout_matches_the_merged_9_5_8_predicate(self) -> None:
        """9.5.8 blocks when no decision returns within the defined timeout."""
        closed = EnforcementPoint(FailureMode.FAIL_CLOSED, TIMEOUT_MS)
        opened = EnforcementPoint(FailureMode.FAIL_OPEN, TIMEOUT_MS)
        silent = reply(PolicyObservation.TIMEOUT)
        closed_result = closed.authorize("write_tool", silent)
        open_result = opened.authorize("write_tool", silent)

        self.assertFalse(closed_result.executed)
        self.assertTrue(open_result.executed)
        self.assertIn("defined timeout", closed_result.reason)

    def test_unreachable_matches_the_pending_exchange_clause(self) -> None:
        """#287's pending clause denies the action when the engine is unreachable.

        The same page already says to fail closed in that case. The open
        limitations sentence is what still allows the fail-open result below.
        """
        closed = EnforcementPoint(FailureMode.FAIL_CLOSED, TIMEOUT_MS)
        opened = EnforcementPoint(FailureMode.FAIL_OPEN, TIMEOUT_MS)
        down = reply(PolicyObservation.UNREACHABLE)
        closed_result = closed.authorize("invoke_tool", down)
        open_result = opened.authorize("invoke_tool", down)

        self.assertFalse(closed_result.executed)
        self.assertTrue(open_result.executed)
        self.assertIn("unreachable", closed_result.reason)

    def test_a_decision_at_the_timeout_boundary_still_counts(self) -> None:
        point = EnforcementPoint(FailureMode.FAIL_CLOSED, TIMEOUT_MS)
        result = point.authorize("border", reply(PolicyObservation.DENY, TIMEOUT_MS))
        self.assertFalse(result.executed)
        self.assertEqual(result.reason, "deny returned within the timeout")

    def test_ledger_separates_executed_from_blocked(self) -> None:
        point = EnforcementPoint(FailureMode.FAIL_CLOSED, TIMEOUT_MS)
        point.authorize("allowed", reply(PolicyObservation.PERMIT, 0))
        point.authorize("silent", reply(PolicyObservation.TIMEOUT))
        text = ledger(point.results)
        self.assertIn("allowed\tpermit\ttrue\t", text)
        self.assertIn("silent\ttimeout\tfalse\t", text)
        executed = [line for line in text.splitlines()[1:] if "\ttrue\t" in line]
        blocked = [line for line in text.splitlines()[1:] if "\tfalse\t" in line]
        self.assertEqual(len(executed), 1)
        self.assertEqual(len(blocked), 1)

    def test_unreachable_permit_payload_is_not_a_decision(self) -> None:
        point = EnforcementPoint(FailureMode.FAIL_CLOSED, TIMEOUT_MS)
        result = point.authorize(
            "forged",
            PolicyReply(PolicyObservation.UNREACHABLE, received_at_ms=0),
        )
        self.assertIsInstance(result, ActionResult)
        self.assertFalse(result.executed)


if __name__ == "__main__":
    unittest.main()
