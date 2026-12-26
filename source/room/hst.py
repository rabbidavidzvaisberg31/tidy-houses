import zlib,struct,json,sys,collections
def L(f):
    d=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',d[:4])[0];j=json.loads(d[4:4+n]);c=collections.Counter()
    for g in j['groups']:c[g['h'],g['m'] or g['k']]+=g['i']//3
    return c
a,b=L(sys.argv[1]),L(sys.argv[2]);print(sum(a.values()),sum(b.values()));print(sorted([(b[k]-a[k],k) for k in set(a)|set(b) if a[k]!=b[k]])[-14:])
