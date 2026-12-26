#!/bin/bash
# puts the working copy together for a look at port 8124
cd "$(dirname "$0")"; D=/home/user/rrdev; cp godot/*.gd godot/*.gdshader godot/*.gdshaderinc godot/project.godot $D/godot/; cp web/* $D/web/; cp build.sh slimhouse.mjs $D/; cp site/h_street.bin site/start*.json $D/site/; cp site/mats/pic_{leaf,asph,sign,lawn,sand,brick,grav}_d.jpg $D/site/mats/; cd $D && ./build.sh | head
G=/home/user/dl/Godot_v4.5-stable_linux.x86_64; for f in main street yard; do timeout 20 $G --headless --path godot --check-only --script $f.gd 2>&1 | grep -A2 "ERROR" | head -6; done
