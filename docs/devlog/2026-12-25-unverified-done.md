# 2026-12-25: "done" is not proof (ADR 0026 draft)

## What was found

`TaskRunner.run` completes a task as soon as the agent ends its turn with the end mark.
No test, build or other command is run. A simulated agent that says "done" over a workdir
with a failing test gets a plain "task completed" notice.

## What was added

- `tests/integration/test_unverified_done.py`: reproduces it with the scripted agents.
  It covers only the no-command case: the completion notice carries the label
  `unverified`. It is a strict xfail (`raises=AssertionError`), so it fails for that
  reason only and turns red when the gap is closed by accident. The PR that adds the
  label removes the xfail. "A failing check command does not close the task" gets its own
  test in the PR that connects verification to the runner.
- `docs/adr/0026-task-verification.md` (proposed): the user owns the check command, a
  missing command means "unverified", a baseline run at the start, 10 minutes and two
  extra turns for the same agent, "needs review" when test files changed (git state at
  start against end), and a Python `Verifier` protocol with a separate Rust runner.

## Open

- Not implemented: no change under `src/` or `crates/`.
- The default test-file patterns and the exact event names are left to the
  implementation PR.
- Running pytest here needs `env -u PYTHONPATH -u AMENT_PREFIX_PATH`: the ROS
  `PYTHONPATH` of this machine loads a plugin that fails to import.
