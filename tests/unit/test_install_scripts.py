"""The install scripts and the documented commands follow the version in pyproject.toml.

1.5.0 was tagged while its install.sh still installed 1.4.0; these keep that from recurring.
The wheel's checksum itself is checked by the release job (tools/release/check-pins.sh).
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[2]
VERSION = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]


@pytest.mark.parametrize(
    ("script", "default", "pin"),
    [
        ("install.sh", r"BATON_VERSION:-([\d.]+)\}", r"^\s+([\d.]+)\) echo [0-9a-f]{64} ;;"),
        (
            "install.ps1",
            r'BATON_VERSION \} else \{ "([\d.]+)" \}',
            r'^\s+"([\d.]+)" = "[0-9a-f]{64}"',
        ),
    ],
)
def test_script_installs_this_version_and_knows_its_checksum(
    script: str, default: str, pin: str
) -> None:
    text = (ROOT / script).read_text(encoding="utf-8")
    assert re.findall(default, text) == [VERSION]
    assert VERSION in re.findall(pin, text, flags=re.MULTILINE)


@pytest.mark.parametrize("doc", ["README.md", "docs/INSTALL.md"])
def test_documented_command_fetches_this_versions_script(doc: str) -> None:
    text = (ROOT / doc).read_text(encoding="utf-8")
    found = re.findall(r"selorito/baton-herdr/v([\d.]+)/install\.(?:sh|ps1)", text)
    assert found
    assert set(found) == {VERSION}
