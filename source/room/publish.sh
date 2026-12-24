#!/bin/bash
# copies the finished page and its sources into the repository
set -e; A=/home/user/realroom; R=/home/user/tidy-houses; cd $A
P=$(grep -o 'game-[0-9a-f]*\.pck' site/index.html | head -1)
cp site/{index.html,sound.js,catalog.json,mats.json,finishes.json,start.json,start_beach.json,h_room.bin,h_beach.bin,$P} $R/room/
for d in items mats thumbs fin; do cp -r site/$d $R/room/; done
cp *.py *.sh house.js play.js serve.js thumbs.js tour.js $R/source/room/ ; rm -f $R/source/room/edit?.py
mkdir -p $R/source/room/godot $R/source/room/web; cp godot/*.gd godot/*.gdshader godot/*.gdshaderinc godot/project.godot godot/*.tscn godot/*.cfg $R/source/room/godot/ 2>/dev/null || true; cp web/* $R/source/room/web/
echo $P
