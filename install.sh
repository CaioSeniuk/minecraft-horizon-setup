#!/usr/bin/env bash
# Installs this Horizon setup as a NEW instance; existing instances are never touched.
# Usage: ./install.sh, or without cloning:
#   bash <(curl -fsSL https://raw.githubusercontent.com/CaioSeniuk/minecraft-horizon-setup/main/install.sh)
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARBALL_URL="https://github.com/CaioSeniuk/minecraft-horizon-setup/archive/refs/heads/main.tar.gz"
# The settings and native mods were saved from this build. Newer ones may not accept the mods.
HORIZON_VERSION="nightly-2026-12-30-66610a2"

fail() {
  echo "Erro: $*" >&2
  exit 1
}

# Stops early when a required program is missing. Example: require_command python3 "instale o Python 3"
require_command() {
  command -v "$1" >/dev/null || fail "'$1' não encontrado; $2"
}

# Run without a clone, the script has no files beside it, so it downloads them. Example: fetch_repo_if_missing "$tmp"
fetch_repo_if_missing() {
  if [[ -d "$REPO_DIR/instance" && -d "$REPO_DIR/native-mods" ]]; then
    return
  fi
  require_command curl "instale o curl"
  REPO_DIR="$1/repo"
  mkdir "$REPO_DIR"
  echo "Baixando os arquivos (cerca de 95 MB)..."
  curl -fsSL "$TARBALL_URL" | tar -xz -C "$REPO_DIR" --strip-components=1 ||
    fail "não consegui baixar $TARBALL_URL; confira a internet e tente de novo"
}

# Downloads the pinned Horizon build unless it is already here. Example: install_horizon_version
install_horizon_version() {
  if horizon-launcher versions --installed | grep -qE "(^|[[:space:]])${HORIZON_VERSION}([[:space:]]|$)"; then
    return
  fi
  horizon-launcher install "$HORIZON_VERSION"
}

# Reads one text field of a JSON object on stdin. Example: json_field id <<<"$json"
json_field() {
  python3 -c 'import json, sys; print(json.load(sys.stdin)[sys.argv[1]])' "$1"
}

# Imports instance/ and prints the launcher's JSON about it. Example: json="$(import_instance "$tmp")"
import_instance() {
  local bundle="$1/minecraft-horizon-setup.zip"
  (cd "$REPO_DIR/instance" && python3 -m zipfile -c "$bundle" ./*)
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

Faltam estes passos para os mods nativos funcionarem:
  1. Abra o horizon-launcher e entre na sua conta do Minecraft
  2. horizon-launcher prepare --version $HORIZON_VERSION
     (sem o Minecraft instalado, acrescente --download)
  3. horizon-launcher rust install
  4. horizon-launcher native-build --instance "$1" --trust-native-code
EOF
}

# Native mods run unsandboxed, so trusting them stays the user's decision. Example: build_native_mods minecraft-horizon-setup
build_native_mods() {
  local answer=""
  echo "Os mods nativos são compilados aqui e rodam com as suas permissões, sem isolamento."
  read -r -p "Confia neles e quer compilar agora? [s/N] " answer || true
  if [[ "$answer" != [sS] ]]; then
    print_build_steps "$1"
    return
  fi
  horizon-launcher prepare --version "$HORIZON_VERSION" &&
    horizon-launcher rust install &&
    horizon-launcher native-build --instance "$1" --trust-native-code ||
    { print_build_steps "$1"; fail "a compilação dos mods nativos não terminou"; }
}

main() {
  local instance_json instance_id instance_home
  require_command horizon-launcher "instale o Horizon (no Arch: yay -S horizon-launcher-bin)"
  require_command python3 "instale o Python 3"
  WORK_DIR="$(mktemp -d)"
  trap 'rm -rf "$WORK_DIR"' EXIT

  fetch_repo_if_missing "$WORK_DIR"
  install_horizon_version
  instance_json="$(import_instance "$WORK_DIR")"
  instance_id="$(json_field id <<<"$instance_json")"
  instance_home="$(json_field home <<<"$instance_json")"
  copy_native_mods "$instance_home"
  horizon-launcher instance version "$instance_id" "$HORIZON_VERSION"
  horizon-launcher instance select "$instance_id"
  echo "Instância '$instance_id' criada em $instance_home"
  build_native_mods "$instance_id"
}

main "$@"
