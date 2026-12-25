#!/bin/bash
# ./snap.sh <sheet name> <columns> house "spots" [house "spots" ...]: pictures of the street on one sheet (PORT, SIZE="w h", LOOK)
cd "$(dirname "$0")"; S=/tmp/claude-0/s/865137171667/scratchpad; N=$1; C=$2; shift 2; L=(); k=0
while [ $# -gt 0 ]; do node eye.js http://localhost:${PORT:-8124}/ $N$k- "$(python3 spots.py $1 "$2")" ${SIZE:-620 430} "$LOOK" & c=$(echo "$2" | tr -cd ';' | wc -c); for i in $(seq 0 $c); do L+=($S/eye_$N$k-$i.png); done; k=$((k+1)); shift 2; done; wait
python3 - $S/$N.png $C "${L[@]}" <<'P'
import sys;from PIL import Image
o,c,*l=sys.argv[1:];c=int(c);I=[Image.open(f).convert('RGB') for f in l];w,h=I[0].size;s=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for i,m in enumerate(I):s.paste(m,(i%c*w,i//c*h))
s.save(o)
P
