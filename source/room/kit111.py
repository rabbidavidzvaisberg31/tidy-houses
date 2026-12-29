"""A boxed-in shaft: where a chute or a bundle of pipes goes through a room on its way up."""
from math import pi
K111=len(KIT12);_n='Modern';_h='boiler room basement cellar mechanical plant '
def shaft():
    m=M();w=.62;d=.56;H=2.30;W1=(.95,.94,.91);X(m,'matte',w,H,d,(0,H/2,0),W1,r=.004);X(m,'gloss',w+.024,.14,d+.024,(0,.07,0),(.90,.89,.86),r=.006);f=d/2
    X(m,'steel',.36,.46,.010,(0,1.30,f+.004),(.70,.71,.72),r=.004);X(m,'gloss',.31,.41,.012,(0,1.30,f+.009),(.93,.92,.89),r=.004)
    for y in(1.17,1.43):X(m,'steel',.014,.060,.014,(-.160,y,f+.014),(.60,.61,.62),r=.003)
    cy(m,'brass',.016,.012,(.115,1.295,f+.020),(.72,.52,.24),n=14,rx=pi/2);X(m,'steel',.004,.016,.004,(.115,1.300,f+.033),(.30,.31,.33),r=.0005);return m
add12(_n,'Heating and cooling',[('ap_shf','Boxed-in shaft with a hatch','chute pipes riser column plaster box ceiling apartment building '+_h,shaft,['#ffffff','#f1ece0','#d9dfd2','#cfd8dc','#b9b2a4'])],'f')
KIT2+=KIT12[K111:]
