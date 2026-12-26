#!/bin/bash
# the checks that touch doors, walls, stairs, the street and the showroom; in the background, ends with quick.done
cd "$(dirname "$0")"; S=/tmp/claude-0/s/865137171667/scratchpad; U=http://localhost:8123/; mkdir -p $S/q; rm -f $S/q/* $S/quick.done
printf '%s\n' "reach.js craft" "reach.js vic" "reach.js villa" "reach.js beach" "reach.js ranch" "reach.js tiny" "reach.js church" "reach.js lodge" "reach.js school" "reach.js factory" "reach.js barca" "reach.js deco" "reach.js greek" "reach.js glas" "reach.js pomo" "reach.js shot" "house.js walk" "house.js stairs" "house.js thru:vic" "house.js door" "house.js hang" "house.js paint" "house.js keep" "house.js out" "house.js levels" "house.js grow" "strt.js $U flow" "gar.js $U open" "porch.js $U vic" "nbr2.js $U craft" "shopflow.js 8123" "wx.js 8123" | S=$S xargs -P3 -I{} bash -c 'n=$(echo "{}" | tr -c "a-z0-9\n" _); timeout 300 node {} > '$S'/q/$n.log 2>&1; echo "exit $?" >> '$S'/q/$n.log'
echo finished > $S/quick.done
