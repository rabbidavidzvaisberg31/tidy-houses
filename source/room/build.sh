#!/bin/bash
cd "$(dirname "$0")"; G=/home/user/dl/Godot_v4.5-stable_linux.x86_64
timeout 60 $G --headless --path godot --import > .log0 2>&1
timeout 60 $G --headless --path godot --export-pack Web ../site/game.pck > .log 2>&1; ERR=$(cat .log0 .log | grep -iE "error|at:" | head -12)
PACK=game-$(sha1sum site/game.pck | cut -c1-8).pck; cp site/game.pck site/$PACK; cp --update=none /home/user/tidy/dist/engine.js /home/user/tidy/dist/engine.wasm site/; cp web/index.html web/sound.js site/ 2>/dev/null
sed -i "s/__WASM__/$(stat -c%s site/engine.wasm)/; s/__PCK__/$(stat -c%s site/game.pck)/; s/__PACK__/$PACK/g" site/index.html 2>/dev/null; true
[ -z "$ERR" ] || { echo "$ERR"; exit 1; }
