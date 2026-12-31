# where the water of a fountain goes: a round brass grating in a floor, a slotted overflow under a rim
import numpy as np
def grate(t,B,x,y,z,r=.10,mt='brass'):
    t.lathe([(r*.80,.002),(r,.002),(r,.007),(r*.80,.007)],(x,y,z),20,mt);t.lathe([(r*.82,.0025),(0,.0025)],(x,y,z),20,'black')
    for i in range(-3,4):
        u=i*r*.23;l=2*np.sqrt(max(0,(r*.82)**2-u*u));B(l,.004,r*.10,(x,y+.005,z+u),mt)
def slot(B,x,y,z,ry=0.,w=.20,mt='brass'):   # the overflow: a little brass plate with three slots, facing along +z before it is turned
    c,s=np.cos(ry),np.sin(ry);B(w,.050,.008,(x,y,z),mt,ry=ry)
    for i in(-1,1):B(w*.82,.009,.004,(x+s*.005,y+i*.012,z+c*.005),'black',ry=ry)
