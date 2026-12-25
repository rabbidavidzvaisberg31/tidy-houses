# pictures no bigger than they can be seen: rawtex/{items,mats} (made once, the originals) -> site/{items,mats}
import json,os,shutil,glob
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
for d in('items','mats'):
    os.makedirs('rawtex/'+d,exist_ok=True)
    for f in glob.glob(f'site/{d}/*.jpg'):
        t=f'rawtex/{d}/'+os.path.basename(f)
        if not os.path.exists(t):shutil.copy2(f,t)
import zlib,struct
size={}
for f in glob.glob('site/items/*.bin'):
    b=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n])
    for p in h['parts']:
        if p['m'][0]=='@':k=p['m'].strip('@!');size[k]=max(size.get(k,0),max(h['sp']))
def one(f):
    d,n=f.split('/')[1:];k,t=n[:-6],n[-5];im=Image.open(f);w,h=im.size;m=max(w,h);cap=m
    if d=='items' and not k.startswith('art') and m>8:
        s=size.get(k,1);cd=1024 if s>=.75 else 512 if s>=.2 else 256;cap=cd if t=='d' else min(512,cd) if cd<1024 else 512
        if t=='n' and cd==512:cap=384 if s>=.45 else 256
        if t=='g':cap=cd if cd<1024 else 512
    elif d=='mats' and t=='n':cap=512
    o=f'site/{d}/{n}'
    if cap<m:im.convert('RGB').resize((round(w*cap/m),round(h*cap/m)),Image.LANCZOS).save(o,quality=88,optimize=True)
    elif os.path.getsize(o)!=os.path.getsize(f):shutil.copy2(f,o)
    return os.path.getsize(f),os.path.getsize(o)
if __name__=='__main__':
    L=[f for f in glob.glob('rawtex/*/*.jpg') if f[-6:] in('_d.jpg','_n.jpg','_g.jpg')]
    with ProcessPoolExecutor(4) as p:R=list(p.map(one,L,chunksize=8))
    print(len(L),'pictures',round(sum(r[0] for r in R)/1e6,1),'->',round(sum(r[1] for r in R)/1e6,1),'MB')
