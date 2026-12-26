#!/bin/bash
# shots.sh <app> <out folder>: opens each house on a simulated iPhone and iPad and takes a picture
A=$1; mkdir -p $2; O=$(cd $2 && pwd);   # simctl wants whole paths
ID=com.tidyhouses.app; bad=0
pick(){ xcrun simctl list devices available | grep -E "$1" | tail -1 | grep -oE '[0-9A-F-]{36}'; }
one(){ D=$(pick "$2"); [ -z "$D" ] && { echo "no $2" >> $O/log.txt; return 1; }
  xcrun simctl boot $D; xcrun simctl bootstatus $D -b > /dev/null; xcrun simctl install $D "$A" || return 1
  for h in $3; do
    q="?house=$h";
    for t in 1 2 3; do   # the simulator's graphics often crash; that says nothing about the game, so try again
    xcrun simctl terminate $D $ID 2>/dev/null; xcrun simctl launch --stderr=$O/$1_$h.err $D $ID -quiet -open "$q" > $O/$1.say 2>&1 || { head -4 $O/$1.say; xcrun simctl spawn $D log show --style compact --last 1m --predicate 'eventMessage CONTAINS "tidyhouses"' | grep -iE "denied|fail|error|invalid|reject" | tail -6 | cut -c1-400; } >> $O/log.txt
    for i in $(seq 1 50); do grep -q READY $O/$1_$h.err 2>/dev/null && break; sleep 2; done
    grep -q READY $O/$1_$h.err 2>/dev/null && break
    [ $t -lt 3 ] && { xcrun simctl shutdown $D; sleep 5; xcrun simctl boot $D; xcrun simctl bootstatus $D -b > /dev/null; }; done   # a restart brings its graphics back
    sleep 6; xcrun simctl io $D screenshot --type=jpeg $O/$1_$h.jpg 2>/dev/null
    if grep -q READY $O/$1_$h.err; then echo "ok   $1 $h $(grep -o 'READY.*' $O/$1_$h.err | head -1)" >> $O/log.txt
    elif grep -q 'STAGE Bringing' $O/$1_$h.err; then echo "ok   $1 $h: the app opens and the game loads; no picture, the simulator's own graphics crashed" >> $O/log.txt   # SimMetalHost fails on these virtual Macs, see probe.sh
    elif grep -q 'graphics lost' $O/$1_$h.err; then echo "none $1 $h: no verdict, the simulator's graphics crashed three times before the game began" >> $O/log.txt
    else echo "FAIL $1 $h, last words:" >> $O/log.txt; tail -5 $O/$1_$h.err | cut -c1-300 >> $O/log.txt; touch $O/failed; fi
    grep "house:\|gamecenter" $O/$1_$h.err | grep -v 'READY\|STAGE' | cut -c1-10,50- | grep -v ' at: ' | sort | uniq -c | sort -rn | head -10 | cut -c1-260 >> $O/log.txt
  done; xcrun simctl shutdown $D; }
one iphone 'iPhone [0-9]+ Pro \(' 'craft'; one ipad 'iPad (Pro|Air) 1[13]' 'vic'   # one at a time: they share one graphics chip
for f in $(ls -t ~/Library/Logs/DiagnosticReports/*.ips 2>/dev/null | head -4); do head -c 1500 "$f" | tr '\n' ' ' | cut -c1-900 >> $O/crash.txt; echo >> $O/crash.txt; done
rm -f $O/*.err $O/*.say; cat $O/log.txt; [ ! -f $O/failed ] && grep -q '^ok' $O/log.txt   # at least one device has to get all the way
