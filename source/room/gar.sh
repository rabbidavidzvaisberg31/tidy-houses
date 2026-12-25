#!/bin/bash
# the garage tests, two at a time: gar.sh <url> tests...
cd "$(dirname "$0")"; S=/tmp/claude-0/s/865137171667/scratchpad; U=$1; shift
for m in "$@"; do timeout 115 node gar.js $U $m > $S/g_$m.txt 2>&1 & done; wait
for m in "$@"; do head -c 1800 $S/g_$m.txt; done
