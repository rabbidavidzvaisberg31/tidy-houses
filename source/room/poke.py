"""Does any of the outside dress come through into a room? python3 poke.py <house…>   (after house.py <house> --geo)"""
import sys,pickle,importlib,numpy as np,collections
S='/tmp/claude-0/s/865137171667/scratchpad/'
for h in sys.argv[1:]:
    M=importlib.import_module(h);P=M.PLAN;E=P.get('EXT') or M.EXT;it=pickle.load(open(S+f'geo_{h}.pkl','rb'))['items'];C=collections.Counter();ex={}
    R=P['rooms'];rd=P.get('round',{});ou=P.get('out',{})
    for n,q,p,F in it:
        r=None
        if not (str(n).startswith(('ext','trim:porch','porch')) or f"{R[E][0]}" in str(n) or f'{E}' in str(n)):continue
        p=np.asarray(p);c=p[F].mean(1);a=np.linalg.norm(np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]),axis=1)/2
        for i,t in enumerate(R):
            if i in ou or i in rd:continue
            y=t[8] if len(t)>8 else 0;hh=t[9] if len(t)>9 else P.get('H',2.6);m=(c[:,0]>t[2]+.03)&(c[:,0]<t[3]-.03)&(c[:,2]>t[4]+.03)&(c[:,2]<t[5]-.03)&(c[:,1]>y+.03)&(c[:,1]<y+hh-.05)
            if m.any():C[t[0]]+=a[m].sum();ex.setdefault(t[0],(str(n)[:40],c[m][0].round(2)))
    print(h,{k:round(float(v),2) for k,v in C.items() if v>.02},{k:v for k,v in ex.items() if C[k]>.02})
