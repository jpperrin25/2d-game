#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
godot=$("$here/tools/resolve-godot.sh")
echo "=== Godot ==="
"$godot" --version
echo "=== Contrat du monde ==="
python3 -B "$here/tests/test_world.py"
echo "=== Contrat des assets ==="
python3 -B "$here/tests/test_assets.py"
echo "=== Import / compilation Godot ==="
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
export XDG_DATA_HOME="$tmp/data"
export XDG_CONFIG_HOME="$tmp/config"
export XDG_CACHE_HOME="$tmp/cache"
mkdir -p "$XDG_DATA_HOME" "$XDG_CONFIG_HOME" "$XDG_CACHE_HOME"
check() {
  local name=$1; shift
  if ! "$@" 2>&1 | tee "$tmp/$name.log"; then return 1; fi
  if grep -Eq 'SCRIPT ERROR:|Parse Error:|(^|[[:space:]])ERROR:' "$tmp/$name.log"; then
    printf 'Échec détecté dans le journal %s\n' "$name" >&2; return 1
  fi
}
check import "$godot" --headless --path "$here" --editor --import --quit
echo "=== Lancement du jeu ==="
check smoke "$godot" --headless --path "$here" --quit-after 120
echo "=== Scénarios de jeu ==="
test -f "$here/tests/test_runtime.gd"
check runtime "$godot" --headless --path "$here" --script res://tests/test_runtime.gd --fixed-fps 60
check exploration "$godot" --headless --path "$here" --script res://tests/test_exploration_ui.gd --fixed-fps 60
check depth "$godot" --headless --path "$here" --script res://tests/test_depth.gd --fixed-fps 60
check campaign_v22 "$godot" --headless --path "$here" --script res://tests/test_campaign_v22.gd --fixed-fps 60
check touch_v22 "$godot" --headless --path "$here" --script res://tests/test_touch_v22.gd --fixed-fps 60
check morph_tunnels "$godot" --headless --path "$here" --script res://tests/test_morph_tunnels.gd --fixed-fps 60
check boss_phases "$godot" --headless --path "$here" --script res://tests/test_boss_phases.gd --fixed-fps 60
check ladder_exit "$godot" --headless --path "$here" --script res://tests/test_ladder_exit.gd --fixed-fps 60
check keyboard_layout "$godot" --headless --path "$here" --script res://tests/test_keyboard_layout.gd --fixed-fps 60
check cannon_v23 "$godot" --headless --path "$here" --script res://tests/test_cannon_v23.gd --fixed-fps 60
check ordinary_v23 "$godot" --headless --path "$here" --script res://tests/test_ordinary_enemies_v23.gd --fixed-fps 60
check zone_discovery_v23 "$godot" --headless --path "$here" --script res://tests/test_zone_discovery_v23.gd --fixed-fps 60
check zone_routes_v23 "$godot" --headless --path "$here" --script res://tests/test_zone_routes_v23.gd --fixed-fps 60
check boss_powers_v23 "$godot" --headless --path "$here" --script res://tests/test_boss_powers_v23.gd --fixed-fps 60
echo 'Recette automatisée OK (ne remplace pas un playtest graphique).'
