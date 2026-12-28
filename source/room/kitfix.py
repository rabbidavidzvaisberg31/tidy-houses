"""Kitchens: a hood or flue over every stove that runs up to the ceiling, stoves away from windows, wall cabinets high enough. Run once on the start files."""
from fixlib import *
import sys,re
def K(h,rm='kitchen'):f=Fix(h);f.k=f.rid(rm);return f
def over(f,u,i,y=None,t=None,wl=None,up=0):   # a hood over the stove u
    r=f.row(u);e=C[i];wl=wl if wl is not None else {0:0,1:1,2:2,3:3}[round((r[4]%(2*math.pi))/(math.pi/2))%4];at=r[3][0] if wl%2==0 else r[3][2]
    top=C[r[1]]['s'][1];b=max(1.55,top+.30);return f.onwall(i,f.k,wl,at,y or round(b+e['s'][1]/2+up,3),t)
def hood(h,u,i,**k):
    def g():f=K(h,k.pop('rm','kitchen'));f.group();over(f,u,i,**k);raise_(f);f.save()
    JOB[h]=g
def raise_(f,lo=1.42):   # wall cabinets of the kitchens with less than this under them go up, and all that is in them
    for r in list(f.L):
        e=C.get(r[1])
        if not e or e['k']!='w' or e['s'][2]<.2 or e['s'][0]<.3 or e['s'][1]<.35:continue
        q=[q for q in f.R if q['out'] in(None,False) and all(q['lo'][a]-.12<=r[3][a]<=q['hi'][a]+.12 for a in(0,1,2)) and (e['id']=='lh_upr' or re.search('kitch|galley|cook',q['id']+q['n'],re.I))]
        if not q or re.search('hood|clock|fan',e['n'],re.I):continue
        q=q[0]
        b=r[3][1]-e['s'][1]/2-q['lo'][1]
        if .9<b<lo-.02:
            y=min(lo,q['hi'][1]-q['lo'][1]-.06-e['s'][1]);f.group();f.mv(r[0],y=q['lo'][1]+y+e['s'][1]/2);print('   ',f.h,e['id'],f'{b:.2f} -> {y:.2f}')
JOB={}
def job(h,rm='kitchen'):
    def d(fn):
        def g():f=K(h,rm);f.group();fn(f);raise_(f);f.save()
        JOB[h]=g;return fn
    return d
@job('vic')
def _(f):
    f.mv(125,x=2.80);f.mv(123,x=3.70);f.mv(124,x=4.60);f.mv(122,x=5.30);f.mv(145,x=1.95,z=-4.5);over(f,122,'hd_can',t='#f3ead2')
hood('craft',51,'hoodk')
@job('villa')
def _(f):f.mv(38,z=-1.81);f.mv(39,z=-2.71);f.mv(40,z=-3.63);over(f,38,'hoodp')
@job('ranch')
def _(f):
    f.mv(45,z=-2.67);f.mv(44,z=-1.92);f.mv(43,z=-1.24);f.wall(58,2,4.75);over(f,43,'hd_can',t=f.row(43)[2])
@job('school')
def _(f):
    f.mv(27,x=-1.85,z=-3.0,yaw=-90);f.mv(28,z=-4.06);f.mv(29,z=-3.46);f.add('sc_bas',-6.19,0,-2.86,90,f.row(29)[2]);f.mv(30,z=-2.31);over(f,27,'khood')
@job('deco')
def _(f):f.mv(87,x=-2.366);f.mv(88,x=-4.5) if 0 else f.wall(88,3,-.35,1.95);over(f,84,'hd_str')
JOB['greek']=lambda:None
@job('pomo')
def _(f):f.mv(54,y=2.04)
@job('shot')
def _(f):f.rm(59);over(f,79,'hd_can',t='#f3ead2')
hood('prair',88,'hoodk')
@job('vien')
def _(f):pass
@job('cargo')
def _(f):f.mv(32,y=2.07)
@job('treeh')
def _(f):f.mv(31,z=2.24);f.mv(32,z=1.66);f.wall(30,2,2.02);over(f,31,'hd_vis')
@job('castle')
def _(f):pass
@job('paris')
def _(f):f.wall(145,1,-1.15)
@job('hbot','galley')
def _(f):pass
@job('camper','living')
def _(f):pass
@job('chalet')
def _(f):pass
@job('finca')
def _(f):over(f,39,'hoodp')
@job('spanish')
def _(f):
    f.mv(54,x=3.79,z=-4.68,yaw=0);f.mv(52,x=6.53,z=-1.83,yaw=-90);over(f,52,'hoodp')
hood('jer',13,'hoodp');hood('swah',21,'hoodp');hood('bauh',42,'hoodc')
@job('eigh')
def _(f):f.mv(42,y=2.04)
@job('tiny')
def _(f):
    for x in f.riders(21):f.L.remove(x);f.g['r'].append([x[0],x[1],f.old[x[0]][3]])
    f.rm(21);over(f,20,'hd_vis')
@job('grdn')
def _(f):f.mv(25,x=1.2,z=-.56,yaw=0);f.add('kbase2',3.95,0,2.8775,180,f.row(24)[2]);over(f,25,'hd_vis')
@job('yach','galley')
def _(f):f.ceil('hd_cei',f.k,-.85,.02)
def fac():
    f=K('factory','one')
    for u in(34,110):
        f.k=f.room(f.row(u)[3]);f.group();over(f,u,'hoodc')
    f.save()
JOB['factory']=fac
def sovi():
    f=K('sovi')
    for u,rm in((25,'kitchen'),(80,'kitb'),(109,'kitc'),(136,'kitd')):f.k=f.rid(rm);f.group();over(f,u,'hd_vis')
    f.save()
JOB['sovi']=sovi
for h in sys.argv[1:] or JOB:JOB[h]()
