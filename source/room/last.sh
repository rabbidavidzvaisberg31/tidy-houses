#!/bin/bash
# the last look before publishing: every kind of visitor, two at a time
cd "$(dirname "$0")"; S=/tmp/claude-0/s/865137171667/scratchpad/w3; mkdir -p $S; U=http://localhost:8123/
printf '%s\n' "play.js sort" "play.js a" "porch.js $U beach" "porch.js $U villa" "strt.js $U flow" "people.js $U new" "house.js vfull" "house.js full" "house.js thru" | xargs -P2 -I{} bash -c 'n=$(echo "{}" | tr -c "a-z0-9\n" _); timeout 420 node {} > '$S'/$n.log 2>&1; echo "exit $?" >> '$S'/$n.log'
echo done > $S/done
