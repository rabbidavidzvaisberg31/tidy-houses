#!/bin/bash
# a second copy of the game that times its own work each picture (port 8125): ./profbuild.sh; node prof.js http://localhost:8125/ vic
D=/home/user/profd; mkdir -p $D/site; cp -r godot web build.sh slimhouse.mjs $D/; cp -ru site/. $D/site/
cd $D && python3 -W ignore - <<'P'
import re
s=open('godot/main.gd').read()
s=s.replace("func _process(dt):\n","var PT = {}\nfunc _pt(k, t0): PT[k] = PT.get(k, 0) + Time.get_ticks_usec() - t0\nfunc _process(dt):\n	var tq = Time.get_ticks_usec(); _process2(dt); _pt('total', tq); PT.n = PT.get('n', 0) + 1\nfunc _process2(dt):\n",1)
s=s.replace("	_rolls(dt)\n","	var t1 = Time.get_ticks_usec(); _rolls(dt); _pt('rolls', t1)\n",1)
s=s.replace("var mc = _mirrors()","var t2 = Time.get_ticks_usec(); var mc = _mirrors(); _pt('mirrors', t2)")
s=s.replace("_lamps(true); _blobs()","var t6 = Time.get_ticks_usec(); _lamps(true); _blobs(); _pt('shadow', t6)")
s=re.sub(r"tgt = tgt.lerp\(gt, k\); _cam\(\)\n","tgt = tgt.lerp(gt, k); var t4 = Time.get_ticks_usec(); _cam(); _pt('cam', t4)\n",s,count=1)
s=s.replace("func _see():\n","func _see():\n	var t5 = Time.get_ticks_usec(); _see2(); _pt('see', t5)\nfunc _see2():\n",1)
s=s.replace('"frames": Engine.get_process_frames()})','"frames": Engine.get_process_frames(), "PT": PT}); PT = {}')
open('godot/main.gd','w').write(s)
P
./build.sh
