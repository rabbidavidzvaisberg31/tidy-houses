#!/bin/bash
# copies the finished page and its sources into the repository
set -e; A=/home/user/realroom; R=/home/user/tidy-houses; cd $A; python3 stamp.py
P=$(grep -o 'game-[0-9a-f]*\.pck' site/index.html | head -1)
for f in index.html cab.js plan.js build.js PRIVACY.txt privacy.html support.html made.js tutor.js peek.js sound.js weather.js sw.js sums.txt towns.txt zones.txt catalog.json mats.json finishes.json houses.json start.json start_beach.json start_vic.json start_craft.json start_villa.json start_ranch.json start_tiny.json start_church.json start_lodge.json start_school.json start_factory.json start_barca.json start_deco.json start_greek.json start_glas.json start_pomo.json start_shot.json start_prair.json start_kyoto.json start_vien.json start_brown.json start_riad.json start_cargo.json start_tudor.json start_treeh.json start_seven.json start_castle.json start_paris.json start_lhouse.json start_grdn.json start_prk.json start_splt.json start_van.json start_camper.json start_tent.json start_yach.json start_hbot.json start_bunkr.json start_sovi.json start_longh.json start_mobil.json start_eigh.json start_bauh.json start_swah.json start_palaf.json start_finca.json start_spanish.json start_chalet.json yards.json stories.json LICENSES.txt h_street.bin h_bay_a.bin h_bay_b.bin h_tail.bin h_beach.bin h_vic.bin h_craft.bin h_villa.bin h_ranch.bin h_tiny.bin h_church.bin h_lodge.bin h_school.bin h_factory.bin h_barca.bin h_deco.bin h_greek.bin h_glas.bin h_pomo.bin h_shot.bin h_prair.bin h_kyoto.bin h_vien.bin h_brown.bin h_riad.bin h_cargo.bin h_tudor.bin h_treeh.bin h_seven.bin h_castle.bin h_paris.bin h_lhouse.bin h_grdn.bin h_prk.bin h_splt.bin h_van.bin h_camper.bin h_tent.bin h_yach.bin h_hbot.bin h_bunkr.bin h_sovi.bin h_longh.bin h_mobil.bin h_eigh.bin h_bauh.bin h_swah.bin h_palaf.bin h_finca.bin h_spanish.bin h_chalet.bin h_lot_ranch_L.bin h_lot_ranch_R.bin h_lot_tiny_L.bin h_lot_tiny_R.bin h_lot_church_L.bin h_lot_lodge_L.bin h_lot_church_R.bin h_lot_lodge_R.bin h_lot_school_L.bin h_lot_school_R.bin h_lot_factory_L.bin h_lot_factory_R.bin h_lot_barca_L.bin h_lot_barca_R.bin h_lot_deco_L.bin h_lot_greek_L.bin h_lot_glas_L.bin h_lot_pomo_L.bin h_lot_shot_L.bin h_lot_prair_L.bin h_lot_kyoto_L.bin h_lot_vien_L.bin h_lot_brown_L.bin h_lot_riad_L.bin h_lot_cargo_L.bin h_lot_tudor_L.bin h_lot_treeh_L.bin h_lot_seven_L.bin h_lot_castle_L.bin h_lot_paris_L.bin h_lot_lhouse_L.bin h_lot_grdn_L.bin h_lot_grdn_R.bin h_lot_prk_L.bin h_lot_prk_R.bin h_lot_splt_L.bin h_lot_splt_R.bin h_lot_van_L.bin h_lot_van_R.bin h_lot_camper_L.bin h_lot_camper_R.bin h_lot_tent_L.bin h_lot_tent_R.bin h_lot_yach_D.bin h_lot_hbot_D.bin h_lot_bunkr_L.bin h_lot_bunkr_R.bin h_lot_sovi_L.bin h_lot_sovi_R.bin h_lot_longh_L.bin h_lot_longh_R.bin h_lot_mobil_L.bin h_lot_mobil_R.bin h_lot_eigh_L.bin h_lot_eigh_R.bin h_lot_bauh_L.bin h_lot_bauh_R.bin h_lot_swah_L.bin h_lot_swah_R.bin h_lot_palaf_L.bin h_lot_palaf_R.bin h_lot_finca_L.bin h_lot_finca_R.bin h_lot_spanish_L.bin h_lot_spanish_R.bin h_lot_chalet_L.bin h_lot_chalet_R.bin h_lot_greek_R.bin h_lot_glas_R.bin h_lot_pomo_R.bin h_lot_shot_R.bin h_lot_prair_R.bin h_lot_kyoto_R.bin h_lot_vien_R.bin h_lot_brown_R.bin h_lot_riad_R.bin h_lot_cargo_R.bin h_lot_tudor_R.bin h_lot_treeh_R.bin h_lot_seven_R.bin h_lot_castle_R.bin h_lot_paris_R.bin h_lot_lhouse_R.bin h_lot_deco_R.bin $P; do
  n=${f#start_}; n=${n#h_}; n=${n%.*}   # a house goes out only once the page lists it
  case $n in craft|villa) grep -q "$n:{n:" site/index.html || continue;; esac; cp site/$f $R/room/; done
cp site/h_far_*.bin $R/room/   # the light versions of far houses
[ ! -d site/hd ] || cp -r site/hd $R/room/
cp -r site/mats site/fin site/fonts site/shop site/tut site/peek $R/room/; mkdir -p $R/room/items $R/room/thumbs
python3 - "$R" <<'PY'
import json,shutil,sys,os,filecmp
ids={e['id'] for e in json.load(open('site/catalog.json'))}
for d in('items','thumbs'):
    for f in os.listdir('site/'+d):
        stem,x=os.path.splitext(f);t=f'{sys.argv[1]}/room/{d}/{f}'   # leftovers of pieces no longer in the menu stay behind
        if (stem in ids or (d=='items' and x=='.jpg')) and not(os.path.exists(t) and filecmp.cmp('site/'+d+'/'+f,t,False)):shutil.copy2('site/'+d+'/'+f,t)
# what the game no longer uses goes away; the last two builds stay a while for pages already open
keep=ids|{f[:-4] for f in os.listdir('site/items') if f.endswith('.jpg')}
for d in('items','thumbs'):
    for f in os.listdir(f'{sys.argv[1]}/room/{d}'):
        if os.path.splitext(f)[0] not in keep:os.remove(f'{sys.argv[1]}/room/{d}/{f}');print('gone',d,f)
for f in os.listdir(f'{sys.argv[1]}/room/mats'):
    if not os.path.exists('site/mats/'+f):os.remove(f'{sys.argv[1]}/room/mats/'+f);print('gone mats',f)
PY
cd $R/room; for f in $(ls -t game-*.pck | grep -v "^$P\$" | tail -n +3); do rm -- "$f"; echo gone $f; done; rm -f -- h_room.bin room.bin game.pck; cd $A
cp *.py *.sh house.js play.js tests2.js phone.js phone2.js zoom.js serve.js thumbs.js tour.js reach.js wx.js thwalk.js lots.js priv.js own.js opent.js ab.js slimhouse.mjs views.json storeshots.js nav.js filt.js menus.js tutshots.js tuttest.js peek.js peektest.js strt.js porch.js people.js eye.js yd.js lt.js lamps.js hd.js desk.js ease.js fast.js rooms.js nbr2.js gar.js gar.sh sea.js all.js all2.js icon.js cred.js plantt.js players.sh lost.js perf.js prof.js sd.js look.js lotpick.js rugtint.js shopflow.js show.js shopshot.js pair.py slim.mjs slimhouse.mjs $R/source/room/ ; rm -f $R/source/room/edit?.py $R/source/room/e?.py $R/source/room/e1h.py $R/source/room/e1?.py
mkdir -p $R/source/room/godot $R/source/room/web; cp godot/*.gd godot/*.gdshader godot/*.gdshaderinc godot/project.godot godot/*.tscn godot/*.cfg $R/source/room/godot/ 2>/dev/null || true; cp -r web/* $R/source/room/web/
echo $P
for f in $(grep -oE '(src|href)="[a-z0-9_./-]+\.(js|html|txt|css)' site/index.html | sed 's/.*="//' | sort -u); do test -f $R/room/$f || { echo "MISSING $f"; exit 1; }; done
