# towns.txt and zones.txt for "weather where I live": python3 -I towns.py <natural earth 10m populated places (public domain)>
import json,sys,re
F=json.load(open(sys.argv[1]))['features'];L=[]
for f in F:
    p=f['properties'];n=p['nameascii'] or p['name'];c=p['adm0name'];a=p.get('adm1name') or '';pop=p['pop_max'] or 0
    if pop<(20000 if p['iso_a2'] in('US','CA','IL') else 120000):continue
    where={'United States of America':a,'Canada':a}.get(c,c);L.append((-pop,f"{p['name']}, {where}" if where else p['name'],n,p['latitude'],p['longitude']))
L.sort();seen=set();o=[]
for _,n,q,la,lo in L:
    if n in seen or '|' in n:continue
    seen.add(n);o.append(f'{n}|{la:.1f}|{lo:.1f}')
open('/home/user/realroom/web/towns.txt','w').write('\n'.join(o))
Z={}
for l in open('/usr/share/zoneinfo/zone.tab'):
    if l[0]=='#':continue
    cc,xy,z=l.split('\t')[:3];m=re.match(r'([+-]\d+)([+-]\d+)',xy.strip());f=lambda s:(1 if s[0]=='+' else -1)*(int(s[1:-2])+int(s[-2:])/60 if len(s)<6 else int(s[1:-4])+int(s[-4:-2])/60)
    g=lambda s,d:(1 if s[0]=='+' else -1)*(int(s[1:1+d])+int(s[1+d:3+d])/60);Z[z.strip()]=(cc,g(m[1],2),g(m[2],3))
for l in open('/usr/share/zoneinfo/tzdata.zi'):
    if l.startswith('L '):
        _,a,b=l.split()[:3]
        if a in Z and b not in Z:Z[b]=Z[a]
open('/home/user/realroom/web/zones.txt','w').write('\n'.join(f'{z}|{c}|{a:.1f}|{b:.1f}' for z,(c,a,b) in sorted(Z.items())));print(len(o),len(Z),o[:3],[x for x in o if 'New Jersey' in x][:4])
