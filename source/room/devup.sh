#!/bin/bash
# puts the working copy together for a look at port 8124
cd "$(dirname "$0")"; D=/home/user/rrdev; cp godot/*.gd godot/*.gdshader $D/godot/; cp web/* $D/web/; cp site/h_street.bin $D/site/; cp site/mats/pic_{leaf,asph,sign}_d.jpg $D/site/mats/; cd $D && ./build.sh | head
