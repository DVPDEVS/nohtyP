#!/usr/bin/env bash

# Publish compiled wheels under ./src/dist/* to pypi test or release repository.
# installs twine in a venv, see ./docs/pypi_twine.md for authentication configuration
# per now only my accounts are authorized on the pypi repositories. (DVP-F/Carnx)

# prep
set -euo pipefail
STARTDIR=$(pwd)

cleanup() {
    echo "Cleaning remains..."
    # rm pycache
    ./nohtyP/_dev/scripts/sh/clean_cache.sh
    # remove venv
    [ -n "${VIRTUAL_ENV:-}" ] && deactivate || true
    rm -rf "$TEMP_VENV" 2>/dev/null || true
    # return to start
    cd "$STARTDIR" || true
}
trap cleanup EXIT

# dir change to src
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../../../.."

# define targets
TARGET="dist/*"

# arg handling
if (( $# >= 1 )); then
    _MODE="$1"
    else
        cat <<EOF >&2
Usage:
  $0 {test|release}
EOF
        exit 1
fi

# create temporary venv
echo "Creating venv..."
TEMP_VENV=$(mktemp -d)
python -m venv "$TEMP_VENV"

# shellcheck disable=SC1091 >&2
source "$TEMP_VENV/bin/activate"

# update/install deps and then build
echo "Installing build dependencies..."
python3 -m pip install --upgrade pip  &> /dev/null 1> /dev/null 2> /dev/null
python3 -m pip install --upgrade twine  &> /dev/null 1> /dev/null 2> /dev/null
echo "Verifying dependencies..."
python3 -m pip check

# try to upload
case "$_MODE" in
    test)
        python3 -m twine upload -r testpypi dist/*
        ;;
    release)
        # release is blocked while in dev stage
        python3 -m twine upload -r testpypi dist/*
        ;;
    *)
        # this will also trigger with '--help', '-h', etc.
        echo "Unknown upload option: '$_MODE'" >&2
        echo "    Expected 'test' or 'release'!" >&2
        exit 1
        ;;
esac
