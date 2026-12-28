"""crops the museum photographs to the picture itself and writes the item textures"""
import sys; from PIL import Image; import numpy as np
from kit15 import ART
S=sys.argv[1]
CR={'435702':(.035,.055,.035,.075),'436840':(.075,.055,.075,.05),'701989':(.09,.035,.06,.05),'437881':(0,0,.03,.03)}
Image.MAX_IMAGE_PIXELS=None
for a in ART:
    if len(sys.argv)>2 and a[1] not in sys.argv[2:]:continue
    i=a[1];im=Image.open(f'{S}/met/img/{i}.jpg').convert('RGB');w,h=im.size;l,t,r,b=CR.get(i,(.012,)*4) if i not in('39799','456949','436532') else ((.0,)*4 if i!='436532' else (.03,.03,.03,.03))
    im=im.crop((int(w*l),int(h*t),int(w*(1-r)),int(h*(1-b))));k=min(1,1024/max(im.size));im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    im.save(f'site/items/art{i}_d.jpg',quality=86,optimize=True);Image.new('RGB',(8,8),(128,128,150)).save(f'site/items/art{i}_n.jpg',quality=90);Image.new('RGB',(8,8),(0,255,0)).save(f'site/items/art{i}_g.jpg',quality=90)
    print(i,im.size,end=' ')
