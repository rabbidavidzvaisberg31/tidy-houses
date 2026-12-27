import re
def sub(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:70]);s=s.replace(a,b)
    open(f,'w').write(s)
sub('vic.py',[
("def stair(g,q,ya,yb):","def stair(g,q,ya,yb,room=None):"),
("bx(o,'oak',.05,.95,.05,(x1-.05,ya+(z1-z)/L*(yb-ya)+.42,z),r=.006,seg=.5)\n","""bx(o,'oak',.05,.95,.05,(x1-.05,ya+(z1-z)/L*(yb-ya)+.42,z),r=.006,seg=.5)
        if q.get('rail'):   # square posts and slats round the opening above, on the sides that are not walls
            b=g(q['b'],'oak');wx0,wx1,wz0,wz1=q['well'];e=.045
            run=[(wx0-e,wz0,wx0-e,wz1+e)]+([(wx1+e,wz0,wx1+e,wz1+e)] if room[3]-wx1>.3 else [])+[(wx0-e,wz1+e,min(wx1+e,room[3]-.03),wz1+e)]
            for ax_,az,bx_,bz in run:
                d=np.array([bx_-ax_,bz-az]);l_=np.hypot(*d);al=abs(d[0])>abs(d[1]);S=lambda w,h,t,u,y:bx(b,'oak',*((w,h,t) if al else (t,h,w)),(ax_+d[0]*u,yb+y,az+d[1]*u))
                S(l_,.045,.075,.5,.93);S(l_,.03,.05,.5,.84);S(l_,.035,.05,.5,.09);n_=max(2,int(l_/.115))
                for i in range(1,n_):S(.022,.72,.022,i/n_,.465)
                for u in(0,1):S(.095,1.03,.095,u,.515);S(.125,.03,.125,u,1.045)
"""),
("m=g(q['a'],'white');h=y1-y0;","m=g(q['a'],'white');y1-=.006;y0+=.006;h=y1-y0;"),
# the terrace stands on brick, and its steps are solid
("    for i in range(3):B(1.9,.05,.34,(0,-.1875*(i+1),-10.62-.15-.3*i))\n","""    for i in range(3):y=-.1875*(i+1);bx(m2:=g(8,'brickt'),'brickt',1.86,.75+y-.02,.31,(0,(y-.75-.02)/2,-10.60-.15-.3*i));B(1.96,.05,.35,(0,y,-10.62-.15-.3*i))
    for x in(-1.09,1.09):bx(g(8,'brickt'),'brickt',.22,.62,1.02,(x,-.44,-11.07));B(.28,.05,1.08,(x,-.11,-11.07))
    T=.03;bx(g(8,'brickt'),'brickt',13.20,.76,.24,(0,-.38-T,-10.48));[bx(g(8,'brickt'),'brickt',.24,.76,5.34,(x,-.38-T,-7.81)) for x in(-6.48,6.48)];B(13.26,.05,.30,(0,-.055,-10.48));[B(.30,.05,5.34,(x,-.055,-7.81)) for x in(-6.48,6.48)]
"""),
("    for i in range(3):B(st[1]-st[0]+.1,.05,.34,((st[0]+st[1])/2,-.1875*(i+1),7.42+.15+.3*i));B(st[1]-st[0]+.06,.17,.03,((st[0]+st[1])/2,-.1875*(i+1)+.10,7.43+.3*i))\n",
 "    for i in range(3):y=-.1875*(i+1);B(st[1]-st[0]+.1,.05,.34,((st[0]+st[1])/2,y,7.42+.15+.3*i));B(st[1]-st[0]+.06,.75+y,.31,((st[0]+st[1])/2,(y-.75)/2-.01,7.42+.155+.3*i))\n    B(st[1]-st[0]+.06,.2,.05,((st[0]+st[1])/2,-.10,7.40))\n"),
("            if not st[0]","            if not st[0]") if 0 else ("    for x in np.arange(X0+.05,X1,.13):   # lattice under the porch\n        if not st[0]-.1<x<st[1]+.1:B(.03,.60,.02,(x,-.46,7.36))\n",
 """    for a,b in((X0-.05,st[0]-.02),(st[1]+.02,X1+.14)):t_lat(B,lambda u,y,o:(u,y,7.34+o),a,b,0);bx(g(7,'black'),'black',b-a,.62,.02,((a+b)/2,-.46,7.30))
    t_lat(B,lambda u,y,o:(X1+.12+o,y,u),5.16,7.36,pi/2);bx(g(7,'black'),'black',.02,.62,2.2,(X1+.08,-.46,6.26))
"""),
("    for a,b in((X0,st[0]-.1),(st[1]+.1,X1)):B(b-a,.06,.05,((a+b)/2,-.72,7.36))\n    for z in np.arange(5.3,7.3,.13):B(.02,.60,.03,(X1+.14,-.46,z))\n    B(.05,.06,2.2,(X1+.14,-.72,6.3))\n",""),
("def outside(g,wins,doors,glass):\n","""def t_lat(B,p,a,b,ry):   # a lattice panel under a porch, framed, from a to b
    for y in(-.20,-.71):B(b-a,.07,.04,p((a+b)/2,y,.012),ry=ry)
    for u in np.linspace(a+.03,b-.03,max(2,round((b-a)/1.2)+1)):B(.07,.58,.045,p(u,-.455,.012),ry=ry)
    for y in np.arange(-.64,-.24,.085):B(b-a,.022,.014,p((a+b)/2,y,-.004),ry=ry)
    for u in np.arange(a+.08,b-.04,.085):B(.022,.48,.014,p(u,-.455,.008),ry=ry)
def outside(g,wins,doors,glass):
"""),
])
sub('ext.py',[
("""        for i in range(n):s.B(x1-x0,.05,.34,(c,-ri*(i+1),z+q*(.17+.30*i)),mat);s.B(x1-x0-.04,ri,.03,(c,-ri*(i+1)+ri/2,z+q*(.02+.30*i)),mat)
""","""        for i in range(n):y=-ri*(i+1);s.B(x1-x0,.05,.34,(c,y,z+q*(.17+.30*i)),mat);s.B(x1-x0-.04,y-s.gy,.305,(c,(y+s.gy)/2-.012,z+q*(.167+.30*i)),mat)   # solid down to the ground
        s.B(x1-x0-.04,ri,.03,(c,-ri/2-.012,z+q*.005),mat)
"""),
("    def lathe(s,P,at","""    def skirt(s,a,b,al,at,out,mat='ext',lat=True):   # boards and lattice from a deck's edge down to the ground
        ry=0 if al else pi/2;p=(lambda u,y,o:(u,y,at+out*o)) if al else (lambda u,y,o:(at+out*o,y,u));c=(a+b)/2;L=b-a;g0=s.gy;h=-g0-.20
        s.B(L,h,.02,p(c,g0+h/2,-.05),'black',ry=ry);s.B(L,.07,.04,p(c,g0+.035,0),mat,ry=ry)
        for u in np.linspace(a+.04,b-.04,max(2,round(L/1.3)+1)):s.B(.08,h,.045,p(u,g0+h/2,0),mat,ry=ry)
        for y in np.arange(g0+.11,-.22,.085):s.B(L,.024,.014,p(c,y,-.012),mat,ry=ry)
        for u in np.arange(a+.12,b-.06,.085):s.B(.024,h-.02,.014,p(u,g0+h/2,.0),mat,ry=ry)
    def lathe(s,P,at"""),
])
s=open('craft.py').read()
for a,b in [
(";B(7.54,.03,2.46,(-2.87,2.615,6.37))",";B(7.80,.34,.10,(-2.87,2.775,7.57));[B(.10,.34,2.42,(x,2.775,6.37)) for x in(-6.61,.87)]"),
("""    for x in np.arange(-3.3,3.7,.14):
        if not -.8<x<1.0:B(.03,.55,.02,(x,-.46,-8.46))
""","""    for a_,b_ in((-3.42,-.80),(1.0,3.76)):t.skirt(a_,b_,True,-8.50,-1)
    t.skirt(-8.5,-5.16,False,-3.42,-1);t.skirt(-8.5,-5.16,False,3.76,1)
"""),
]:
    assert s.count(a)==1,a[:50];s=s.replace(a,b)
open('craft.py','w').write(s)
s=open('villa.py').read()
for a,b in [
("B(X1-X0+.1,.32,.05,(0,-.17,-8.72));[B(.05,.32,3.6,(x,-.17,-6.95)) for x in(X0-.02,X1+.02)]","B(X1-X0+.1,.50,.05,(0,-.255,-8.72));[B(.05,.50,3.6,(x,-.255,-6.92)) for x in(X0-.02,X1+.02)]"),
]:
    assert s.count(a)==1,a[:50];s=s.replace(a,b)
open('villa.py','w').write(s)
s=open('house.py').read()
for a,b in [
("vic.stair(g_,q,Y0[q['a']],Y0[q['b']])","vic.stair(g_,q,Y0[q['a']],Y0[q['b']],RMS[q['b']][1:6])"),
# roofs get a thickness: an underside and edges
("        ST.outside(lambda r,mt:g_((r,27 if r==EXT else 5),mt),XW,XD,GLASS);","        ST.outside(lambda r,mt:g_((r,27 if r==EXT else 5),mt),XW,XD,GLASS);[slab(g_((EXT,27),'ext'),p) for p in PL if p[1]==22 and p[5]>.05];"),
("GLASS=[]\n","""GLASS=[]
def slab(m,p,t=.05):   # the underside and the edges of a roof face
    o,u,v,n=(np.array(p[i],float) for i in(2,3,4,7));uv=p[10] if len(p)>10 else [(0,0),(p[5],0),(p[5],p[6]),(0,p[6])];C=np.array([o+u*a+v*b for a,b in uv]);D=C-n*t;k=len(C)
    F=np.array([[0,i,i+1] for i in range(1,k-1)]);f=lambda P,F,nn:m.add('ext',P,F if np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]])@nn>0 else F[:,::-1],np.zeros((len(P),2)),N=np.tile(nn,(len(P),1)));f(D,F,-n);c=C.mean(0)
    for i in range(k):
        a,b=C[i],C[(i+1)%k];e=np.cross(b-a,n);l=np.linalg.norm(e)
        if l<1e-6:continue
        e/=l;e=e if e@(a-c)>0 else -e;f(np.array([a,b,b-n*t,a-n*t]),np.array([[0,1,2],[0,2,3]]),e)
""")]:
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
s=s.replace("xd=XD if VIC else [],","xd=XD if VIC else [],xw=XW if VIC else [],",1)
# a dump for the checker
s=s.replace("if '--ext' in sys.argv:","""if '--geo' in sys.argv:
    import pickle
    def nm_(p):return f'ext.{p[1]-20}' if p[1]>=20 else f'{RMS[p[0]][0]}.{p[1]}'
    it=[(nm_(p),nm_(p),*quads(p)) for p in PL]+[(f"{'outside' if w==27 else RMS[r][0]}:{w}:{mt}",mt,t['P'],t['F']) for (r,w,mt),t in T.items()]
    pickle.dump(dict(items=it),open(f'/tmp/claude-0/s/865137171667/scratchpad/geo_{nm}.pkl','wb'));sys.exit()
if '--ext' in sys.argv:""",1)
open('house.py','w').write(s)
