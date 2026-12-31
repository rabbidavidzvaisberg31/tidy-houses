"""Leaner pictures for the site: python3 matslim.py. Grain pictures (mats/*_n.jpg) that are the same for several materials are kept once (the page's NA says whose to take), and heavy ones are packed tighter."""
import glob,hashlib,io,json,os,re
from PIL import Image
R='/home/user/realroom/';W=R+'web/index.html';s=open(W).read();m=re.search(r'const NA=(\{.*?\})',s);NA=json.loads(m[1]) if m else {}
d={}
for f in sorted(glob.glob(R+'site/mats/*_n.jpg')):d.setdefault(hashlib.md5(open(f,'rb').read()).hexdigest(),[]).append(os.path.basename(f)[:-6])
a=0
for v in d.values():
    for x in v[1:]:NA[x]=v[0];f=f'{R}site/mats/{x}_n.jpg';a+=os.path.getsize(f);os.remove(f)
b=0
for f in glob.glob(R+'site/mats/*_n.jpg'):
    n=os.path.getsize(f)
    if n>150000:
        im=Image.open(f);o=io.BytesIO();im.save(o,'JPEG',quality=80,optimize=True,progressive=False,subsampling=2)
        if len(o.getvalue())<n*.85:open(f,'wb').write(o.getvalue());b+=n-len(o.getvalue())
while any(v in NA for v in NA.values()):NA={k:NA.get(v,v) for k,v in NA.items()}
j='const NA='+json.dumps(NA,separators=(',',':'),sort_keys=True)
s=s.replace(m[0],j) if m else s;open(W,'w').write(s);print(len(NA),'shared; saved KB',a//1024,b//1024)
