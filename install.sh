#!/usr/bin/env bash
# Installs this Horizon setup as a NEW instance; existing instances are never touched.
# Usage: ./install.sh, or without cloning:
#   bash <(curl -fsSL https://raw.githubusercontent.com/CaioSeniuk/minecraft-horizon-setup/v1.0.0/install.sh)
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARBALL_URL="https://github.com/CaioSeniuk/minecraft-horizon-setup/archive/refs/tags/v1.0.0.tar.gz"
# The settings and native mods were saved from this build. Newer ones may not accept the mods.
HORIZON_VERSION="${HORIZON_VERSION:-nightly-2026-12-30-66610a2}"

fail() {
  echo "Error: $*" >&2
  exit 1
}

# Stops early when a required program is missing. Example: require_command python3 "install Python 3"
require_command() {
  command -v "$1" >/dev/null || fail "'$1' not found; $2"
}

# Run without a clone, the script has no files beside it, so it downloads them. Example: fetch_repo_if_missing "$tmp"
fetch_repo_if_missing() {
  if [[ -d "$REPO_DIR/instance" && -d "$REPO_DIR/native-mods" ]]; then
    return
  fi
  require_command curl "install curl"
  REPO_DIR="$1/repo"
  mkdir "$REPO_DIR"
  echo "Downloading the files (about 15 MB)..."
  # -L follows redirects, so --proto keeps every hop on HTTPS.
  curl --proto '=https' --tlsv1.2 -fsSL "$TARBALL_URL" | tar -xz -C "$REPO_DIR" --strip-components=1 ||
    fail "could not download $TARBALL_URL; check your connection and try again"
}

# Downloads the pinned Horizon build unless it is already here. Example: install_horizon_version
install_horizon_version() {
  local installed
  # Captured first: with pipefail, `grep -q` closing the pipe early could make a match look like a failure.
  installed="$(horizon-launcher versions --installed)"
  if grep -qE "(^|[[:space:]])${HORIZON_VERSION}([[:space:]]|$)" <<<"$installed"; then
    return
  fi
  # Horizon keeps only recent nightlies, so the pinned one can disappear.
  horizon-launcher install "$HORIZON_VERSION" ||
    fail "Horizon $HORIZON_VERSION is not available; see 'horizon-launcher versions' and retry with HORIZON_VERSION=<version>"
}

# Reads one text field of a JSON object on stdin. Example: json_field id <<<"$json"
json_field() {
  python3 -c 'import json, sys; print(json.load(sys.stdin)[sys.argv[1]])' "$1"
}

# Works on a copy, so a clone never receives packs it may not redistribute. Example: prepare_instance "$tmp"
prepare_instance() {
  cp -R "$REPO_DIR/instance" "$1/instance"
  mkdir -p "$1/instance/shaderpacks"
  python3 "$REPO_DIR/fetch_packs.py" "$1/instance" || fail "could not get every pack; nothing was installed"
}

# Imports the prepared instance and prints the launcher's JSON about it. Example: json="$(import_instance "$tmp")"
import_instance() {
  local bundle="$1/minecraft-horizon-setup.zip"
  (cd "$1/instance" && python3 -m zipfile -c "$bundle" ./*)
  horizon-launcher instance import "$bundle" --json
}

# Example: copy_native_mods "$HOME/.local/share/horizon/instances/minecraft-horizon-setup"
copy_native_mods() {
  # `instance import` silently drops horizon-native-mods/ (launcher 0.2.168), so copy them by hand.
  mkdir -p "$1/horizon-native-mods"
  cp "$REPO_DIR"/native-mods/*.hmod "$1/horizon-native-mods/"
}

print_build_steps() {
  cat <<EOF

These steps are left for the native mods to work:
  1. Open horizon-launcher and sign in to your Minecraft account
  2. horizon-launcher prepare --version $HORIZON_VERSION
     (add --download if Minecraft is not installed)
  3. horizon-launcher rust install
  4. horizon-launcher native-build --instance "$1" --trust-native-code
EOF
}

# Example: compile_native_mods minecraft-horizon-setup
compile_native_mods() {
  horizon-launcher prepare --version "$HORIZON_VERSION" &&
    horizon-launcher rust install &&
    horizon-launcher native-build --instance "$1" --trust-native-code
}

# Native mods run unsandboxed, so trusting them stays the user's decision. Example: build_native_mods minecraft-horizon-setup
build_native_mods() {
  local answer=""
  echo "The native mods are compiled here and run with your user's permissions, without a sandbox."
  read -r -p "Do you trust them and want to compile now? [y/N] " answer || true
  if [[ "$answer" != [yY] ]]; then
    print_build_steps "$1"
    return
  fi
  if ! compile_native_mods "$1"; then
    print_build_steps "$1"
    fail "the native mods were not fully compiled"
  fi
}

main() {
  local instance_json instance_id instance_home
  require_command horizon-launcher "install Horizon (on Arch: yay -S horizon-launcher-bin)"
  require_command python3 "install Python 3"
  WORK_DIR="$(mktemp -d)"
  trap 'rm -rf "$WORK_DIR"' EXIT

  fetch_repo_if_missing "$WORK_DIR"
  prepare_instance "$WORK_DIR"
  install_horizon_version
  instance_json="$(import_instance "$WORK_DIR")"
  instance_id="$(json_field id <<<"$instance_json")"
  instance_home="$(json_field home <<<"$instance_json")"
  copy_native_mods "$instance_home"
  horizon-launcher instance version "$instance_id" "$HORIZON_VERSION"
  horizon-launcher instance select "$instance_id"
  echo "Created instance '$instance_id' in $instance_home"
  build_native_mods "$instance_id"
}

main "$@"
