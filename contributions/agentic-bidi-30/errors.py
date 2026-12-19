"""Local reference for restricted-session command errors.

This follows the access-level model in open pull request 72, not the older
command-list ACL. It is a review draft. It is not a browser implementation
and it has not been proposed on GitHub.

A command that the session is not allowed to run fails with one denial code
when the agent already knows the navigable. A navigable the agent has not
been shown fails with the existing WebDriver BiDi code ``no such frame``.
Recovery uses ``session.changed``, not a second error code.
"""

from __future__ import annotations

from dataclasses import dataclass

ALWAYS_AVAILABLE = frozenset(
    {
        "session.status",
        "session.end",
        "session.subscribe",
        "session.unsubscribe",
        "session.requestAccess",
        "session.revokeAccess",
    }
)

RESTRICTED_COMMANDS = frozenset(
    {
        "browsingContext.getTree",
        "browsingContext.captureScreenshot",
        "browsingContext.locateNodes",
        "browsingContext.create",
        "browsingContext.close",
        "browsingContext.navigate",
        "browsingContext.reload",
        "browsingContext.traverseHistory",
        "browsingContext.handleUserPrompt",
        "input.performActions",
        "input.releaseActions",
        "script.callFunction",
        "script.evaluate",
    }
)

LEVEL_RANK = {"none": 0, "read": 1, "act": 2, "mutate": 3}

COMMAND_LEVEL = {
    "browsingContext.getTree": "read",
    "browsingContext.captureScreenshot": "read",
    "browsingContext.locateNodes": "read",
    "browsingContext.close": "act",
    "browsingContext.navigate": "act",
    "browsingContext.reload": "act",
    "browsingContext.traverseHistory": "act",
    "browsingContext.handleUserPrompt": "act",
    "input.performActions": "act",
    "input.releaseActions": "act",
    "script.callFunction": "mutate",
    "script.evaluate": "mutate",
}


@dataclass(frozen=True)
class Grant:
    grant: str
    context: str | None
    level: str | None
    commands: tuple[str, ...]
    active: bool


@dataclass(frozen=True)
class SessionView:
    """What the user agent knows, and what it has already shown the agent."""

    known_navigables: frozenset[str]
    grants: tuple[Grant, ...]
    origin_allows: dict[str, str]
    blocked_commands: frozenset[tuple[str, str]]


@dataclass(frozen=True)
class CommandError:
    code: str
    recovery: str


def _active_level(session: SessionView, context: str) -> str:
    best = "none"
    for grant in session.grants:
        if grant.context == context and grant.active and grant.level is not None:
            if LEVEL_RANK[grant.level] > LEVEL_RANK[best]:
                best = grant.level
    return best


def _has_suspended_grant(session: SessionView, context: str) -> bool:
    return any(
        grant.context == context and not grant.active for grant in session.grants
    )


def command_error(
    session: SessionView,
    command: str,
    context: str | None,
) -> CommandError | None:
    """Return the error for one command, or None if the command may run."""
    if command in ALWAYS_AVAILABLE:
        return None
    if command not in RESTRICTED_COMMANDS:
        return CommandError("unknown command", "do not retry")

    if command == "browsingContext.create" or (
        command == "browsingContext.getTree" and context is None
    ):
        allowed = any(
            grant.context is None
            and grant.active
            and command in grant.commands
            for grant in session.grants
        )
        if allowed:
            return None
        return CommandError("access denied", "request the missing grant")

    if context is None or context not in session.known_navigables:
        return CommandError("no such frame", "do not probe for the navigable")

    needed = COMMAND_LEVEL[command]
    acquired = _active_level(session, context)
    origin_limit = session.origin_allows.get(context, "none")
    origin_blocks_command = (context, command) in session.blocked_commands
    if (
        LEVEL_RANK[acquired] >= LEVEL_RANK[needed]
        and LEVEL_RANK[origin_limit] >= LEVEL_RANK[needed]
        and not origin_blocks_command
    ):
        return None

    if _has_suspended_grant(session, context):
        return CommandError(
            "access denied",
            "wait for session.changed to resume the grant; do not request access",
        )
    if acquired == "none":
        return CommandError("access denied", "request access only if the task still needs it")
    return CommandError(
        "access denied",
        "do not retry this command; the denial does not say whether a policy blocked it",
    )


def inflight_abort_error() -> CommandError:
    """Access was removed or suspended while the command was running."""
    return CommandError(
        "access denied",
        "read session.changed before any retry",
    )
