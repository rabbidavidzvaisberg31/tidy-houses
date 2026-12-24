#!/bin/bash
# Rebuild: bake art, convert, export, assemble dist/. Needs GODOT (4.5) and a slim web engine in ENGINE.
set -e; cd "$(dirname "$0")"; G=${GODOT:-godot}; E=${ENGINE:-engine}
if [ "$1" = art ]; then (cd art; for r in items beach pent tree castle; do python3 bake.py $r 2>/dev/null & done; wait); $G --headless --path godot -s convert.gd | tail -1; fi
mkdir -p dist; $G --headless --path godot --export-pack Web ../dist/game.pck 2>&1 | grep -iE 'error' | head || true
cp $E/godot.js dist/engine.js; cp $E/godot.wasm dist/engine.wasm; cp web/sound.js dist/; cp web/*.jpg dist/ 2>/dev/null || true
sed "s/__WASM__/$(stat -c%s dist/engine.wasm)/; s/__PCK__/$(stat -c%s dist/game.pck)/" web/index.html > dist/index.html; ls -la dist
