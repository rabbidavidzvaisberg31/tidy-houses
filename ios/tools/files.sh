#!/bin/bash
# puts the current web version inside the app: only the files this version uses
set -e; cd "$(dirname "$0")/.."; rm -rf room; mkdir room
P=$(grep -o 'game-[0-9a-f]*\.pck' ../room/index.html | head -1)
cp ../room/*.{html,js,wasm,json,bin,txt} "../room/$P" room/; cp -R ../room/{items,thumbs,mats,fin,fonts,shop,tut,peek} room/
python3 tools/public.py
du -sh room | cut -f1
