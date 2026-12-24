#!/bin/bash
cd "$(dirname "$0")"; G=/home/user/dl/Godot_v4.5-stable_linux.x86_64
timeout 60 $G --headless --path godot --import 2>&1 | grep -iE "error|at:" | head -8
timeout 60 $G --headless --path godot --export-pack Web ../site/game.pck 2>&1 | grep -iE "error|at:" | head -12
cp -n /home/user/tidy/dist/engine.js /home/user/tidy/dist/engine.wasm site/; cp web/index.html web/sound.js site/ 2>/dev/null
sed -i "s/__WASM__/$(stat -c%s site/engine.wasm)/; s/__PCK__/$(stat -c%s site/game.pck)/" site/index.html 2>/dev/null; true
