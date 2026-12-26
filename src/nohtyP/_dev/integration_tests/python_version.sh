#!/usr/bin/env bash
#
#! Committed version will continue to be rewritten and tested manually by me. (DVP-F/Carnx)
#! The current version is NOT to be used.
#
# test_compat.sh - install and run the package under several Python versions
# (default 3.10, 3.12, 3.13) to check version compatibility.
#
# Builds with build.sh unless --no-build, then per version: throwaway venv, install release wheel, dev wheel and optionally the sdist,
# run built-in smoke test (TBI) and dump metadata. A failing version does not stop the matrix; #TODO: add smoke test calls
# the summary at the end lists each version and the script exits non-zero if any failed.

set -euo pipefail
STARTDIR=$(pwd)

# relative path from this script back to the package origin
# (the repo root, i.e. the directory that contains ./src)
BACKPATH="../../../.."

COMPAT_VERSIONS=${COMPAT_VERSIONS:-"3.10 3.12 3.13"} # python versions under test
COMPAT_TEST_SDIST=${COMPAT_TEST_SDIST:-0} # also install the sdist for every version (pip builds it, needs network)
COMPAT_SKIP_MISSING=${COMPAT_SKIP_MISSING:-0} # skip a version instead of failing when no interpreter is installed

usage() {
    cat <<EOF
Usage: test_compat.sh [--no-build]

  --no-build   reuse the artifacts already present in src/dist/
  -h, --help   show this help

Env:
  COMPAT_VERSIONS     versions to test   (default "3.10 3.12 3.13")
  COMPAT_SKIP_MISSING 1 = skip missing interpreters instead of failing
  COMPAT_TEST_SDIST   1 = also install the sdist (needs network)
EOF
}

# print the "major.minor" version of a given interpreter
interpreter_version() {
    local python_bin=$1
    "$python_bin" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")' 2>/dev/null
}

# find a working interpreter for the requested version
# tries "python<version>" first, then plain "python" if its version matches
resolve_python() {
    local wanted=$1 candidate actual

    for candidate in "python$wanted" python; do
        # not installed, try the next candidate
        if ! command -v "$candidate" >/dev/null 2>&1; then
            continue
        fi

        # broken interpreter, try the next candidate
        if ! actual=$(interpreter_version "$candidate"); then
            continue
        fi

        # exact match only, so "3.1" never matches "3.10"
        if [[ "$actual" == "$wanted" ]]; then
            printf '%s\n' "$candidate"
            return 0
        fi
    done
    # nothing matched
    return 1
}

# install-independent smoke test run inside an activated venv
install_test() {
    echo "Executing..."
    python -m nohtyP
    echo "Metadata:"
    python -c "from importlib.metadata import metadata; [print(f'{k}: {v}') for k,v in metadata('nohtyP').items() if not k == 'Description']"
}

# command line flags
# default behaviour is to build the artifacts first and then test them
BUILD=1
# only the first argument is looked at, every flag is a single word
case "${1:-}" in
    --no-build)
        # reuse whatever is already sitting in src/dist
        BUILD=0
        ;;
    -h|--help)
        usage
        exit 0
        ;;
    "")
        # no arguments, keep the default behaviour from above
        ;;
    *)
        echo "Unknown argument: $1" >&2
        usage >&2
        exit 2
        ;;
esac

# resolve script location and package origin
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ORIGIN_DIR="$(cd "$SCRIPT_DIR/$BACKPATH" && pwd)"
SRC_DIR="$ORIGIN_DIR/src"
DIST_DIR="$SRC_DIR/dist"
BUILD_SCRIPT="$SRC_DIR/nohtyP/_dev/scripts/sh/build.sh"

echo "Script dir:   $SCRIPT_DIR"
echo "Package root: $ORIGIN_DIR"
if [[ ! -d "$SRC_DIR/nohtyP" ]]; then
    echo "ERROR: $SRC_DIR/nohtyP not found, is BACKPATH correct?" >&2
    exit 1
fi

# build
if [[ $BUILD -eq 1 ]]; then
    echo
    echo "=== Building artifacts ==="
    $BUILD_SCRIPT
else
    echo
    echo "Skipping build (--no-build), using existing artifacts"
fi

# find wheels and tarball
echo
echo "=== Collecting artifacts ==="
shopt -s nullglob

## dev wheels
dwhls=("$DIST_DIR"/nohtyp*dev*.whl)

## release wheels
rwhls=("$DIST_DIR"/nohtyp*.whl) ; tmp=()
#* and remove dev wheels from the array
for f in "${rwhls[@]}"; do
    [[ $f == *dev* ]] || tmp+=("$f")
done
rwhls=("${tmp[@]}")

## tarballs
tars=("$DIST_DIR"/nohtyp*.tar.gz)

# report count
echo "Release wheels found: ${#rwhls[@]}"
echo "Dev wheels found:     ${#dwhls[@]}"
echo "Tarballs found:       ${#tars[@]}"

# ensure non-zero count
if [[ ${#rwhls[@]} -eq 0 || ${#dwhls[@]} -eq 0 || ${#tars[@]} -eq 0 ]]; then
    echo "ERROR: artifacts not found in $DIST_DIR" >&2
    exit 1
fi

## pick latest of each (sort -V so --no-build with several builds is sane)
latest_rel=$(printf '%s\n' "${rwhls[@]}" | sort -V | tail -n 1)
latest_dev=$(printf '%s\n' "${dwhls[@]}" | sort -V | tail -n 1)
latest_tar=$(printf '%s\n' "${tars[@]}"  | sort -V | tail -n 1)
echo
echo "Release wheel: $latest_rel"
echo "Dev wheel:     $latest_dev"
echo "Sdist:         $latest_tar"

# report wheel tags and python requirement, both matter for compatibility
echo
echo "=== Wheel metadata ==="
unzip -p "$latest_rel" '*/WHEEL' | grep -E '^Tag:' || true
unzip -p "$latest_rel" '*/METADATA' | grep -iE '^Requires-Python:' || echo "Requires-Python: (not set)"

# compatibility matrix
# every requested version runs in its own venv, a failing version is recorded
# and the next version still runs, so one call reports on the whole matrix
echo
echo "=== Compatibility matrix: $COMPAT_VERSIONS ==="
# flips to 1 as soon as any version fails, drives the final exit code
overall=0
# one "version  PASS/FAIL" line per version, printed in the summary at the end
declare -a summary=()

for ver in $COMPAT_VERSIONS; do
    echo
    echo "############ Python $ver ############"

    # find the interpreter for this version, preferring "python<version>"
    if ! py=$(resolve_python "$ver"); then
        # no interpreter installed for this version
        if [[ "$COMPAT_SKIP_MISSING" == "1" ]]; then
            # opt-in: a version that is not installed is not a failure
            echo "SKIP: no interpreter for Python $ver"
            summary+=("$ver  SKIPPED (no interpreter)")
            continue
        fi
        # default: a missing interpreter counts as a failed version
        echo "ERROR: no interpreter for Python $ver" >&2
        summary+=("$ver  FAIL (no interpreter)")
        overall=1
        continue
    fi

    # show what was actually found, $py can be plain "python" not "python3.x"
    echo "Interpreter: $(command -v "$py") ($("$py" -V 2>&1))"

    # subshell keeps the venv activation and its trap scoped to one version,
    # set +e lets the matrix continue when a version fails
    set +e
    (
        set -euo pipefail
        TEMP_VENV=$(mktemp -d)
        trap 'deactivate 2>/dev/null || true; rm -rf "$TEMP_VENV"' EXIT

        echo "Creating venv..."
        "$py" -m venv "$TEMP_VENV" 1>/dev/null
        # shellcheck disable=SC1091
        source "$TEMP_VENV/bin/activate"
        python -m pip install --upgrade pip 1>/dev/null
        python -m pip check

        echo
        echo "--- release wheel ---"
        python -m pip install --no-cache-dir "$latest_rel"
        python -m pip check
        install_test
        python -m pip uninstall -y nohtyP

        echo
        echo "--- dev wheel ---"
        python -m pip install --no-cache-dir "$latest_dev"
        python -m pip check
        install_test
        python -m pip uninstall -y nohtyP

        if [[ "$COMPAT_TEST_SDIST" == "1" ]]; then
            echo
            echo "--- sdist ---"
            python -m pip install --no-cache-dir "$latest_tar"
            python -m pip check
            install_test
            python -m pip uninstall -y nohtyP
        fi
    )

    # the subshell ran with "set -e", so it stopped at its first broken step instead of carrying on;
    # the failure propagated by `set +e` and did not end this script. $? is 0 only if every step in it passed
    rc=$?
    # turn fail-fast back on for the outer script
    set -e

    # record the outcome and move on to the next version
    if [[ $rc -eq 0 ]]; then
        echo "RESULT: Python $ver PASS"
        summary+=("$ver  PASS")
    else
        echo "RESULT: Python $ver FAIL (exit $rc)"
        summary+=("$ver  FAIL (exit $rc)")
        # any single failing version fails the whole run
        overall=1
    fi
done

# summary
# one line per version plus the overall verdict, exits non-zero on any failure
echo
echo "================ summary ================"
for line in "${summary[@]}"; do
    echo "python $line"
done
echo "========================================="
cd "$STARTDIR" || true
if [[ $overall -ne 0 ]]; then
    echo "RESULT: FAIL"
    exit 1
fi
echo "RESULT: PASS"
