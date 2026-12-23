# Run `just` to list recipes.

set shell := ["bash", "-euo", "pipefail", "-c"]

# The project's virtualenv decides what Python imports. A PYTHONPATH from the shell (ROS's
# setup.bash, for one) adds another Python's packages, and pytest loads their plugins.
export PYTHONPATH := ""

default:
    @just --list

# Every check CI runs. Must be green before merging.
# Rust first: its build is the baton-detect the Python contract test runs.
check: check-rs check-py fixtures-audit

# Run `just check` before every `git push` (.githooks/pre-push).
install-hooks:
    git config core.hooksPath .githooks
    @echo "pre-push hook installed: git push runs just check first"

# Python: lint, format, types, import boundaries, tests with coverage.
check-py:
    uv sync --locked
    uv run ruff check .
    uv run ruff format --check .
    uv run mypy
    uv run lint-imports
    uv run pytest --cov --cov-report=term

# Rust: format, clippy with warnings as errors, tests.
check-rs:
    cargo fmt --all --check
    cargo clippy --workspace --all-targets --locked -- -D warnings
    cargo test --workspace --locked

# Fail if anything under fixtures/ contains a path outside the sandbox, an email or a key.
fixtures-audit:
    uv run tools/capture/capture.py audit fixtures

# Regenerate fixtures/herdr from the installed herdr. Needs a running server;
# pass e.g. `--herdr-session NAME` to target a named session.
fixtures-herdr *ARGS:
    uv run tools/capture/capture.py {{ARGS}} herdr-ref

# Live smoke test against the installed herdr, in a throwaway session. Not part of check or CI.
smoke:
    uv run pytest -m live -v

# Slice 0 end to end against a real herdr, in a throwaway session, with fake agents. Spends no quota.
demo-test:
    uv run pytest -m live tests/integration/test_demo_live.py -v

# Record the same flow as docs/assets/demo.gif: herdr's client, fake agents, a real batond.
demo *ARGS:
    tools/demo/demo.sh {{ARGS}}

# The benchmark: baton's scheduler against simulated agents, on simulated time.
# Writes bench/results/<date>.md; the same seed gives the same results.
bench *ARGS:
    cargo build --release --locked -p baton-detect
    BATON_DETECT_BIN=target/release/baton-detect PYTHONPATH=bench uv run python -m baton_bench {{ARGS}}

# Redraw the README's figures (docs/assets/readme) from tools/readme-figures/figures.html.
readme-figures:
    uv run --no-project --with playwright --with pillow python tools/readme-figures/render.py

# Regenerate the JSON Schemas in schemas/ after deliberately changing a contract model.
schemas:
    uv run python -c "from pathlib import Path; from baton_herdr.core.schemas import write_all; write_all(Path('schemas'))"

# Apply formatting and safe lint fixes.
fmt:
    uv run ruff check --fix .
    uv run ruff format .
    cargo fmt --all

# Run the test suites only.
test:
    uv run pytest
    cargo test --workspace --locked

# The skill's zip, from its private repository (../baton-skill, or BATON_SKILL_DIR), into
# that repository's dist/. Never part of a release.
skill-zip:
    tools/skill/pack.sh "$(sed -n 's/^version = "\(.*\)"/\1/p' pyproject.toml | head -1)"
