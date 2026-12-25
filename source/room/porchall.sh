#!/bin/bash
# ./porchall.sh <url>: the slow street walks, two at a time
U=$1;O=/tmp/claude-0/s/865137171667/scratchpad/w;mkdir -p $O;rm -f $O/*.log
printf '%s\n' "porch.js $U beach" "porch.js $U vic" "porch.js $U craft" "porch.js $U villa" "strt.js $U flow" "strt.js $U enter 390 760 beach" "strt.js $U enter 390 760 vic" "strt.js $U enter 390 760 craft" "strt.js $U enter 390 760 villa" "strt.js $U paint" "people.js $U new" "people.js $U deck" "people.js $U back" "people.js $U pad" | xargs -P 3 -I{} sh -c 'n=$(echo "{}"|sed "s#http[^ ]* ##;s# #-#g");timeout 200 node {} >'$O'/$n.log 2>&1; echo "$n exit $?"'
grep -h "^FAIL" $O/*.log | cut -c1-300; echo "passed $(cat $O/*.log | grep -c "^ok")"
