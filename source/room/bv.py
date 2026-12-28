import json,sys,subprocess,os
from bsmt import head
S=os.environ['S'];import math
for h in sys.argv[1:]:
    P=head(h)['P'];R=P['rooms'];q=[q for q in P['stairs'] if R[q['a']][0]=='base'][0];cx,cz=(q['x0']+q['x1'])/2,(q['z0']+q['z1'])/2;v=[]
    def look(i,p,t,pitch=.12):
        r=R[i];y=(r[8] if len(r)>8 else 0)+1.6;yaw=math.atan2(-(t[0]-p[0]),-(t[1]-p[1]));v.append(f"{i}:{p[0]:.2f},{y:.2f},{p[1]:.2f},{yaw:.3f},{pitch}")
    b=q['a'];r=R[b];C=[(x,z) for x in(r[2]+.45,r[3]-.45) for z in(r[4]+.45,r[5]-.45)];m=((r[2]+r[3])/2,(r[4]+r[5])/2);C.sort(key=lambda c:-math.hypot(c[0]-cx,c[1]-cz))
    look(b,(m[0]*.35+C[0][0]*.65,m[1]*.35+C[0][1]*.65),m if h!='x' else m);look(b,(m[0]*.3+C[3][0]*.7,m[1]*.3+C[3][1]*.7),C[0])
    if b+1<len(R):r=R[b+1];look(b+1,(r[3]-.5,r[5]-.5),(r[2]+.6,r[4]+.6))
    u=q['b'];r=R[u];h2=(q['x1']+1.3,q['z0']-.2) if q.get('ax')!=1 else (cx,q['z0']-.9)
    if q.get('ax')==2:h2=(cx-1.4,cz+1.2)
    p=(min(max(h2[0],r[2]+.25),r[3]-.25),min(max(h2[1],r[4]+.25),r[5]-.25));look(u,p,(cx,cz),.45)
    print(h,v);e=dict(os.environ,PT='8124',WT='1500',HW='900')
    print(subprocess.run(['timeout','100','node',S+'/look3.js',S+'/bv/'+h,h,';'.join(v)],env=e,capture_output=True,text=True).stdout[-300:])
