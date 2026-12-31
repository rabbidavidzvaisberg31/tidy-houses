"""Parked cars stand on their floor: carport slabs and driveway ramps lift them, a ramp also tilts them.
run(hd) works on a lot's header (used by street.py); python3 setcar.py h... does it to lots that are already baked."""
import math,sys,glob,json,zlib,struct
LEN=dict(car_sedan=4.77,car_suv=4.72,car_pickup=5.77,car_minivan=5.12,car_hatch=4.07,car_classic=5.18,car_micro=2.97,car_esedan=4.87,car_wagon=4.97,car_woody=5.23,car_offroad=4.5,trk_oldpick=5.08)
def run(hd):
    ch=[]
    for p in hd.get('park') or []:
        if p[0] not in LEN or not -.2<p[1][1]<1:continue
        X,_,Z=p[1];a=p[2];r=LEN[p[0]]*.29;hs=[]
        for s in(-1,1):   # rear wheels, front wheels
            x=X+s*r*math.sin(a);z=Z+s*r*math.cos(a);h=0.
            for f in hd.get('floor',[]):
                u,v=x-f[0],z-f[1];c,q=math.cos(f[2]),math.sin(f[2]);i,k=u*c-v*q,u*q+v*c
                if f[3]<=i<=f[4] and f[5]<=k<=f[6]:
                    y=f[7]+(f[8]-f[7])*(k-f[5])/max(1e-6,f[6]-f[5])
                    if y<1:h=max(h,y)
            hs.append(h)
        if max(hs)<.1:continue
        n=[p[0],[X,round(sum(hs)/2+.01,3),Z],a,p[3]]
        t=round(math.atan2(hs[0]-hs[1],2*r),4)
        if abs(t)>.005:n.append(t)
        if n!=p:ch.append((p[0],p[1][1],n[1][1],t));p[:]=n
    return ch
if __name__=='__main__':
    for h in sys.argv[1:]:
        for f in sorted(glob.glob(f'site/h_lot_{h}_[LR]*.bin')):
            d=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',d[:4])[0];hd=json.loads(d[4:4+n]);c=run(hd)
            if c:j=json.dumps(hd,separators=(',',':')).encode();j+=b' '*(-len(j)%4);open(f,'wb').write(zlib.compress(struct.pack('<I',len(j))+j+d[4+n:],9))
            print(f[11:-4],c)
