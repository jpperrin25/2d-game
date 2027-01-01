#!/usr/bin/env bash
set -euo pipefail
if [[ -n "${GODOT_BIN:-}" ]]; then
  [[ -x "$GODOT_BIN" ]] || { printf 'GODOT_BIN invalide\n' >&2; exit 2; }
  printf '%s\n' "$GODOT_BIN"
elif [[ -x "$HOME/.local/opt/orpheus-godot-4.8/Godot_v4.8-stable_linux.x86_64" ]]; then
  printf '%s\n' "$HOME/.local/opt/orpheus-godot-4.8/Godot_v4.8-stable_linux.x86_64"
elif command -v godot >/dev/null; then
  command -v godot
elif command -v godot4 >/dev/null; then
  command -v godot4
else
  printf 'Godot non trouvé. Exécuter v2/tools/install-godot-linux.sh ou définir GODOT_BIN.\n' >&2
  exit 2
fi
