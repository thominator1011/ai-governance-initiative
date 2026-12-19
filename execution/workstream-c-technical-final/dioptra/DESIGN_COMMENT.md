# Draft comment for Dioptra issue #1497

Do not post this until Thomas approves. Do not open a pull request first.

Issue rechecked 2026-12-19: https://github.com/usnistgov/dioptra/issues/1497
Still open. No comments. No closing pull request. Base `dev` remains `9bcf45f031d42aaf9d5d808709c4d86c4b0461c4`.

On unmodified `dev`, with the package imported from that tree, a dual-role plugin whose task snapshot multiplies by 3 and whose artifact snapshot multiplies by 2 writes `20` rather than `30`.

The held patch is `execution/workstream-c/dioptra/0001-run-the-task-plugin-snapshot.patch`. Five unit tests on the patched tree passed. A separate check changed only the helper `types.py` in the artifact snapshot and left `artifacts.py` identical. The patched run wrote `box:30:task`: the task snapshot ran, `isinstance` succeeded, and the helper method came from the task snapshot, not the artifact snapshot. That is the remaining provenance hole.

## Comment text

Thanks for writing the three options down before a pull request. I reproduced the failure on current `dev` and want to check one design point before sending code.

On unmodified `dev`, a dual-role plugin whose task snapshot returns 30 and whose artifact snapshot returns 20 runs the artifact copy. The task result is `20` rather than `30`. A fix cannot just import the two snapshots as two packages. `DatasetArtifactTask.serialize` in `dioptra_optic` keeps the dataset only when `isinstance(contents, Dataset)` succeeds. Two class objects with the same source fail that check and the dataset is dropped.

I tried a fourth arrangement, short of the three you listed:

1. `import_temp` puts `sys.modules` and the pyplugs registry back the way it found them.
2. Files with no artifact task are skipped.
3. If the artifact file's bytes match the task tree, the import uses the task tree, so `isinstance` still sees one class.
4. If the artifact file differs, that file is executed for its class, its registrations are dropped, and the task snapshot is imported for the function tasks.

That makes the 20-versus-30 case write `30`, and it keeps `isinstance` when only `tasks.py` changed. It does not execute a helper that differs only in the artifact snapshot while the artifact file itself is unchanged. In that case the helper method still comes from the task package.

I do not think that hole can be closed and `isinstance` preserved at the same time. If the helper's class is the artifact snapshot's class, it is not the task snapshot's class, and the optic check fails. The remaining choices are the ones you already named, or a narrower variant: fail or warn when a sibling module differs, instead of silently running the task copy.

Would a pull request along that fourth arrangement be useful, with the sibling-module case documented as a remaining hole, or would you rather the patch fail when a sibling differs? I will not send a large competing implementation until you say which of those you want. If a pull request is welcome, I will add the GitHub account to `CONTRIBUTORS.md` in that pull request, as `CONTRIBUTING.md` requires.
