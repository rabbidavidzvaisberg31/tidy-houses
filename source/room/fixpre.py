"""Each house in web/index.html lists the materials its woodwork and outside trim need before it opens: make that list from the baked house"""
import json,zlib,struct,re,glob,os,sys
K=json.load(open('site/mats.json'));s=open('web/index.html').read();bad=0
for f in sorted(glob.glob('site/h_*.bin')):
    h=os.path.basename(f)[2:-4];b=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',b[:4])[0];R=json.loads(b[4:4+n])
    if 'parts' not in R:continue
    need={}
    for m in sorted({{'brickt':'brick','turf':'mgrass'}.get(p['mat'].split('#')[0],p['mat'].split('#')[0]) for p in R['parts'] if p.get('m')=='trim' and 'mat' in p}):
        if K.get(m,{}).get('t'):need.setdefault(K[m]['t'],m)
    m=re.search(r"[{,]"+h+r":\{n:'[^}]*?\}",s)
    if not m:print(h,'no entry');continue
    e=m.group(0);q=re.search(r"pre:\[(.*?)\]",e);old=re.findall(r"'(\w+)'",q.group(1)) if q else [];have={K[x]['t'] for x in old if x in K and K[x].get('t')}
    miss=[v for t,v in need.items() if t not in have and t not in('wall','darkpl')]
    if miss:
        bad+=1;print(h,'missing',miss);new=old+miss;t="pre:["+','.join("'%s'"%x for x in new)+"]"
        e2=e.replace(q.group(0),t) if q else e.replace("start:","%s,start:"%t,1);s=s.replace(e,e2)
i=s.index('ENT={');E=set(re.findall(r'(\w+):\[',s[i:s.index('}',i)]))   # every house must say where its visitors stand when they come in
j=s.index('const HS={');L=[h for h in re.findall(r"[{,](\w+):\{n:'",s[j:s.index('\n',j)]) if h not in E and h not in('room','test','sea')]
if L:bad+=1;print('no way in (ENT):',L)
if '--write' in sys.argv:open('web/index.html','w').write(s)
import os   # every house has its About page and its picture in the showroom
HJ=json.load(open('site/houses.json')) if os.path.exists('site/houses.json') else {}
for h in re.findall(r"(\w+):\{n:'[^']*',key:'house",s):
    if h=='room':continue
    if h not in HJ:bad+=1;print(h,'has no About page')
    if h not in('beach','vic','craft','villa') and not os.path.exists(f'site/shop/{h}.jpg'):bad+=1;print(h,'has no picture in the showroom list')
import glob   # and nothing may be made of a material the game does not know: it would come out black
for f in sorted(glob.glob('site/h_*.bin')):
    b=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',b[:4])[0];x={p['mat'].split('#')[0] for p in json.loads(b[4:4+n]).get('parts',[]) if 'mat' in p}-set(K)-{'ext','brickt','skin','trenc','stain'} if '_lot_' not in f and 'bay' not in f else set()
    if x:bad+=1;print(f,'unknown materials',x)
L=open('street_lot.py').read();GR=set(re.findall(r'"(\w+)": \[',open('godot/street.gd').read()))
for h,g in re.findall(r"(?m)^ (\w+)=dict\(n=.*?ground='(\w+)'",L):   # a lawn of an unknown kind would come out white
    if g not in GR|{'desert','meadow','mountain','alpine','sand'}:bad+=1;print(h,'no such ground',g)
sys.exit(1 if bad and '--write' not in sys.argv else 0)
