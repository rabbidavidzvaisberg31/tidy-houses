"""The fire door of an apartment building's stair: sheet metal over the leaf, a small pane of glass with wire in it, a brass kick plate and an arm at the top that shuts it."""
from math import pi
K110=len(KIT12)
def fidoor(n=0,op=False):
    ST=(.62,.64,.66);DK=(.30,.31,.33);BR=(.72,.52,.24)
    def lf(o,s,g,c,H):
        g0,g1,y0,y1=-.11,.11,1.34,1.80;W=g-.004   # the pane: 22 x 46 cm
        for x0,x1,a,b in((-W/2,W/2,.004,y0),(-W/2,W/2,y1,H-.004),(-W/2,g0-.05,y0,y1),(g0-.05,g0,y0,y1),(g1,g1+.05,y0,y1),(g1+.05,W/2,y0,y1)):pbx(o,'gloss',x1-x0,b-a,.044,(c+(x0+x1)/2,(a+b)/2,0),(1,1,1))
        pbx(o,'clear',g1-g0,y1-y0,.006,(c,(y0+y1)/2,0),(1,1,1))
        for i in range(1,9):pbx(o,'steel',.0016,y1-y0,.0016,(c+g0+(g1-g0)*i/9,(y0+y1)/2,0),ST)
        for i in range(1,18):pbx(o,'steel',g1-g0,.0016,.0016,(c,y0+(y1-y0)*i/18,0),ST)
        for z in(-1,1):
            f=z*.0235
            for x in(g0-.012,g1+.012):BW(o,'gloss',.026,y1-y0+.05,.010,(c+x,(y0+y1)/2,f),(.86,.86,.86),r=.002)
            for y in(y0-.012,y1+.012):BW(o,'gloss',g1-g0+.05,.026,.010,(c,y,f),(.86,.86,.86),r=.002)
            for x in(-W/2+.012,W/2-.012):pbx(o,'gloss',.020,H-.012,.003,(c+x,H/2,z*.0232),(.82,.82,.82))   # the folded seams of the sheet metal
            for y in(.70,H-.014):pbx(o,'gloss',W-.05,.012,.003,(c,y,z*.0232),(.82,.82,.82))
            pbx(o,'brass',W-.07,.24,.003,(c,.145,z*.0235),BR)
            X_=c+s*(W/2-.062);BW(o,'brass',.050,.20,.008,(X_,1.02,z*.026),BR,r=.003);T(o,'brass',[(X_,1.05,z*.030),(X_,1.05,z*.066),(X_-s*.055,1.05,z*.070),(X_-s*.115,1.05,z*.068)],.0095,8,BR);cy(o,'brass',.011,.010,(X_,.97,z*.034),(.45,.33,.16),n=10,rx=pi/2)
        x=c-s*(W/2-.17);BW(o,'steel',.24,.062,.050,(x,H-.085,.049),DK,r=.010);T(o,'steel',[(x,H-.040,.049),(x+s*.09,H-.036,.085),(x+s*.20,H-.034,.060)],.008,7,ST);T(o,'steel',[(x+s*.20,H-.034,.060),(x+s*.10,H-.030,.036),(x+s*.01,H-.028,.026)],.007,7,ST);cy(o,'steel',.013,.012,(x,H-.052,.049),ST,n=12)
        for y in(.22,1.05,H-.24):cy(o,'steel',.009,.10,(c-s*(g/2-.001),y,.024),DK,n=8)
    return lvdoor(n,op,lf)
for _n,_x in((0,''),(1,'w')):
    for _o in(0,1):KIT2.append(('drfir'+_x+('_o' if _o else ''),'Steel fire door with wired glass' if not(_n or _o) else '','self closing metal apartment building stairs staircase safety hotel doorway door' if not(_n or _o) else '','d','Doors',OO(fidoor,_n,bool(_o)),['#5d6b63','#7f8a86','#8a5a4a','#b9b2a4','#3f5c73','#e6e2d6','#4a4c4f','#7a2f28']))
KIT2+=KIT12[K110:]
