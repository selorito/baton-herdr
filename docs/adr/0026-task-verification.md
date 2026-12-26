---
status: proposed
date: 2026-12-25
---

# Task verification: a check command the user owns, run before and after the agent

## Context and Problem Statement

A task completes when the agent ends its turn with `[[BATON:END status=done]]`
(`scheduler/runner.py`). Nothing checks the claim. An agent can say "done" while the
project's tests fail, and baton reports the task as completed. The operator, who is
often away from the machine (ADR 0009), reads that notice and trusts it.

How should baton decide that a task is really done, without letting an agent grade
its own work and without running commands nobody approved?

## Decision Drivers

- The agent that did the work must not decide whether the work passes (ADR 0005).
- Running a command is running code on the operator's machine. The operator owns that
  decision.
- A task with nothing to check against must still be able to close, and must say so.
- Every result is an event in the log, and every label is a projection of it (ADR 0002).
- Checks must be bounded in time and in the effort spent on fixing.

## Considered Options

1. Trust the agent's end mark, as now.
2. Let the agent choose and run its own check.
3. A check command that the user owns, run by baton before and after the agent.

## Decision Outcome

Chosen option: **3**.

### Who sets the command

- **Only the user sets the check command**, per task or per project.
- A command the user wrote is allowed. baton does not ask again.
- A command an agent proposes is shown to the user, who approves or refuses it. Until
  approved it is not run.
- A command from any other source (a file in the workdir, an agent's output) is a
  proposal, never a setting.

### No command

A task without a check command closes with the label **unverified**. It is completed,
and the notice says that nothing checked it.

### The baseline

The command also runs **once at the start of the task**, before the agent is prompted.
That result is the **baseline** and is appended to the log. A check that already failed
at the start is judged against it: a task is not blamed for what was broken before.

### Limits

- A check run is limited to **10 minutes**. A run that exceeds it counts as failed and
  is recorded with the reason `timeout`.
- When the check fails after the agent said "done", the **same agent** gets up to
  **two extra turns** to fix it. The failure output is part of the prompt. There is no
  hand-off to another agent for this. Hand-offs stay for limits and crashes (ADR 0006).
- If the check still fails after the second extra turn, the task needs the operator
  (`NEEDS_HUMAN`).

### Test files changed

baton compares the git state of the workdir at the start of the task with its state at
the end. If a test file differs (added, changed or deleted), a passing check is not
trusted: the result is **needs review**. An agent can make a check pass by editing the
check. Which paths count as test files is a setting with a conventional default
(`tests/`, `test_*.py`, `*_test.*`, `*.spec.*`).

### Where it lives

- The **`Verifier` interface** is a `typing.Protocol` in `core`, with a fake for tests.
  It takes the command, the workdir and the time limit, and returns the exit status,
  the output tail and the duration.
- The **runner of the command is a separate Rust program**, in the same workspace as
  `baton-detect` (ADR 0011). Python starts it and reads one NDJSON answer, whose shape
  is defined by JSON Schema in `schemas/`. A separate process can be killed with its
  whole process tree at the time limit, which a Python subprocess does not do on
  every system.
- New events: the check started, the check finished (exit status, reason, baseline or
  final), and the test-file comparison. The labels *unverified*, *needs review* and
  *verified* are folded from them in `core/projection.py`. They are not stored.

### Consequences

- Good:
  - "Done" means something, and the notice says how much.
  - The agent cannot approve its own work or pick its own command.
  - Everything is in the log, so a check can be explained afterwards.
- Bad:
  - A second Rust binary to build, ship and sign in the release matrix.
  - A check that runs before the agent costs time on every task that has a command.
  - Test-file detection by path is a heuristic. It can flag a harmless change.
- Neutral:
  - Tasks without a command behave as today, with a label.
  - The label names are not statuses. `TaskStatus` is untouched until the
    implementation.
  - `tests/integration/test_unverified_done.py` documents the
    no-command case (the "unverified" label) as a strict xfail. The PR that adds the label
    removes it. The failing-command case gets its own test in the PR that connects
    verification to the runner.
