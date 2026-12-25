#!/bin/bash
# ./chk.sh [houses]: same-plane faces in each house
cd "$(dirname "$0")"; S=/tmp/claude-0/s/865137171667/scratchpad
for h in ${@:-beach vic craft villa}; do (python3 house.py $h --geo 2>&1 | tail -3; python3 check.py $S/geo_$h.pkl) > $S/chk_$h.txt 2>&1 & done; wait
for h in ${@:-beach vic craft villa}; do head -${N:-9} $S/chk_$h.txt | cut -c1-150; tail -1 $S/chk_$h.txt; done
