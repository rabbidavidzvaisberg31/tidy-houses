import sys,time,traceback,numpy as np,kit2
from multiprocessing import Pool
K=[k for k in kit2.KIT2 if k[0][:len(sys.argv[1])]==sys.argv[1]]
def f(i):
    try:m=K[i][5]();A=np.concatenate([P for l in m.p.values() for P,*_ in l]);return K[i][0],len(A),sum(len(F) for l in m.p.values() for _,F,*_ in l),(A.max(0)-A.min(0)).round(3).tolist(),(K[i][0] in kit2.KM50 and kit2.KM50[K[i][0]] not in m.p)
    except Exception as e:return K[i][0],traceback.format_exc().strip().split('\n')[-3:]
if __name__=='__main__':
    for r in Pool(3).imap_unordered(f,range(len(K))):print(*r)
