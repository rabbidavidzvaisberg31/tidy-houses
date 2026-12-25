#!/bin/bash
# mont.sh <names...>: the last pictures side by side
cd /tmp/claude-0/s/865137171667/scratchpad; python3 -c "
import sys
from PIL import Image
L=[Image.open(f'yd_{k}.png') for k in sys.argv[1:]];w,h=L[0].size;c=2 if w>h else 4;im=Image.new('RGB',(w*c,h*-(-len(L)//c)));[im.paste(x,(i%c*w,i//c*h)) for i,x in enumerate(L)];im.save('m.png')" "$@"
