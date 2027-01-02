#!/bin/bash
cd "$(dirname "$0")"; G=/home/user/dl/Godot_v4.5-stable_linux.x86_64
python3 shlist.py
timeout 60 $G --headless --path godot --import > .log0 2>&1
timeout 60 $G --headless --path godot --export-pack Web ../site/game.pck > .log 2>&1; ERR=$(cat .log0 .log | grep -iE "error|at:" | head -12)
PACK=game-$(sha1sum site/game.pck | cut -c1-8).pck; cp site/game.pck site/$PACK; cp --update=none /home/user/tidy/dist/engine.js /home/user/tidy/dist/engine.wasm site/; mkdir -p site/tut; cp web/tut/* site/tut/ 2>/dev/null; cp web/index.html web/drape.js web/town.js web/townmap.js web/kinds.js web/feast.js web/made.js web/cab.js web/plan.js web/build.js web/ideas.js web/keys.js web/tutor.js web/peek.js web/sound.js web/weather.js web/sw.js web/towns.txt web/zones.txt web/LICENSES.txt web/PRIVACY.txt site/ 2>/dev/null; python3 pages.py
for h in room beach vic craft villa ranch tiny lodge school factory barca deco greek glas pomo shot prair kyoto vien brown riad cargo tudor treeh seven castle paris lhouse singa baire auck sanaa haiti gonda haban beij hanok lagos telav scot thai sydn pueb djen hanoi nasr andal gyre gyrea gyreb gyrec oasis cairo levan jord stak tokyo marin queen persi tashk hoop hoopa hoopb hoopc havel himal colon cape onda recre libr svalb torf dacha pent penta pentb pentc pentd cotta mill octa sheph cabo afram sanfr earth dome dutch cresc chato bavar bohem calco neco farmh neocl venez montr wald club sailb jer grdn prk splt van camper tent yach hbot bunkr sovi mobil eigh bauh swah palaf finca spanish chalet; do [ site/$h.bin -nt site/h_$h.bin ] && node slimhouse.mjs site/$h.bin site/h_$h.bin; done
mkdir -p site/hd; cp -u hdout/*.jpg site/hd/; sed -i "s/__HD__/$(ls site/hd | sed -n 's/_d.jpg$//p' | tr '\n' ' ' | sed 's/ $//')/" site/index.html   # the sharper surfaces of the high picture quality
sed -i "s/__WASM__/$(stat -c%s site/engine.wasm)/; s/__PCK__/$(stat -c%s site/game.pck)/; s/__PACK__/$PACK/g" site/index.html 2>/dev/null; python3 stamp.py
python3 lampchk.py; python3 modchk.py
[ -z "$ERR" ] || { echo "$ERR"; exit 1; }
