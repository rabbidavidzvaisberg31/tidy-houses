#!/bin/bash
# puts the working copy together for a look at port 8124
cd "$(dirname "$0")"; D=/home/user/rrdev; S=/tmp/claude-0/s/865137171667/scratchpad; mkdir -p $D/godot $D/web $D/site; cp -u -r --preserve=timestamps site/. $D/site/; cp godot/*.gd godot/*.gdshader godot/*.gdshaderinc godot/project.godot $D/godot/; cp -r web/* $D/web/; cp -u /home/user/townout/*.bin $D/site/; cp build.sh slimhouse.mjs pages.py stamp.py $D/; cd $D && ./build.sh | head
G=/home/user/dl/Godot_v4.5-stable_linux.x86_64; for f in main street yard grow; do timeout 20 $G --headless --path godot --check-only --script $f.gd 2>&1 | grep -A2 "ERROR" | head -6; done
