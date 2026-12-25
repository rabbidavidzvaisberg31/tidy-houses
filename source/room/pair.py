import sys
from PIL import Image
S='/tmp/claude-0/s/865137171667/scratchpad/';h=sys.argv[1];R=sys.argv[2].split(',');A=[[Image.open(S+f'{d}/rm_{h}_{r}.png').convert('RGB') for d in('old','new')] for r in R];w,hh=A[0][0].size;o=Image.new('RGB',(w*2,hh*len(R)))
for j,r in enumerate(A):
    for i,x in enumerate(r):o.paste(x,(i*w,j*hh))
o.save(S+f'pair_{h}.png')
