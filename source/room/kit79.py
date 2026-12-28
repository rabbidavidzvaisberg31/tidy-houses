# ---------- drawers and cupboards made to fit under a flight of steps: each fills its own box and opens
K79=len(KIT12);OK9=['#ffffff','#f3efe6','#9db0a4','#6f93a5','#c9775a','#d8b45f','#5c6b62','#3d4a55','#2f2f31']
from kit import plate as _pl9,bar as _br9,carc as _ca9
HZ9=(.164,.600,1.036,1.472,1.908);WD9,DP9,FR9=.450,.632,.020   # heights of the five boxes; width and depth inside, thickness of a front
def _front9(m,y0,y1,z,x=0.,pull='h',hinge=0,op=False):   # a framed front with a black bar
    h=y1-y0;w=.468;o=M();f=.050 if h>.24 else .0
    if f:
        for s in(-1,1):B(o,'oak',f,h,FR9,(s*(w-f)/2,0,0),r=.002,seg=.2)
        for s in(-1,1):B(o,'oak',w-2*f,f,FR9,(0,s*(h-f)/2,0),r=.002,seg=.2,uvrot=True)
        B(o,'oak',w-2*f-.0006,h-2*f-.0006,FR9*.5,(0,0,-FR9*.18),r=.001,seg=.06,uvrot=h<.5)
    else:B(o,'oak',w,h,FR9,(0,0,0),r=.002,seg=.2,uvrot=True)
    if pull=='h':_br9(o,0,h/2-.05 if h>.24 else 0,FR9/2,.16,mat='black',o=.026,r=.0055)
    else:_br9(o,-hinge*(w/2-.026),0,FR9/2,.17,True,mat='black',o=.026,r=.0055)
    if hinge:
        a=M();a.merge(o,(-hinge*w/2,0,FR9/2));m.merge(a,(hinge*w/2,(y0+y1)/2,z),ry=hinge*1.75 if op else 0)
    else:m.merge(o,(x,(y0+y1)/2,z+FR9/2))
def _tray9(m,y0,y1,dz):   # a drawer's box, pulled out by dz
    w=WD9-.030;h=(y1-y0)*.72;d=DP9-.05;z=DP9/2-d/2+dz
    for s in(-1,1):B(m,'pine',.012,h,d,(s*(w/2-.006),y0+h/2,z),r=.001,seg=.2)
    for q in(-1,1):B(m,'pine',w-.024,h,.012,(0,y0+h/2,z+q*(d/2-.006)),r=.001,seg=.2)
    B(m,'pine',w-.024,.009,d-.024,(0,y0+.010,z),r=.001,seg=.2)
def drw9(k,ys,out,o=False):   # drawers one above the other
    m=M();H=HZ9[k];_ca9(m,WD9,H-.004,DP9,.001,t=.012,mat='white')
    for (a,b),q in zip(ys,out):dz=q if o else 0;_front9(m,a+.002,b-.002,DP9/2+dz);_tray9(m,a+.020,b,dz)
    return m
def cup9(k,sh,rod=0,o=False):   # a cupboard: shelves, or a rail for coats with a shelf over it
    m=M();H=HZ9[k];_ca9(m,WD9,H-.004,DP9,.001,t=.012,mat='white')
    for y in sh:B(m,'white',WD9-.024,.016,DP9-.040,(0,y,-.012),r=.0015,seg=.2)
    if rod:bar7(m,'black',(-WD9/2+.012,rod,0),(WD9/2-.012,rod,0),.010)
    _front9(m,.010,H+.006,DP9/2,pull='v',hinge=-1,op=o);return m
_w9='under stairs stair loft storage cabinet built in tiny house cottage hidden '
for i_,n_,w_,f_ in(('ts_dr1','Under-stair drawer, low','shoes flat '+_w9,lambda o:drw9(0,[(.010,.170)],[.40],o)),('ts_dr2','Two under-stair drawers','deep pots linens '+_w9,lambda o:drw9(1,[(.010,.330),(.330,.606)],[.44,.28],o)),('ts_cu1','Under-stair cupboard, waist high','door shelf '+_w9,lambda o:cup9(2,(.50,),o=o)),('ts_cu2','Under-stair pantry cupboard','door shelves food jars '+_w9,lambda o:cup9(3,(.36,.72,1.08),o=o)),('ts_cu3','Under-stair coat cupboard','door rail hang broom closet '+_w9,lambda o:cup9(4,(1.62,),1.52,o=o))):
    for o_ in(0,1):KIT2.append((i_+('_o' if o_ else ''),'' if o_ else n_,'' if o_ else w_,'f','Storage',(lambda f_=f_,o_=o_:f_(bool(o_))),OK9))
for x_ in('','_o'):RODS['ts_cu3'+x_]=[(-.20,1.52,0),(-.10,1.52,0),(0,1.52,0),(.10,1.52,0),(.20,1.52,0)]
KM79={i+o:'oak' for i in('ts_dr1','ts_dr2','ts_cu1','ts_cu2','ts_cu3') for o in('','_o')};KIT2+=KIT12[K79:]
