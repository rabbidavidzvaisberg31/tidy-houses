#!/bin/bash
# puts the current web version inside the app: only the files this version uses
set -e; cd "$(dirname "$0")/.."; rm -rf room; mkdir room
P=$(grep -o 'game-[0-9a-f]*\.pck' ../room/index.html | head -1)
# the houses lie in a repository of their own
H=${HOUSES:-${RUNNER_TEMP:-/tmp}/tidy-houses-files}
[ -d "$H/h" ] || for i in 1 2 3; do rm -rf "$H"; git clone -q --depth 1 https://github.com/rabbidavidzvaisberg31/tidy-houses-files "$H" && break; sleep 20; done
cp ../room/*.{html,js,wasm,json,bin,txt} "../room/$P" room/; cp "$H"/h/*.bin room/; cp -R ../room/{items,thumbs,mats,fin,fonts,shop,tut,peek} room/
python3 tools/public.py
# every file on the list must really be there
python3 - <<'PY'
import os,re
s=open('room/index.html').read();n=[f for f in re.findall(r'\bstart_(\w+)\.json',s) if not os.path.exists(f'room/h_{f}.bin')]
assert not n and os.path.exists('room/h_beach.bin'),('houses missing',n)
PY
du -sh room | cut -f1
