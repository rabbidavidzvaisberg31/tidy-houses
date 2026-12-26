# what stands in each yard before the player changes anything: python3 yards.py
import json
from math import sin,cos,pi
G=dict(beach=.45,vic=.75,craft=.75,villa=.45,ranch=.30,tiny=.62,church=.75,lodge=4.3);P=pi
Y=dict(
 beach=[('binga',-8.45,-3.9,-P/2),('binre',-8.45,-4.7,-P/2),*[('plght',-5.42+s*1.35,z,0) for z in(10.4,12.2,14.0) for s in(-1,1)],('tblue',11.6,11.5,0),('grasp',10.6,8.0,0),('grasp',12.0,7.0,1),('pswin',10.6,-6.8,-P/2),('kayak',1.6,-13.6,.5),('supbd',-1.4,-13.2,.25),('hammk',-5.6,-12.6,.3),('tiki7',-3.4,-10.9,0),('tiki7',-7.8,-10.9,0),('acout',12.1,3.0,P/2)],
 vic=[('binga',-6.95,-3.4,-P/2),('binre',-6.95,-4.2,-P/2),('hydrb',3.0,8.7,0),('hydrp',4.2,8.7,1),('hydrb',5.4,8.7,2),('roser',7.2,8.2,0),('lantp',-1.6,11.4,0),('lantp',1.8,11.4,0),('gazeb',7.6,-15.4,0),('stepl',4.4,-13.4,1.2),('pondk',-4.6,-15.6,.2),('flbdr',-9.6,-13.6,0),('sundl',.2,-15.4,0),('tmapl',10.4,3.6,0),('gmetr',6.45,-3.0,P/2)],
 craft=[('bhoop',8.75,6.9,-P/2,0),('binga',10.35,3.2,P/2),('binre',10.35,2.4,P/2),('binco',10.35,1.6,P/2),('rosew',-9.0,8.8,0),('grasr',-8.6,6.6,0),('shedb',9.6,-9.4,-.5),('swngs',-7.6,-9.6,.5),('sandb',-9.8,-5.6,0),('firwd',5.0,-2.2,P),('barro',7.6,-6.4,.6),('bikek',2.1,8.6,1.2),('tappl',-10.6,1.6,0),('acout',-7.4,-3.4,-P/2)],
 ranch=[('binga',11.75,-3.4,P/2),('binre',11.75,-2.6,P/2),('gfirb',2.6,-11.4,0),('dlawn',1.1,-11.4,P/2),('dlawn',4.1,-11.4,-P/2),('gscrn',-5.4,-7.4,0),('gdbed',-7.6,-8.6,.4),('lantp',4.6,8.6,0),('acout',-10.6,-2.2,-P/2),('gmetr',7.62,-4.2,P/2) if 0 else ('gbarr',6.2,9.0,0)],
 tiny=[('binco',-2.15,-3.3,-P/2),('beehv',6.0,-9.0,-.6),('hammk',-1.2,-9.6,.35),('flbdl',3.6,-3.4,P/2),('sunfr',4.6,-6.6,P/2),('spole',3.6,2.2,P/2),('bikek',2.25,-1.4,.05),('lantn',2.1,6.3,0)],
 church=[('binga',-4.9,-8.6,-P/2),('binre',-4.9,-7.9,-P/2),('go_ben',-7.2,2.6,P/2),('go_pin',-7.4,4.6,0),('go_pin',-7.4,.6,0),('roser',-6.0,5.6,0),('flbdr',-7.2,-3.4,P/2),('sundl',-7.4,-6.4,0),('lantp',-1.75,12.9,0),('lantp',1.75,12.9,0),('gmetr',4.45,-4.3,P/2),('bikek',6.0,-2.6,.5)],
 lodge=[('binga',5.2,-4.95,0,-.5),('binre',5.95,-4.95,0,-.5),('firwd',2.0,-4.62,0,-.5),('canoe',3.4,-6.15,P/2,-.5),('gmetr',4.45,-4.42,0,-.5),('bfeed',7.4,-5.6,0,-.5),('lantp',7.6,6.75,0,-.5),('rock' if 0 else 'fern' if 0 else 'lo_bnc',7.2,-3.0,P/2,-.5)],
 villa=[('binga',-7.2,-2.6,-P/2),('binre',-7.2,-3.4,-P/2),('tcypr',-2.0,9.4,0),('tcypr',3.2,9.4,0),('tlemo',10.0,5.6,0),('tlemo',10.4,1.6,1.5),('urnpl',-1.0,8.3,0),('urnpl',2.2,8.3,0),('spotg',-2.9,9.6,P),('spotg',4.1,9.6,P),('foun2',9.6,-4.4,0),('flbdl',9.4,9.0,.4),('pingp',-9.8,-7.6,.5),('acout',7.5,-3.0,P/2)])
C={c['id']:c for c in json.load(open('site/catalog.json'))};LIT={'plght','tiki7','lantp','spotg'}
json.dump({h:dict(i=[[k+1,i,None if not C[i].get('t') else C[i]['t'][0],[x,y[0] if y else round(-G[h],3),z],round(a,4),[0,round(sin(a/2),4),0,round(cos(a/2),4)],0,-1,1 if i in LIT else 0,None,0,0] for k,(i,x,z,a,*y) in enumerate(L)]) for h,L in Y.items()},open('site/yards.json','w'))
