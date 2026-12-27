"""Has every outside flight of steps with a rise over half a metre something to hold on both sides?"""
import re,sys,importlib,numpy as np
from stairrail import scene
s=open('street_lot.py').read()
for h in sys.argv[1:]:
    i=re.search(r'\n +%s=dict\('%h,s)
    if not i:print(h,'on the main street');continue
    t=s[i.start():];st=eval(t[t.index('step=')+5:t.index(']',t.index('step='))+1]);sc=scene(h)
    for x0,x1,z0,z1,ya,yb in st:
        if abs(ya-yb)<.5:continue
        ax='x' if False else None;c=[(x0+x1)/2,(z0+z1)/2];r=[]
        # the way the steps run: look for which axis the height changes along
        f=lambda p:sc.run(np.array([[p[0],max(ya,yb)+1.2,p[1]]],'f4'),np.array([[0,-1,0]],'f4'),query='DISTANCE')[0]
        dz=abs(f((c[0],z0+.1))-f((c[0],z1-.1)));dx=abs(f((x0+.1,c[1]))-f((x1-.1,c[1])));al=dz>=dx
        for sg in(-1,1):
            ok=[]
            for u in np.linspace(.2,.8,7):
                p=[c[0],z0+(z1-z0)*u] if al else [x0+(x1-x0)*u,c[1]];y=max(ya,yb)+1.2-f(p);w=((x1-x0) if al else (z1-z0))/2
                O=np.array([[p[0]+(0 if al else e),y+a,p[1]+(e if al else 0)] for a in np.linspace(.55,1.15,31) for e in(-.05,0,.05)],'f4');D=np.tile(np.array([sg,0,0] if al else [0,0,sg],'f4'),(len(O),1));ok.append((sc.run(O,D,query='DISTANCE')<w+.4).any())
            r.append(f'{sum(ok)}/7')
        print(h,(x0,x1,z0,z1),f'{ya}..{yb}','along','z' if al else 'x','rails -/+',*r)
