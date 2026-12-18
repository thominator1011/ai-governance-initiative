# Pull request draft

Do not open this until Thomas approves. NIST will not accept it unless the submitting account is already listed in `CONTRIBUTORS.md`. Add that line in the same pull request. Do not invent the account name here.

Base branch: `dev` at `9bcf45f031d42aaf9d5d808709c4d86c4b0461c4` (2026-12-16).
Patch: `0001-run-the-task-plugin-snapshot.patch`
Suggested branch: `fix/dual-role-task-snapshot`

## Title

fix(sdk): run function tasks from the task-plugin snapshot

## Body

Fixes #1497.

A plugin bound in both roles, at two snapshots, ran its function tasks from the artifact-plugin snapshot. The job still recorded the task-plugin snapshot. `_create_engine_schema` imported the artifact copy under the plugin's package name, `@pyplugs.register` stored those functions, and `import_temp` left the module and the registry in place. The later import of the task copy never ran.

`import_temp` now restores `sys.modules` and the pyplugs registry. Schema generation skips files that declare no artifact tasks, and it no longer leaves the package pinned to `.dioptra/serialize`. When the artifact file is byte-identical to the task-plugin file, the class is loaded from the task-plugin tree, so a helper class shared with the function tasks stays one object. `extra/plugins/dioptra_optic/artifacts.py` relies on that for `isinstance(contents, Dataset)`. When the artifact file differs, that file supplies the serializer and function tasks still load from the task snapshot.

Issue #1497 asked which of three designs to use before a pull request. This does not reject independent role pins, and it does not import the two roles under different package names. A helper that changed only in the artifact snapshot is still resolved from the task package when the artifact file itself is unchanged. That is what keeps the shared class identical. I can change that if you would rather fail the job when the two snapshots diverge.

The reproduction is `tests/unit/sdk/utilities/test_dual_role_plugin_snapshot.py`. On unmodified `dev` the reported case writes `20` where the task snapshot returns `30`.
