#!/bin/bash
# copies the finished page and its sources into the repository
set -e; A=/home/user/realroom; R=/home/user/tidy-houses; cd $A; python3 stamp.py
P=$(grep -o 'game-[0-9a-f]*\.pck' site/index.html | head -1)
for f in index.html kinds.js feast.js cab.js plan.js build.js PRIVACY.txt privacy.html support.html made.js drape.js tutor.js peek.js sound.js weather.js sw.js sums.txt towns.txt zones.txt catalog.json mats.json finishes.json houses.json books.json start.json start_beach.json start_vic.json start_craft.json start_villa.json start_ranch.json start_tiny.json start_lodge.json start_school.json start_factory.json start_barca.json start_deco.json start_greek.json start_glas.json start_pomo.json start_shot.json start_prair.json start_kyoto.json start_vien.json start_brown.json start_riad.json start_cargo.json start_tudor.json start_treeh.json start_seven.json start_castle.json start_paris.json start_lhouse.json start_havel.json start_himal.json start_colon.json start_cape.json start_onda.json start_recre.json start_libr.json start_svalb.json start_torf.json start_dacha.json start_pent.json start_penta.json start_pentb.json start_pentc.json start_pentd.json start_cotta.json start_mill.json start_octa.json start_sheph.json start_cabo.json start_afram.json start_sanfr.json start_earth.json start_dome.json start_dutch.json start_cresc.json start_chato.json start_bavar.json start_bohem.json start_calco.json start_neco.json start_farmh.json start_neocl.json start_venez.json start_montr.json start_wald.json start_club.json start_sailb.json start_jer.json start_grdn.json start_prk.json start_splt.json start_van.json start_camper.json start_tent.json start_yach.json start_hbot.json start_bunkr.json start_sovi.json start_mobil.json start_eigh.json start_bauh.json start_swah.json start_palaf.json start_finca.json start_spanish.json start_chalet.json yards.json raise.json stories.json LICENSES.txt h_town.bin town.js townmap.js h_beach.bin h_vic.bin h_craft.bin h_villa.bin h_ranch.bin h_tiny.bin h_lodge.bin h_school.bin h_factory.bin h_barca.bin h_deco.bin h_greek.bin h_glas.bin h_pomo.bin h_shot.bin h_prair.bin h_kyoto.bin h_vien.bin h_brown.bin h_riad.bin h_cargo.bin h_tudor.bin h_treeh.bin h_seven.bin h_castle.bin h_paris.bin h_lhouse.bin h_havel.bin h_himal.bin h_colon.bin h_cape.bin h_onda.bin h_recre.bin h_libr.bin h_svalb.bin h_torf.bin h_dacha.bin h_pent.bin h_penta.bin h_pentb.bin h_pentc.bin h_pentd.bin h_cotta.bin h_mill.bin h_octa.bin h_sheph.bin h_cabo.bin h_afram.bin h_sanfr.bin h_earth.bin h_dome.bin h_dutch.bin h_cresc.bin h_chato.bin h_bavar.bin h_bohem.bin h_calco.bin h_neco.bin h_farmh.bin h_neocl.bin h_venez.bin h_montr.bin h_wald.bin h_club.bin h_sailb.bin h_jer.bin h_grdn.bin h_prk.bin h_splt.bin h_van.bin h_camper.bin h_tent.bin h_yach.bin h_hbot.bin h_bunkr.bin h_sovi.bin h_mobil.bin h_eigh.bin h_bauh.bin h_swah.bin h_palaf.bin h_finca.bin h_spanish.bin h_chalet.bin $P; do
  n=${f#start_}; n=${n#h_}; n=${n%.*}   # a house goes out only once the page lists it
  case $n in craft|villa) grep -q "$n:{n:" site/index.html || continue;; esac; cp site/$f $R/room/; done
for f in $(python3 packs.py); do cp site/$f $R/room/; done; (cd $R/room; for f in h_street.bin h_bay_a.bin h_bay_b.bin h_tail.bin; do rm -f -- $f; done)   # every house on every kind of lot, near and far
[ ! -d site/hd ] || cp -r site/hd $R/room/
cp -r site/mats site/fin site/fonts site/shop site/tut site/peek $R/room/; mkdir -p $R/room/items $R/room/thumbs
python3 - "$R" <<'PY'
import json,shutil,sys,os,filecmp
ids={e['id'] for e in json.load(open('site/catalog.json'))}
for d in('items','thumbs'):
    for f in os.listdir('site/'+d):
        stem,x=os.path.splitext(f);t=f'{sys.argv[1]}/room/{d}/{f}'   # leftovers of pieces no longer in the menu stay behind
        if x!='.bin' and (stem in ids or (d=='items' and x=='.jpg')) and not(os.path.exists(t) and filecmp.cmp('site/'+d+'/'+f,t,False)):shutil.copy2('site/'+d+'/'+f,t)
# what the game no longer uses goes away; the last two builds stay a while for pages already open
keep=ids|{f[:-4] for f in os.listdir('site/items') if f.endswith('.jpg')}
for d in('items','thumbs'):
    for f in os.listdir(f'{sys.argv[1]}/room/{d}'):
        if os.path.splitext(f)[0] not in keep:os.remove(f'{sys.argv[1]}/room/{d}/{f}');print('gone',d,f)
for f in os.listdir(f'{sys.argv[1]}/room/mats'):
    if not os.path.exists('site/mats/'+f):os.remove(f'{sys.argv[1]}/room/mats/'+f);print('gone mats',f)
PY
python3 pack.py $R/room
cd $R/room; for f in $(ls -t game-*.pck | grep -v "^$P\$" | tail -n +3); do rm -- "$f"; echo gone $f; done; rm -f -- h_room.bin room.bin game.pck; cd $A
cp *.py *.sh gutters.json house.js play.js tests2.js phone.js phone2.js zoom.js serve.js thumbs.js tour.js reach.js wx.js thwalk.js lots.js priv.js own.js opent.js ab.js apple.js slimhouse.mjs views.json storeshots.js nav.js filt.js menus.js tutshots.js tuttest.js peek.js peektest.js strt.js porch.js people.js eye.js yd.js lt.js lamps.js hd.js desk.js ease.js fast.js rooms.js nbr2.js gar.js gar.sh sea.js all.js all2.js icon.js cred.js plantt.js players.sh lost.js perf.js prof.js sd.js look.js lotpick.js rugtint.js shopflow.js show.js shopshot.js pair.py slim.mjs slimhouse.mjs $R/source/room/ ; mkdir -p $R/source/room/tools; cp tools/pk.c $R/source/room/tools/; rm -f $R/source/room/edit?.py $R/source/room/e?.py $R/source/room/e1h.py $R/source/room/e1?.py
mkdir -p $R/source/room/godot $R/source/room/web $R/source/room/trialsrc; cp trialsrc/* $R/source/room/trialsrc/; cp godot/*.gd godot/*.gdshader godot/*.gdshaderinc godot/project.godot godot/*.tscn godot/*.cfg $R/source/room/godot/ 2>/dev/null || true; cp -r web/* $R/source/room/web/
echo $P
for f in $(grep -oE '(src|href)="[a-z0-9_./-]+\.(js|html|txt|css)' site/index.html | sed 's/.*="//' | sort -u); do test -f $R/room/$f || { echo "MISSING $f"; exit 1; }; done
