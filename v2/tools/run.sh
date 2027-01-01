#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
godot=$("$here/tools/resolve-godot.sh")
if [[ ! -f "$here/.godot/global_script_class_cache.cfg" ]]; then
  "$godot" --headless --path "$here" --editor --import --quit
fi
exec "$godot" --path "$here" "$@"
