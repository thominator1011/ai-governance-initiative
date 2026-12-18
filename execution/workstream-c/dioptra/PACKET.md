# NIST Dioptra — task-plugin snapshot is not the code that runs

Status: ready for a yes-or-no on opening the pull request. Nothing in this directory has been pushed, opened, or commented.

## What an acceptance would establish

Dioptra is NIST's test platform for measuring AI systems. Its own description says an experiment is reproducible because it snapshots the resources that ran. Issue #1497 is a case where that record is false: the entrypoint snapshot names the task-plugin version, and the worker executes the artifact-plugin version. A merged fix would be a change to a federal evaluation runtime so the measured function is the function the record cites.

It would not, by itself, be a deployment. A merge to `dev` is the development branch. Release 1.2.4 is the published image set. This packet does not claim a release.

## The defect

Repository: https://github.com/usnistgov/dioptra
Branch tested: `dev` at `9bcf45f031d42aaf9d5d808709c4d86c4b0461c4`, commit time 2026-12-16 18:44 -0500, subject `test: specify the contents of the plugin bundle endpoints`.
License: CC BY 4.0, stated in the file headers. `CONTRIBUTING.md` on that revision.

Issue https://github.com/usnistgov/dioptra/issues/1497, opened 2026-12-09 by orangeCatDeveloper. No comments. No pull request. Their fork `orangeCatDeveloper/dioptra` was last pushed 2026-12-09 for pull request #1496, which is a different bug (artifact input names). The issue says the author would rather ask which design to use before sending a pull request. Nine days later there is no maintainer reply and no implementation branch.

What the worker does, read on that revision:

- `run_dioptra_job._create_engine_schema` and `_build_artifact_tasks` import every file of every artifact plugin from `.dioptra/serialize` under the plugin's own package name.
- Importing a file with `@pyplugs.register` stores those functions. `import_temp` deleted only submodules whose names start with `package.module.`, so it left both the module and the registry entry.
- `pyplugs._import` returns immediately when the registry already has the function, so the copy in `.dioptra/plugins` is never loaded.
- The package object stays bound to the serialize directory, so later relative imports also come from the artifact snapshot.

Independent pins are intentional. `test_put_dual_roles_replace_bindings_and_dependencies` says "Maintain independent role pins." The entrypoint service comments that artifact plugins stay put while task plugins change. `extra/dioptra_optic.toml` binds one plugin in both roles.

## Reproduction

Local checkout: `/tmp/ws-c/dioptra`, Python 3.12.13, `uv sync --group dev`.

On unmodified `dev`, `tests/unit/sdk/utilities/test_dual_role_plugin_snapshot.py`:

```text
5 failed
assert '20' == '30'          # issue 1497: artifact snapshot ran
assert 'box:20' == 'box:30'  # shared helper class still matched, value was wrong
assert 'artifact:20' == 'artifact:30'
```

The shared-class case matters. `DatasetArtifactTask.serialize` in `extra/plugins/dioptra_optic/artifacts.py` uses `isinstance(contents, Dataset)` and, if that fails, returns without saving. Loading the two roles as two module objects would make that check fail even when the files match. The patch does not do that.

After the patch, same command, 2026-12-18:

```text
cd /tmp/ws-c/dioptra
uv run --python 3.12 pytest tests/unit/sdk/utilities/test_dual_role_plugin_snapshot.py tests/unit/sdk/utilities/test_run_dioptra_job.py -q
8 passed
```

The five new tests cover: `import_temp` drops the module and the registry; the issue's 2-versus-3 factor writes `30`; schema import does not leave the package loaded; an unchanged helper class still passes `isinstance` when only `tasks.py` changed; a changed artifact file supplies the serializer while the task file still supplies the factor.

`uvx ruff check` and `uvx ruff format --check` passed on the three files after format.

## What the patch does

`0001-run-the-task-plugin-snapshot.patch`

- `import_temp` restores `sys.modules` for the top-level package and restores the pyplugs registry.
- Schema generation skips files with no artifact tasks and uses the restoring import, because the task-plugin tree is not on disk yet.
- `_build_artifact_tasks` loads an unchanged artifact file from `.dioptra/plugins` and leaves that package in place.
- A changed artifact file is executed for its class. Registrations from that execution are dropped, and the task-plugin copy of the file is imported for function tasks.

Known limit, stated in the pull request draft: a helper module that differs only in the artifact snapshot is still imported from the task package when the artifact file itself is unchanged. That is the choice that keeps `isinstance` working for `dioptra_optic`.

## Maintainer pattern

`CONTRIBUTING.md`: open an issue first (this one exists), branch from `dev`, tie the pull request to the issue, add tests, and add the GitHub account to `CONTRIBUTORS.md` or the contribution cannot be accepted. Email `dioptra@nist.gov` before a large or long-term change. This is a bugfix on an open issue, not a new subsystem. Do not send that email unless Thomas asks.

Recent merged pull requests are from collaborators (`jkglasbrenner`, `keithmanville`, `henrychoy`, `jtsextonMITRE`, `etrapnell-nist`) or from `github-actions` / Dependabot. Staff pull requests often merge the same day. A sample of 25 merged non-bot, non-Glasbrenner pull requests back through August 2026 were all `COLLABORATOR`.

Open external pull requests with no review comments, as of 2026-12-18:

| PR | Author | Opened | Subject |
| --- | --- | --- | --- |
| #1459 | scks1 | 2026-11-18 | stop deployment init when worker registration fails |
| #1496 | orangeCatDeveloper | 2026-12-09 | reject colliding artifact input names; fixes #1495 |
| #1511 | zerotohero3 | 2026-12-14 | plugin snapshot when all files are deleted; fixes #1510 |
| #1514 | Cosmess | 2026-12-15 | metric history paging; fixes #1491 |
| #1516 | Cosmess | 2026-12-15 | search unescape; fixes #1515 |

#1459 has been open 30 days with no comment. I did not find a merged pull request from an account that is not a collaborator or a bot in the recent history I read. Acceptance of an outside patch is allowed by the policy and not shown by the recent record.

Also already filed, so this packet does not touch them:

- #1518, 2026-12-16, francisco-carneiro: `JobIdMetricsService.update` stores the raw NaN/Inf on update. Confirmed in `service.py` line `metric.value = metric_value` against `_prepare_metric_value`.
- #1519, 2026-12-16, same author: `run-experiment` CLI reads `args.artifacts`, which `_parse_args` does not define.

## Turnaround

Counted from the day a pull request is actually opened.

- Two weeks: the request can be open. The existing outside requests have not been reviewed in that span. A review is possible and not the pattern.
- Three weeks: same evidence. #1459 is already past this with no reply.
- Four weeks, and through 2027-02-15: a merge is possible because the project is active and the change is a tested bugfix on a bug they have not answered. It is not likely inside three weeks. A merge to `dev` is not release 1.2.4.

## Sentence, only after a merge to `dev`

"I changed the NIST Dioptra worker so a function task bound to one plugin snapshot no longer runs the code from a different snapshot of the same plugin, while an unchanged artifact class still shares helper classes with that task."
