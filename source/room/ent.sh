#!/bin/bash
# ./ent.sh <url>: in and out of every house, and paint seen from the street
S=/tmp/claude-0/s/865137171667/scratchpad/w; printf '%s\n' "enter 390 760 beach" "enter 390 760 vic" "enter 390 760 craft" "enter 390 760 villa" | xargs -P3 -I{} sh -c 'timeout 200 node strt.js '$1' {} 2>&1 | cut -c1-250 | grep "^ok\|FAIL\|Error" | sed "s/^/{}: /"'
