"""Conformance examples for the local error matrix.

These tests check the draft mapping. They are not Web Platform Tests and
they do not show that any browser implements the proposal.
"""

from __future__ import annotations

import unittest

from errors import Grant, SessionView, command_error, inflight_abort_error


def session(
    *,
    known: set[str],
    grants: tuple[Grant, ...],
    origins: dict[str, str],
    blocked: set[tuple[str, str]] | None = None,
) -> SessionView:
    return SessionView(
        known_navigables=frozenset(known),
        grants=grants,
        origin_allows=origins,
        blocked_commands=frozenset(blocked or ()),
    )


READ = Grant("g-read", "tab-a", "read", (), True)
ACT = Grant("g-act", "tab-a", "act", (), True)
PAUSED = Grant("g-act", "tab-a", "act", (), False)


class ErrorMatrixTest(unittest.TestCase):
    def test_permitted_read_succeeds(self) -> None:
        view = session(known={"tab-a"}, grants=(READ,), origins={"tab-a": "read"})
        self.assertIsNone(command_error(view, "browsingContext.captureScreenshot", "tab-a"))

    def test_missing_grant_and_origin_block_share_one_code(self) -> None:
        missing = session(known={"tab-a"}, grants=(), origins={"tab-a": "act"})
        blocked = session(known={"tab-a"}, grants=(ACT,), origins={"tab-a": "none"})
        missing_error = command_error(missing, "browsingContext.navigate", "tab-a")
        blocked_error = command_error(blocked, "browsingContext.navigate", "tab-a")
        self.assertEqual(missing_error.code, "access denied")
        self.assertEqual(blocked_error.code, missing_error.code)

    def test_enterprise_block_matches_an_origin_the_agent_was_never_granted(self) -> None:
        never_granted = session(known={"tab-a"}, grants=(READ,), origins={"tab-a": "read"})
        policy_block = session(
            known={"tab-a"},
            grants=(ACT,),
            origins={"tab-a": "act"},
            blocked={("tab-a", "browsingContext.navigate")},
        )
        left = command_error(never_granted, "browsingContext.navigate", "tab-a")
        right = command_error(policy_block, "browsingContext.navigate", "tab-a")
        self.assertEqual(left.code, "access denied")
        self.assertEqual(right.code, left.code)
        self.assertEqual(left.code, right.code)

    def test_unseen_navigable_is_no_such_frame(self) -> None:
        view = session(known={"tab-a"}, grants=(ACT,), origins={"tab-a": "act"})
        error = command_error(view, "browsingContext.captureScreenshot", "tab-hidden")
        self.assertEqual(error.code, "no such frame")

    def test_pause_and_revocation_share_the_denial_code(self) -> None:
        paused = session(known={"tab-a"}, grants=(PAUSED,), origins={"tab-a": "act"})
        revoked = session(known={"tab-a"}, grants=(), origins={"tab-a": "act"})
        paused_error = command_error(paused, "input.performActions", "tab-a")
        revoked_error = command_error(revoked, "input.performActions", "tab-a")
        self.assertEqual(paused_error.code, "access denied")
        self.assertEqual(revoked_error.code, paused_error.code)
        self.assertIn("wait", paused_error.recovery)
        self.assertIn("request access", revoked_error.recovery)

    def test_command_outside_the_restricted_set_is_unknown(self) -> None:
        view = session(known={"tab-a"}, grants=(ACT,), origins={"tab-a": "mutate"})
        error = command_error(view, "network.addIntercept", "tab-a")
        self.assertEqual(error.code, "unknown command")

    def test_session_commands_stay_available_during_a_pause(self) -> None:
        view = session(known={"tab-a"}, grants=(PAUSED,), origins={"tab-a": "act"})
        self.assertIsNone(command_error(view, "session.requestAccess", None))
        self.assertIsNone(command_error(view, "session.end", None))

    def test_inflight_abort_uses_the_same_denial_code(self) -> None:
        self.assertEqual(inflight_abort_error().code, "access denied")

    def test_null_context_grant_gates_tab_creation(self) -> None:
        denied = session(known=set(), grants=(), origins={})
        allowed = session(
            known=set(),
            grants=(Grant("g-create", None, None, ("browsingContext.create",), True),),
            origins={},
        )
        self.assertEqual(
            command_error(denied, "browsingContext.create", None).code,
            "access denied",
        )
        self.assertIsNone(command_error(allowed, "browsingContext.create", None))


if __name__ == "__main__":
    unittest.main()
