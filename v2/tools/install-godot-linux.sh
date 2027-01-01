#!/usr/bin/env bash
# Install official checked portable Godot, without sudo.
set -euo pipefail
version=4.8-stable
archive=Godot_v4.8-stable_linux.x86_64.zip
bin=Godot_v4.8-stable_linux.x86_64
sha=3b56f9fe8f0ea24c9af9ed820d6f7897664aef4aa0fba5fa8cfc2ed6022782bba1a7a1ca69b940e680b0e942b3e154c651db1609c9eb9c96f31f2fad8352193b
dest="${GODOT_INSTALL_DIR:-$HOME/.local/opt/orpheus-godot-4.8}"
if [[ $(uname -s) != Linux || $(uname -m) != x86_64 ]]; then
  printf 'Installer prévu pour Linux x86_64. Pour les autres plateformes : https://godotengine.org/download/\n' >&2
  exit 2
fi
mkdir -p "$dest"
if [[ ! -x "$dest/$bin" ]]; then
  tmp=$(mktemp -d)
  trap 'rm -rf -- "$tmp"' EXIT
  curl --fail --location --retry 2 --connect-timeout 15 --max-time 240 "https://github.com/godotengine/godot-builds/releases/download/$version/$archive" -o "$tmp/$archive"
  (cd "$tmp"; printf '%s  %s\n' "$sha" "$archive" | sha512sum -c -; unzip -q "$archive"; chmod u+x "$bin")
  mv -- "$tmp/$bin" "$dest/$bin"
fi
"$dest/$bin" --version
printf 'Godot : %s/%s\n' "$dest" "$bin"
