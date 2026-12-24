import json,math
L=[]
def a(id,x,z,y=0,yaw=0,t=None,wl=-1):
    q=[0,math.sin(math.radians(yaw)/2),0,math.cos(math.radians(yaw)/2)];L.append([len(L)+1,id,t,[x,y,z],math.radians(yaw),q,0,wl])
a('rugw',1.3,.35,yaw=90,t='#eee6d8');a('sofa',2.62,.4,yaw=-90,t='#d9d2c5');a('coffee',1.3,.4);a('lounge',-.55,1.0,yaw=72);a('teddy',.15,-.75,yaw=38,t='#eee6d8')
a('booklow',-.75,-2.45);a('booktall',2.35,-2.5);a('ptree',-2.6,-2.1);a('arc',2.85,1.95,yaw=125);a('flamp',2.85,-1.05);a('desk',-2.83,-.2,yaw=90);a('egg',-2.0,-.1,yaw=-75);a('basket',1.5,-2.35);a('pouf',1.35,1.75,t='#b9a68c');a('sidet',2.75,-.98+.27)
a('pillin',2.72,-.28,.6,-82,'#8f9a8b');a('pilvel',2.72,1.02,.6,-100,'#b38a45');a('throw',2.45,.95,.6,-80,'#a9a39b')
a('books',1.22,.3,.5,70);a('candle',1.45,.28,.5,t='#efece6');a('v1',1.42,.55,.5,t='#a9b3a4');a('mug',2.72,-.72,.6,40,'#6d7f92');a('tlamp',-2.95,-.68,.9,t='#efece6');a('lap',-2.82,-.15,.9,90);a('pens',-2.98,.28,.9,t='#3c4757');a('noteb',-2.7,-.55,.9,70)
a('pleaf',-1.25,-2.45,.9);a('v2',-.25,-2.45,.9,t='#c9a08c');a('books2',-.7,-2.42,.9,15);a('bin',-1.22,-2.43,.2,t='#a9a39b');a('bin',-.75,-2.43,.2,t='#a9a39b');a('wbasket',-.3,-2.43,.2);a('bookr',-1.22,-2.45,.55);a('jar',-.4,-2.45,.55);a('jarc',-.25,-2.45,.55)
for s,ids in enumerate([['cbinl','cbins'],['bookr','horse'],['v3','bookr2'],['cam','ency'],['psucc','jar']]):
    for k,i in enumerate(ids):a(i,2.15+.38*k,-2.48,.06+.395*s,t='#ffffff' if i=='v3' else None)
a('frame_sea',3.2,.4,1.65,-90,wl=3);a('frame_tree',3.2,1.45,1.65,-90,wl=3);a('pend',1.3,.4,2.75)
json.dump(dict(i=L,w='#efece6',f=0,settle=True),open('site/start.json','w'))
