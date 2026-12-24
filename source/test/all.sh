#!/bin/bash
# all.sh [size]  runs all 12 versions, 4 at a time
cd "$(dirname "$0")/.."; G=${GODOT:-godot}
for g in beach pent tree castle; do for r in relaxed free puzzle; do echo game=$g rule=$r size=${1:-1180x820}; done; done | xargs -P4 -L1 timeout 85 $G --headless --path godot -s ../test/auto.gd -- 2>&1 | grep -E '^\{|SCRIPT ERROR|res://|Parse' | sort | uniq -c
