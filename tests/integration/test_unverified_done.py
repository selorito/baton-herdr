"""A task with no check command closes with the "unverified" label.

A simulated agent ends its turn with the end mark while the workdir holds a failing
test, and no check command is set on the task. ADR 0026 says such a task still
completes, but its notice carries the label "unverified". Today the notice has no label.

This test covers only that case: no command, so the notice says "unverified". Remove the
xfail in the PR that adds the label. "A failing check command does not close the task" is
a different behaviour and gets its own test in the PR that connects verification to the
runner; it is not covered here.
"""

from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime
from typing import TYPE_CHECKING

import pytest

from baton_herdr.adapters import ADAPTERS
from baton_herdr.core.events import TaskCreated
from baton_herdr.core.fakes import FixedClock, InMemoryEventStore, RecordingNotifier
from baton_herdr.core.model import AgentKind, TaskId, TaskStatus
from baton_herdr.core.notify import NoticeKind
from baton_herdr.scheduler.runner import RunnerSettings, TaskRunner

from detector_binary import rust_detector
from simulated_agents import SimulatedAgents

if TYPE_CHECKING:
    from pathlib import Path

NOW = datetime(2026, 12, 25, 9, 0, tzinfo=UTC)
TASK = TaskId("broken-tests")
SETTINGS = RunnerSettings(
    agents=(AgentKind.CODEX,),
    start_timeout_s=2,
    turn_timeout_s=2,
    poll_interval_s=0.05,
    timezone="UTC",
)


@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason="ADR 0026: the unverified label is not added to the notice yet",
)
async def test_a_task_without_a_check_command_completes_as_unverified(tmp_path: Path) -> None:
    (tmp_path / "test_calc.py").write_text("def test_power():\n    assert 2**3 == 9\n")
    clock = FixedClock(NOW)
    store = InMemoryEventStore()
    await store.append(
        [
            TaskCreated(
                occurred_at=NOW,
                task_id=TASK,
                title="power function",
                instructions="Add a power(a, b) function to calc.py with a test.",
                workdir=str(tmp_path),
            )
        ]
    )
    notifier = RecordingNotifier()
    runner = TaskRunner(
        detector=rust_detector(),
        store=store,
        host=SimulatedAgents(clock),
        adapters=ADAPTERS,
        notifier=notifier,
        clock=clock,
        settings=replace(SETTINGS),
    )

    status = await runner.run(TASK)

    # The agent said "done", so the task does close ...
    assert status is TaskStatus.COMPLETED
    done = [n for n in notifier.notices if n.kind is NoticeKind.TASK_COMPLETED]
    assert len(done) == 1
    # ... but no command checked it, so the notice says so.
    assert done[0].label == "unverified"
