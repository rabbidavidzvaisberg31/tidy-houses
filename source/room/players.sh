#!/bin/bash
# the visitors' checks, three at a time: ./players.sh "all.js URL phone" ...
cd "$(dirname "$0")"; S=/tmp/claude-0/s/865137171667/scratchpad; mkdir -p $S/w4; rm -f $S/w4/done
printf '%s\n' "$@" | xargs -P3 -I{} bash -c 'n=$(echo "{}" | sed "s#http://localhost:8123/##" | tr -c "a-z0-9\n" _); timeout 200 node {} > '$S'/w4/$n.log 2>&1; c=$?; grep -q "^FAIL\|^ERR\|SCRIPT ERROR" '$S'/w4/$n.log && c=1; echo "exit $c" >> '$S'/w4/$n.log'
echo finished > $S/w4/done
