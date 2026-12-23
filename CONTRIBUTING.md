# Contributing

Thanks for looking. baton is small and opinionated; a short conversation first saves work
on both sides.

- **Bugs:** open an issue with the bug template. Include:
  - `baton version`, `baton doctor`, and the agent and herdr versions;
  - the lines of `journalctl --user -u baton` around the problem.

  Never paste tokens, keys or private paths.
- **A wrong state for an agent screen** (a limit not seen, a prompt misread): attach the
  screen. `tools/capture/` records one with paths, names and keys masked (see
  `fixtures/README.md`). Rules change only with a recorded screen as evidence.
- **Features:** open an issue first. Larger changes need an ADR in `docs/adr/` (see the
  README there); scope is set by ADR 0008.

## Making a change

```bash
uv sync
just install-hooks   # once: git push then runs just check first, and stops if it fails
just check           # lint, format, types, import contracts, Python and Rust tests, fixture audit
```

- `just check` must pass; CI runs the same.
- Keep commits small, in [Conventional Commits](https://www.conventionalcommits.org/)
  style (`feat(scheduler): …`, `fix(detect): …`).
- New behaviour comes with tests. Decisions are pure functions tested as tables;
  `core/` imports nothing else from baton.
- Detection rules live in `crates/baton-detect/rules/`. A change that alters answers
  regenerates `tests/golden/classify.jsonl`
  (`UPDATE_GOLDEN=1 uv run pytest tests/integration/test_classify_golden.py`); the diff
  shows what changed.
- User-visible changes get a line under `[Unreleased]` in `CHANGELOG.md`.
- A release needs its wheel's SHA-256 in `install.sh` and `install.ps1` before the tag. Last,
  after every other change: `uvx uv@0.13.10 build --wheel --out-dir /tmp/wheel`, then
  `tools/release/check-pins.sh <version> /tmp/wheel/*.whl` prints it and says what is missing.

baton is under the Business Source License 1.1 ([LICENSE](LICENSE)), and licenses for
production use are sold. A pull request can be merged only if its author agrees, in the
pull request, that Selman Özdemir may distribute the contribution under the Business
Source License 1.1, under the commercial licenses sold for baton, and under Apache-2.0 from each version's
Change Date. Contributors are listed in [CONTRIBUTORS.md](CONTRIBUTORS.md).
