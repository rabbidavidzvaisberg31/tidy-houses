"""Lists the size and weight of kit pieces: python3 kitsize.py <kit list> [ids]"""
import sys,time,numpy as np,kit2
for k in getattr(kit2,sys.argv[1]):
    if len(sys.argv)>2 and k[0] not in sys.argv[2:]:continue
    s=time.time();m=k[5]();p=[q for v in m.p.values() for q in v];P=np.concatenate([q[0] for q in p]);print(k[0],sum(len(q[1]) for q in p),np.round(P.min(0),2),np.round(P.max(0),2),round(time.time()-s,1))
