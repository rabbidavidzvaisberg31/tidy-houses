#!/bin/bash
# runs the given tests three at a time: suite.sh [play tests] -- [house tests]
cd "$(dirname "$0")"; S=/tmp/claude-0/s/865137171667/scratchpad; m=play
for t in "$@"; do [ $t = -- ] && { m=house; continue; }; echo $m $t; done | xargs -P3 -L1 bash -c 'timeout 280 node $0.js $1 > '$S'/x_$0_$1.txt 2>&1 || echo "FAIL exit $?" >> '$S'/x_$0_$1.txt'
echo finished > $S/suite.done
