#!/bin/bash
# shots.sh <app> <out folder>: opens each house on a simulated iPhone and iPad and takes a picture
A=$1; O=$2; ID=com.tidyhouses.app; bad=0
pick(){ xcrun simctl list devices available | grep -E "$1" | tail -1 | grep -oE '[0-9A-F-]{36}'; }
one(){ D=$(pick "$2"); [ -z "$D" ] && { echo "no $2" >> $O/log.txt; return 1; }
  xcrun simctl boot $D; xcrun simctl bootstatus $D -b > /dev/null; xcrun simctl install $D "$A" || return 1
  for h in beach vic craft villa street; do
    q="?house=$h";
    xcrun simctl terminate $D $ID 2>/dev/null; xcrun simctl launch --stderr=$O/$1_$h.err $D $ID -quiet -open "$q" > /dev/null
    for i in $(seq 1 60); do grep -q READY $O/$1_$h.err 2>/dev/null && break; sleep 2; done
    sleep 6; xcrun simctl io $D screenshot --type=jpeg $O/$1_$h.jpg 2>/dev/null
    if grep -q READY $O/$1_$h.err; then echo "ok   $1 $h $(grep -o 'READY.*' $O/$1_$h.err | head -1)" >> $O/log.txt; else echo "FAIL $1 $h" >> $O/log.txt; touch $O/failed; fi
    grep "house:\|gamecenter" $O/$1_$h.err | grep -v READY | sort -u | head -8 | cut -c1-260 >> $O/log.txt
  done; }
one iphone 'iPhone [0-9]+ Pro \(' & one ipad 'iPad (Pro|Air) 1[13]' & wait
rm -f $O/*.err; cat $O/log.txt; [ ! -f $O/failed ]
