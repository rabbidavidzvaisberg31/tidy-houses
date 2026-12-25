#!/bin/bash
# everything, in the background: the suite, then the visitors
cd "$(dirname "$0")"; S=/tmp/claude-0/s/865137171667/scratchpad; U=http://localhost:8123/
./suite.sh a b c color d eat lit lit2 lock music pal peg rot rug sort tie tv1 tv2 tv3 heap -- bound brush door empty full:vic grow hang keep levels nav open out paint rooms stairs thru:vic vfull walk
mkdir -p $S/w3; printf '%s\n' "porch.js $U craft" "porch.js $U vic" "strt.js $U flow" "nbr2.js $U craft" "reach.js craft" "reach.js vic" "reach.js villa" "reach.js beach" "gar.js $U in" "gar.js $U street" "gar.js $U old" "gar.js $U lamp" "gar.js $U open"| xargs -P2 -I{} bash -c 'n=$(echo "{}" | tr -c "a-z0-9\n" _); timeout 300 node {} > '$S'/w3/$n.log 2>&1; echo "exit $?" >> '$S'/w3/$n.log'
echo finished > $S/reg.done
