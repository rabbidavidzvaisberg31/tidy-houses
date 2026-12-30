"""crops the museum photographs to the picture itself and writes the item textures"""
import sys; from PIL import Image; import numpy as np
from kit15 import ART
S=sys.argv[1]
CR={'437427':(.035,.03,.02,.035),'435702':(.035,.055,.035,.075),'436840':(.075,.055,.075,.05),'701989':(.09,.035,.06,.05),'437881':(0,0,.03,.03)}
Image.MAX_IMAGE_PIXELS=None
for n,i,(x0,y0,x1,y1) in((1,'437299',(6,108,1016,860)),(2,'437311',(112,6,908,1018))):   # the two scanned frames get their own pictures
    if len(sys.argv)>2 and i not in sys.argv[2:]:continue
    im=Image.open(f'{S}/met/img/{i}.jpg').convert('RGB');w,h=im.size;im=im.crop((int(w*.015),int(h*.015),int(w*.985),int(h*.985))).resize((x1-x0,y1-y0),Image.LANCZOS);t=f'dl/fancy_picture_frame_0{n}/textures/fancy_picture_frame_0{n}_canvas_';c=Image.new('RGB',(1024,1024),(188,)*3);c.paste(im,(x0,y0));c.save(t+'diff_1k.jpg',quality=92);Image.new('RGB',(1024,1024),(128,128,255)).save(t+'nor_gl_1k.jpg');Image.new('RGB',(1024,1024),(150,)*3).save(t+'rough_1k.jpg');print(i,end=' ')
for a in ART:
    if len(sys.argv)>2 and a[1] not in sys.argv[2:]:continue
    i=a[1];im=Image.open(f'{S}/met/img/{i}.jpg').convert('RGB');w,h=im.size;l,t,r,b=CR.get(i,(.012,)*4) if i not in('39799','456949','436532') else ((.0,)*4 if i!='436532' else (.03,.03,.03,.03))
    im=im.crop((int(w*l),int(h*t),int(w*(1-r)),int(h*(1-b))));k=min(1,1024/max(im.size));im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    im.save(f'site/items/art{i}_d.jpg',quality=86,optimize=True);Image.new('RGB',(8,8),(128,128,150)).save(f'site/items/art{i}_n.jpg',quality=90);Image.new('RGB',(8,8),(0,255,0)).save(f'site/items/art{i}_g.jpg',quality=90)
    print(i,im.size,end=' ')
