"""Changes to the furnishing of a house that also reach homes furnished earlier.
A start file keeps them in 'fx': a list of rounds, each a list of groups {m:[[uid,id,old place,new row]], r:[[uid,id,old place]], a:[new rows]}.
The page plays each round once per saved home, a group only if the player left all of its pieces where they were (see fixup in index.html)."""
import json,math,zlib
C={e['id']:e for e in json.load(open('site/catalog.json'))}
YAW=(0,90,180,-90)
def house(h):b=zlib.decompress(open(f'site/{h}.bin','rb').read());n=int.from_bytes(b[:4],'little');return json.loads(b[4:4+n])
class Fix:
    def __init__(s,h,geo=None):
        s.h=h;s.J=json.load(open(f'site/start_{h}.json'));s.L=s.J['i'];s.G=geo or house(h);s.R=s.G['rooms'];s.old={r[0]:json.loads(json.dumps(r)) for r in s.L};s.gr=[];s.g=None;s.n=max(s.old)
    def group(s):s.g=dict(m={},r=[],a=[]);s.gr.append(s.g);return s
    def row(s,u):return next(r for r in s.L if r[0]==u)
    def rid(s,i):return [k for k,q in enumerate(s.R) if q['id']==i][0]
    def riders(s,u,box=True):   # what stands on it, hangs from it or lies in it
        r=s.row(u);e=C[r[1]];o=[];c,q=math.cos(r[4]),math.sin(r[4]);w,h,d=e['s'];ph={u}
        lo,hi=(r[3][1]-h/2,r[3][1]+h/2) if e['k']=='w' else (r[3][1],r[3][1]+h)
        zc=d/2 if e['k']=='w' else 0
        for x in s.L:
            if x[0]==u:continue
            y=x[0];p=x;k=0
            while p[6] and k<9:
                if p[6]==u:o.append(x);break
                p=next((t for t in s.L if t[0]==p[6]),[0]*7);k+=1
            else:
                if box and not x[6] and x[1] in C and C[x[1]]['k'] not in'wcd':
                    dx,dz=x[3][0]-r[3][0],x[3][2]-r[3][2];lx,lz=dx*c-dz*q,dx*q+dz*c
                    if abs(lx)<w/2 and abs(lz-zc)<d/2 and lo+.02<x[3][1]<hi+(.03 if e['k']!='w' else .05):o.append(x)
        return o
    def _m(s,r):s.g['m'][r[0]]=r
    def mv(s,u,x=None,y=None,z=None,yaw=None,ride=True):   # to a new place, with all that is on it
        r=s.row(u);rs=s.riders(u) if ride else [];p=list(r[3]);a0=r[4];n=[p[0] if x is None else x,p[1] if y is None else y,p[2] if z is None else z];a1=a0 if yaw is None else math.radians(yaw);t=a1-a0;c,q=math.cos(t),math.sin(t)
        for k in rs:
            dx,dz=k[3][0]-p[0],k[3][2]-p[2];k[3]=[n[0]+dx*c+dz*q,k[3][1]+n[1]-p[1],n[2]-dx*q+dz*c]
            if abs(t)>1e-6:k[4]=k[4]+t;A,B=k[5],[0,math.sin(t/2),0,math.cos(t/2)];k[5]=[B[3]*A[0]+B[1]*A[2],B[3]*A[1]+B[1]*A[3],B[3]*A[2]-B[1]*A[0],B[3]*A[3]-B[1]*A[1]]
            s._m(k)
        r[3]=n;r[4]=a1;r[5]=[0,math.sin(a1/2),0,math.cos(a1/2)];s._m(r)
        if C[r[1]]['k']=='w' and yaw is not None:r[7]={0:0,90:1,180:2,-90:3,270:3}.get(round(yaw),r[7])
    def wall(s,u,wl,at,y=None):   # a wall piece to another wall of its room; at = along it
        r=s.row(u);q=s.room(r[3]);R=s.R[q];x,z=(at,R['lo' if wl==0 else 'hi'][2]) if wl%2==0 else (R['lo' if wl==1 else 'hi'][0],at);s.mv(u,x,y,z,YAW[wl]);r[7]=wl
    def room(s,p):return next(k for k,q in enumerate(s.R) if all(q['lo'][a]-.12<=p[a]<=q['hi'][a]+.12 for a in(0,1,2)) and q['lo'][1]-.05<=p[1]<=q['hi'][1]+.05)
    def add(s,i,x,y,z,yaw=0,t=None,wl=-1,on=None):
        assert i in C,i;s.n+=1;a=math.radians(yaw);r=[s.n,i,t,[x,y,z],a,[0,math.sin(a/2),0,math.cos(a/2)],0,wl]
        if on is not None:r.append(on)
        s.L.append(r);s.g['a'].append(r);return s.n
    def onwall(s,i,rm,wl,at,y,t=None,on=None):   # y = its middle above the floor
        R=s.R[rm];x,z=(at,R['lo' if wl==0 else 'hi'][2]) if wl%2==0 else (R['lo' if wl==1 else 'hi'][0],at);return s.add(i,x,R['lo'][1]+y,z,YAW[wl],t,wl,on)
    def ceil(s,i,rm,x,z,t=None,yaw=0,on=None):return s.add(i,x,s.R[rm]['hi'][1],z,yaw,t,-1,on)
    def rm(s,u):
        r=s.row(u);assert not s.riders(u,False),('something stands on it',s.h,u);assert not any(str(u) in O for _,O in s.J.get('o',[])),u;s.L.remove(r);s.g['r'].append([u,r[1],s.old[u][3]])
    def save(s):
        R=[]
        for g in s.gr:
            m=[[u,s.old[u][1],s.old[u][3],r] for u,r in g['m'].items() if u in s.old and s.old[u]!=r and r in s.L]
            if m or g['r'] or g['a']:R.append(dict(m=m,r=g['r'],a=[r for r in g['a'] if r in s.L]))
        if R:s.J.setdefault('fx',[]).append(R);json.dump(s.J,open(f'site/start_{s.h}.json','w'))
        print(s.h,'groups',len(R),'moved',sum(len(g['m']) for g in R),'out',sum(len(g['r']) for g in R),'new',sum(len(g['a']) for g in R))
