# things hung on a wall that cover a window or a doorway
import json,math,sys,importlib;sys.path.insert(0,'.')
C={e['id']:e for e in json.load(open('site/catalog.json'))};import glob
hs=sys.argv[1:] or sorted(f[11:-5] for f in glob.glob('site/start_*.json'))
BEACH={'rooms': [('living', 'Living room', -3.2, 3.0, -5.2, 0, 'OAK', 0.5), ('kitchen', 'Kitchen', 3.12, 9.0, -5.2, 0, 'OAK', -0.5), ('bed', 'Main bedroom', -8.0, -3.32, -5.2, 0, 'OAK', 0.45), ('closet', 'Closet', -8.0, -5.5, 0.12, 4.2, 'OAK', 2.75), ('bath', 'Bathroom', -5.38, -2.9, 0.12, 4.2, 'TIL', 0.62), ('hall', 'Entry', -2.78, -0.2, 1.72, 5.8, 'OAK', -2.8), ('teen', 'Bedroom two', -0.08, 4.9, 1.72, 5.8, 'OAK', 0.3), ('laundry', 'Laundry and pantry', 5.02, 9.0, 1.72, 5.8, 'TIL', 2.7), ('hway', 'Hallway', -2.78, 9.0, 0.12, 1.6, 'OAK', 0.3), ('deck', 'Back deck', -8.1, 9.1, -8.6, -5.34, (0.36, 0.27, 0.19), 0.35), ('patio', 'Front patio', -8.1, -2.9, 4.34, 8.8, (0.42, 0.39, 0.35), -0.45), ('mech', 'Mechanical room', 9.12, 11.2, 1.72, 5.8, (0.45, 0.44, 0.42), -0.35)], 'win': [(0, 0, -2.85, 2.65, 0, 2.45, 4), (1, 0, 4.6, 8.6, 1.02, 2.45, 4), (1, 3, -4.4, -1.0, 0, 2.45, 3), (2, 0, -7.6, -4.0, 0, 2.45, 3), (2, 1, -4.4, -3.2, 0.95, 2.45, 1), (3, 1, 1.6, 2.8, 1.55, 2.45, 1), (4, 2, -4.75, -3.55, 1.45, 2.45, 1), (5, 2, -2.45, -0.55, 0, 2.45, 2), (6, 2, 0.9, 4.2, 0.45, 2.45, 4), (7, 2, 5.9, 8.2, 1.15, 2.45, 2), (11, 3, 3.0, 4.4, 1.75, 2.45, 1), (8, 3, 0.42, 1.3, 0.45, 2.45, 1)], 'doors': [(0, 1, -4.1, -0.7, 2.45), (0, 2, -1.35, -0.4, 2.12), (0, 8, -2.35, -0.65, 2.45), (2, 3, -7.2, -6.25, 2.12), (2, 4, -5.1, -4.15, 2.12), (8, 5, -2.35, -0.65, 2.45), (4, 8, 0.55, 1.4, 2.12), (5, 6, 4.2, 5.15, 2.12), (1, 8, 6.6, 7.6, 2.12), (8, 7, 6.6, 7.6, 2.12), (8, 6, 4.0, 4.78, 2.12), (6, 7, 2.2, 3.1, 2.12), (10, 5, 4.55, 5.5, 2.12), (7, 11, 3.2, 4.15, 2.12)], 'H': 2.85}
for h in hs:
    try:PL=BEACH if h=='beach' else importlib.import_module(h).PLAN
    except Exception as e:print(h,'?',e);continue
    RM=PL['rooms'];ops=[(r,w,a,b,lo,hi,'window') for r,w,a,b,lo,hi,*_ in PL['win']]
    for d in PL['doors']:
        a,b,p,q,ht=d[:5];A,B=RM[a],RM[b]
        for me,o in((a,B),(b,A)):
            m=RM[me];gx=max(o[2]-m[3],m[2]-o[3]);gz=max(o[4]-m[5],m[4]-o[5])
            w=(3 if o[2]>=m[3]-.01 else 1) if gx>gz else (2 if o[4]>=m[5]-.01 else 0);ops.append((me,w,p,q,0,ht,'door'))
    for r in json.load(open(f'site/start_{h}.json'))['i']:
        c=C[r[1]];s=c['s']
        if c['k']!='w':continue
        x,y,z=r[3];cs,sn=abs(math.cos(r[4])),abs(math.sin(r[4]));ex=(s[0]*cs+s[2]*sn)/2+.02;ez=(s[0]*sn+s[2]*cs)/2+.02
        for i,R in enumerate(RM):
            y0=R[8] if len(R)>8 else 0;H=R[9] if len(R)>9 else PL['H']
            if not(R[2]-.03<=x<=R[3]+.03 and R[4]-.03<=z<=R[5]+.03 and y0-.05<=y<y0+H):continue
            w=(1 if math.sin(r[4])>0 else 3) if sn>.7 else (0 if math.cos(r[4])>0 else 2);u,hw=(z,s[0]/2) if w%2 else (x,s[0]/2)
            for a_,w_,a,b,lo,hi,k in ops:
                if a_==i and w_==w:
                    ov=min(u+hw,b)-max(u-hw,a);oy=min(y+s[1]/2,y0+hi)-max(y-s[1]/2,y0+lo)
                    if ov>.03 and oy>.05:print(h,R[0],r[1],c['n'],[round(v,2) for v in r[3]],k,(a,b),'across',round(ov,2),'up',round(oy,2))
