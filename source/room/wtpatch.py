"""Writes the wall thickness for the floor map into baked houses whose walls stay as they are (thick.py MAPONLY and light houses): python3 wtpatch.py h1 h2 ..."""
import sys,json,struct,zlib,os
L=[a for a in sys.argv[1:]];src=open('house.py').read().split('\n')[:18];sys.argv=['house.py']
exec('\n'.join(src));import thick
for h in L:
    TK=thick.Thick(h,HOUSES[h])
    if TK.on:print(h,'has thick walls: bake it');continue
    f=f'site/{h}.bin';raw=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',raw[:4])[0];d=json.loads(raw[4:4+n]);c=0
    for i,r in enumerate(d['rooms']):
        r.pop('wt',None)
        if r.get('out') is not None:continue
        w=[round(float(v),3) for v in TK.sides(i)]
        if max(w)>.141:r['wt']=w;c+=1
    b=json.dumps(d,separators=(',',':'));b+=' '*(-len(b.encode())%4);b=b.encode();open(f+'.t','wb').write(zlib.compress(struct.pack('<I',len(b))+b+raw[4+n:],9));os.replace(f+'.t',f);print(h,c,'rooms',max(max(r.get('wt',[0])) for r in d['rooms']))
