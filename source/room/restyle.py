"""Gives each house's starting rooms the furniture of its own architecture: run after start_*.py"""
import json,math
C={c['id']:c for c in json.load(open('site/catalog.json'))}
SW=dict(
vic={2:'vsett',3:'gchr',4:'gchr',5:'marbt',18:'gasol',25:'fstoo',64:'libta',70:'fstoo',100:'pedta',**{i:'balch' for i in range(101,107)},118:'gasol',184:'frtab',188:'gchr',191:'vbedd',192:'vnigh',193:'vnigh',195:'frtab',206:'faint',249:'vnigh'},
craft={13:'settl',16:'morrs',17:'morrr',21:'misfl',22:'misc4',**{i:'misdc' for i in range(29,35)},42:'missb',46:'misc4',71:'mispn',81:'misbd',82:'misnt',83:'misnt',84:'mistl',87:'misdr',91:'mispn',176:'morrs',196:'misnt',197:'mistl',201:'misdc'},
villa={6:'medso',7:'medss',8:'tilec',11:'savon',12:'savon',13:'medsb',19:'ironc2',56:'ironl',57:'ironl',59:'refec',**{i:'frcha' for i in range(60,66)},75:'ironc',80:'libta',84:'frcar',160:'medbd',161:'mednt',162:'mednt',169:'ironc2',170:'savon',203:'frcha',207:'mednt'},
beach={2:'teak2',3:'plcof',5:'cordc',69:'ovalt',**{i:'wishb' for i in range(70,74)},74:'bell2',124:'caneb',125:'cornt',127:'cornt',126:'plamp',128:'plamp',185:'plamp',195:'cornt'})
WOOD=dict(settl='#6e3b22',morrs='#6e3b22',morrr='#6e3b22',misdc='#6e3b22',savon='#6b3f26',frcha='#6b3f26',frcar='#6b3f26')   # saddle leather
for h,sw in SW.items():
    f=f'site/start_{h}.json';d=json.load(open(f));R={r[0]:r for r in d['i']}
    if d.get('sty'):print(h,'already done');continue
    old={u:(R[u][1],list(R[u][3])) for u in sw}
    for u,n in sw.items():
        r=R[u];o=C[r[1]];e=C[n];r[1]=n;r[2]=WOOD.get(n);len(r)>9 and r[9] and r.__setitem__(9,{})
        if e['k']!='c' and n not in('vsett','marbt','settl','medso','medss','tilec','teak2','plcof','libta','pedta','refec','ovalt') or n=='medsb':   # its back stays where the old back was
            k=(e['s'][2]-o['s'][2])/2;r[3][0]+=math.sin(r[4])*k;r[3][2]+=math.cos(r[4])*k
    for u,(oid,p) in old.items():   # what stood on it now stands on the new one, once it has settled
        o=C[oid];e=C[sw[u]]
        if e['k']=='c':continue
        c,s=math.cos(R[u][4]),math.sin(R[u][4])
        for r in d['i']:
            if r[0]==u or r[7]>=0:continue
            dx,dz=r[3][0]-p[0],r[3][2]-p[2];lx,lz=dx*c-dz*s,dx*s+dz*c;y=r[3][1]-p[1]
            if abs(lx)<o['s'][0]/2+.02 and abs(lz)<o['s'][2]/2+.02 and .15<y<o['s'][1]+.3:
                w=R[u][3];kx=min(1,e['s'][0]/o['s'][0]*.96);kz=min(1,e['s'][2]/o['s'][2]*.96);lx*=kx;lz*=kz
                r[3][0]=w[0]+lx*c+lz*s;r[3][2]=w[2]-lx*s+lz*c;r[3][1]=round(w[1]+(y+(.12 if e['g']=='Beds' else 0) if e['g'] in('Seating','Beds') else e['s'][1]+.02),3)
    if h=='vic':
        for u in range(27,31):R[u][:]=(R[u]+[0])[:9]+[{'white':['walnut',None]}]   # dark wood shelves in the library
    d['sty']=1;json.dump(d,open(f,'w'));print(h,len(sw))
