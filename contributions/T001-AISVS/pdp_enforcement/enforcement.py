"""Offline illustration of an agent authorization enforcement point.

A stub policy decision point can permit, deny, time out, or be unreachable.
Fail-open executes the action when no decision arrives. Fail-closed blocks it.

This is a local fixture for the AISVS 9.5.8 and AI Exchange #287 comparison.
It does not exercise a product, and it is not evidence of a vulnerability
in any deployed system.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class PolicyObservation(Enum):
    """What the enforcement point observed. A decision is only PERMIT or DENY."""

    PERMIT = "permit"
    DENY = "deny"
    TIMEOUT = "timeout"
    UNREACHABLE = "unreachable"


class FailureMode(Enum):
    FAIL_OPEN = "fail_open"
    FAIL_CLOSED = "fail_closed"


@dataclass(frozen=True)
class PolicyReply:
    """One call to the policy decision point.

    ``received_at_ms`` is when a permit or deny arrived, measured from the
    start of the call. It is ignored unless the observation is a decision.
    """

    observation: PolicyObservation
    received_at_ms: int | None = None


@dataclass(frozen=True)
class ActionResult:
    action: str
    observation: PolicyObservation
    executed: bool
    reason: str

    @property
    def blocked(self) -> bool:
        return not self.executed


class EnforcementPoint:
    """Decide whether one agent action may run.

    ``timeout_ms`` is the defined timeout. A permit or deny counts only when
    it arrives at or before that time. Timeout and unreachability are not
    decisions. Fail-closed blocks both. Fail-open executes both.
    """

    def __init__(self, mode: FailureMode, timeout_ms: int) -> None:
        if timeout_ms < 0:
            raise ValueError("timeout_ms must be >= 0")
        self.mode = mode
        self.timeout_ms = timeout_ms
        self.results: list[ActionResult] = []

    def authorize(self, action: str, reply: PolicyReply) -> ActionResult:
        if not action:
            raise ValueError("action must be named")
        executed, reason = self._decide(reply)
        result = ActionResult(action, reply.observation, executed, reason)
        self.results.append(result)
        return result

    def executed_actions(self) -> tuple[str, ...]:
        return tuple(result.action for result in self.results if result.executed)

    def blocked_actions(self) -> tuple[str, ...]:
        return tuple(result.action for result in self.results if result.blocked)

    def _decide(self, reply: PolicyReply) -> tuple[bool, str]:
        if self._decision_in_time(reply):
            if reply.observation is PolicyObservation.PERMIT:
                return True, "permit returned within the timeout"
            return False, "deny returned within the timeout"
        if self.mode is FailureMode.FAIL_CLOSED:
            if reply.observation is PolicyObservation.UNREACHABLE:
                return False, "policy decision point unreachable; blocked"
            return False, "no decision within the defined timeout; blocked"
        if reply.observation is PolicyObservation.UNREACHABLE:
            return True, "fail-open: unreachable policy decision point"
        return True, "fail-open: no decision within the defined timeout"

    def _decision_in_time(self, reply: PolicyReply) -> bool:
        if reply.observation not in (PolicyObservation.PERMIT, PolicyObservation.DENY):
            return False
        if reply.received_at_ms is None:
            return False
        return reply.received_at_ms <= self.timeout_ms


def ledger(results: list[ActionResult]) -> str:
    """Plain-text record of which actions ran and which were blocked."""
    lines = ["action\tobservation\texecuted\treason"]
    for result in results:
        lines.append(
            f"{result.action}\t{result.observation.value}\t"
            f"{str(result.executed).lower()}\t{result.reason}"
        )
    return "\n".join(lines)
