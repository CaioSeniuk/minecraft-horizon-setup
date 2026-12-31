#!/usr/bin/env bash
# Runs install.sh against a fake launcher. Usage: ./tests/run.sh
# The functions below are called through check(), which ShellCheck cannot follow.
# shellcheck disable=SC2329
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TEST_DIR="$(mktemp -d)"
trap 'rm -rf "$TEST_DIR"' EXIT
mkdir "$TEST_DIR/bin"
cp "$REPO_DIR/tests/fake-horizon-launcher" "$TEST_DIR/bin/horizon-launcher"
cp "$REPO_DIR/tests/fake-curl" "$TEST_DIR/bin/curl"
# install.sh runs from a copy of the repository whose pack downloader is a fake.
export FAKE_REPO_DIR="$TEST_DIR/repo"
mkdir "$FAKE_REPO_DIR"
cp -R "$REPO_DIR/install.sh" "$REPO_DIR/instance" "$REPO_DIR/native-mods" "$FAKE_REPO_DIR/"
cp "$REPO_DIR/tests/fake-fetch-packs.py" "$FAKE_REPO_DIR/fetch_packs.py"
VERSION="$(sed -n 's/^HORIZON_VERSION=".*:-\(.*\)}"/\1/p' "$REPO_DIR/install.sh")"
failures=0

check() {
  local name="$1"
  shift
  if "$@"; then echo "ok   $name"; else echo "FAIL $name"; failures=$((failures + 1)); fi
}

# Example: run_install scenario-name n FAKE_INSTALLED=x
run_install() {
  export FAKE_ROOT="$TEST_DIR/$1"
  local answer="$2"
  shift 2
  mkdir -p "$FAKE_ROOT"
  env "$@" PATH="$TEST_DIR/bin:$PATH" "$FAKE_REPO_DIR/install.sh" <<<"$answer" >"$FAKE_ROOT/out" 2>&1
}

# Runs the script as the README one-liner does, with no repository files beside it.
run_without_clone() {
  export FAKE_ROOT="$TEST_DIR/$1"
  mkdir -p "$FAKE_ROOT"
  env FAKE_CURL_EXIT="$2" PATH="$TEST_DIR/bin:$PATH" bash <(cat "$REPO_DIR/install.sh") <<<"n" >"$FAKE_ROOT/out" 2>&1
}

called() { grep -qF -- "$1" "$FAKE_ROOT/calls.log"; }
not_called() { ! called "$1"; }
fails() { ! "$@"; }
same_files() { diff -r "$1" "$2"; }

enabled_mods_exist() {
  local mod
  while read -r mod; do
    [[ -f "$REPO_DIR/native-mods/$mod.hmod" || -f "$REPO_DIR/instance/horizon-mods/$mod.hmod" ]] || return 1
  done < <(sed -n 's/^mod\.\(.*\):true$/\1/p' "$REPO_DIR/instance/horizon-mods.txt")
}

check "every enabled mod is in the repo" enabled_mods_exist
check "no waypoint coordinates are published" fails grep -rqE '^waypoint_v[0-9]+=' "$REPO_DIR/instance"

check "install without build succeeds" run_install decline n
home="$FAKE_ROOT/instances/minecraft-horizon-setup-2"
check "missing Horizon build is installed" called "install $VERSION"
check "native mods are copied" same_files "$REPO_DIR/native-mods" "$home/horizon-native-mods"
check "hidden mod settings are imported" test -f "$home/horizon-mods/.horizon-mod-data/minimap_worldmap_waypoints_reworked/settings.ini"
check "instance is pinned" called "instance version minecraft-horizon-setup-2 $VERSION"
check "instance is selected" called "instance select minecraft-horizon-setup-2"
check "declining does not trust native code" not_called "--trust-native-code"

check "install with build succeeds" run_install accept y FAKE_INSTALLED="$VERSION"
check "installed Horizon build is not downloaded again" fails grep -q '^install ' "$FAKE_ROOT/calls.log"
check "accepting builds the native mods" called "native-build --instance minecraft-horizon-setup-2 --trust-native-code"

check "failed build is reported" fails run_install broken y FAKE_RUST_EXIT=1
check "failed build stops before native-build" not_called "native-build"

check "install without a clone succeeds" run_without_clone remote 0
home="$FAKE_ROOT/instances/minecraft-horizon-setup-2"
check "downloaded native mods are copied" same_files "$REPO_DIR/native-mods" "$home/horizon-native-mods"
check "bundled packs are imported" test -f "$home/resourcepacks/RAYs_3D_Rails_v3.8-horizon.zip"
check "fetched packs are imported" test -f "$home/resourcepacks/fetched.zip"

check "failed pack download is reported" fails run_install no-packs n FAKE_PACKS_EXIT=1
check "failed pack download creates no instance" test ! -e "$FAKE_ROOT/calls.log"
check "the source folder never receives fetched packs" test ! -e "$FAKE_REPO_DIR/instance/resourcepacks/fetched.zip"

check "failed download is reported" fails run_without_clone offline 22
check "failed download creates no instance" test ! -e "$FAKE_ROOT/calls.log"

check "pack downloader unit tests pass" python3 "$REPO_DIR/tests/test_fetch_packs.py"
check "verifier unit tests pass" python3 "$REPO_DIR/tests/test_verify.py"

echo "$failures failure(s)"
exit "$((failures > 0))"
