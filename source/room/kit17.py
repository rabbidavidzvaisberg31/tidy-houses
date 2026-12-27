"""Sculpture and artifacts: Smithsonian open-access 3D scans (CC0), at real size unless the name says model."""
from math import pi
def seat(lo,hi,col,half=.27,back=None):   # cushion cloth painted onto a scan that has no colours of its own
    import numpy as np
    def f(p):
        a=np.ones((len(p),3));q=(p[:,1]>lo)&(p[:,1]<hi)&(np.abs(p[:,0])<half);a[q]=col;return a
    return f
P=lambda n,**k:lambda:('ph','si_'+n,k)
KIT17=[(i,n,w,k,g,f,None) for i,n,w,k,g,f in(
('s_danc','Dancer with a Scarf','sculpture statue figure porcelain museum real','f','Art',P('danc',base=(222,214,200),rough=.35)),('s_garf','James Garfield','sculpture statue bronze president museum real','f','Art',P('garf')),
('s_mask','Abraham Lincoln life mask','sculpture head plaster president museum real','f','Art',P('mask')),('s_teddy','Theodore Roosevelt relief','sculpture bronze president museum real wall','w','Art',P('tr')),('s_kylx','Greek drinking cup','pottery kylix antique bowl museum real','f','Art',P('kylx')),('s_jug','Commeraw stoneware jug','pottery antique kitchen museum real','f','Art',P('jug',rx=1)),
('s_mamm','Woolly mammoth skeleton model','fossil dinosaur bones office kids museum real small','f','Art',P('mamm',base=(150,112,72),rough=.7,k=.1,ry=-.9,max=24000)),('s_mamb','Woolly mammoth skeleton (full size)','fossil bones museum real huge','f','Art',P('mamm',base=(150,112,72),rough=.7,max=30000)),('s_tric','Triceratops skeleton model','fossil dinosaur bones office kids museum real small','f','Art',P('tric',k=.1,ry=-.9,max=24000)),
('s_mors','Morse telegraph key','history invention office desk museum real','f','Little things',P('morse')),('s_apol','Apollo 11 capsule model','space moon rocket office kids museum real','f','Little things',P('apol',k=.0009)),('s_wrig','Wright Flyer model','airplane history office kids museum real','f','Little things',P('wrig',k=.0006,max=24000,base=(196,176,140),rough=.8)),('s_chr1','Gilded griffin chair','seat dining antique italian painted museum real','f','Seating',P('chr1',cloth=(.404,.50,.24,-.165,'velvet',(.10,.17,.06)))),('s_chr2','Carved English side chair','seat dining antique walnut chippendale museum real','f','Seating',P('chr2',cloth=(.39,.52,.30,-.2,'velvet',(.17,.03,.03)),max=26000,base=(74,32,14),rough=.32)),('s_chr3','John Hewitt armchair','seat dining antique mahogany federal museum real','f','Seating',P('chr3',cloth=(.434,.51,.232,-.2,'velvet',(.03,.06,.14)),max=26000,base=(82,30,14),rough=.28)))]
