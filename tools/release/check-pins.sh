#!/usr/bin/env bash
# Checks that install.sh and install.ps1 install VERSION by default and know the SHA-256 of
# its wheel. The release job runs it on the wheel it built, before anything is published.
#
#   tools/release/check-pins.sh VERSION WHEEL
#
# The wheel is the same, byte for byte, when built from the same files by the same uv, so
# its SHA-256 can be written into the scripts before the tag exists. Its metadata holds
# README.md: a change there changes the SHA-256.
set -euo pipefail

version="$1"
wheel="$2"
root="$(cd "$(dirname "$0")/../.." && pwd)"
if command -v sha256sum >/dev/null 2>&1; then
    sha="$(sha256sum "$wheel" | cut -d' ' -f1)"
else
    sha="$(shasum -a 256 "$wheel" | cut -d' ' -f1)"
fi
echo "baton $version wheel: $sha"

bad=0
need() {
    if ! grep -qF -- "$2" "$root/$1"; then
        echo "$1 lacks: $2" >&2
        bad=1
    fi
}
need install.sh "BATON_VERSION=\"\${BATON_VERSION:-$version}\""
need install.sh "$version) echo $sha ;;"
need install.ps1 "else { \"$version\" }"
need install.ps1 "\"$version\" = \"$sha\""
exit "$bad"
