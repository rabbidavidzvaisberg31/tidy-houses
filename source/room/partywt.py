"""Floor map only: walls shared with the neighbor are drawn at a believable thickness in houses that were baked with the old .20: python3 partywt.py h1 h2 ..."""
import sys,json,struct,zlib,os,thick
for h in sys.argv[1:]:
    if h not in thick.PARTY or h not in thick.T:continue
    f=f'site/{h}.bin';raw=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',raw[:4])[0];d=json.loads(raw[4:4+n]);c=0;v=round(min(.32,.7*thick.T[h]),2)
    for r in d['rooms']:
        if 'wt' in r:
            for w in(1,3):
                if abs(r['wt'][w]-.2)<.001 and v>.2:r['wt'][w]=v;c+=1
    if c:
        b=json.dumps(d,separators=(',',':'));b+=' '*(-len(b.encode())%4);b=b.encode();open(f+'.t','wb').write(zlib.compress(struct.pack('<I',len(b))+b+raw[4+n:],9));os.replace(f+'.t',f)
    print(h,c,v)
