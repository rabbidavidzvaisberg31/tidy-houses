"""Every stove in every house: is there a hood or a flue over it, at the right height, and does it go all the way up; and do the wall cabinets hang high enough"""
import json,zlib,sys,math,re
C={e['id']:e for e in json.load(open('site/catalog.json'))};C2={}
st=re.compile(r'\b(stove|range|cooktop|cooker|hob|oven|hearth)\b',re.I);ho=re.compile(r'\bhood|exhaust|chimney|flue|stovepipe',re.I)
def ST(e):return bool(st.search(e['n'])) and not ho.search(e['n']) and not re.search('mitt|glove|toy|thermo|kettle|microwave|shovel|toaster|grill pan|tool|broom|log|kindling',e['n'],re.I)
if __name__=='__main__':
    hs=sys.argv[1:] or [h['id'] if isinstance(h,dict) else h for h in (json.load(open('site/houses.json')))]
    for h in hs:
        try:b=zlib.decompress(open(f'site/{h}.bin','rb').read())
        except Exception:print(h,'?');continue
        n=int.from_bytes(b[:4],'little');H=json.loads(b[4:4+n]);J=json.load(open(f'site/start_{h}.json'));R=H['rooms']
        def room(p):
            for q in R:
                if q['out'] is None and all(q['lo'][a]-.1<=p[a]<=q['hi'][a]+.1 for a in(0,1,2)):return q
        for r in J['i']:
            e=C.get(r[1])
            if not e:continue
            q=room(r[3]);
            if not q or not re.search('kitch|galley|cook',q['id']+q['n'],re.I):continue
            fl=q['lo'][1];top=q['hi'][1]-fl
            def near(o):return abs(o[3][0]-r[3][0])<.6 and abs(o[3][2]-r[3][2])<.6
            if e['k']!='w' and e['k']!='c' and ST(e) and e['s'][0]>.4 and e['s'][1]>.05 and r[6]<=0 or e['id'] in('cooktop',):
                b0=r[3][1]-fl;ov=[(o[1],C[o[1]]['n'],round(o[3][1]-fl-(C[o[1]]['s'][1]/2 if C[o[1]]['k']=='w' else C[o[1]]['s'][1] if C[o[1]]['k']=='c' else 0),2),C[o[1]]['s'][1],o[4] and C[o[1]]['k']) for o in J['i'] if o is not r and o[1] in C and near(o) and o[3][1]-fl>1.2 and room(o[3]) is q]
                print(f"{h:7}{q['id']:8}{top:.2f} STOVE {e['id']:9}{e['n'][:34]:35}{e['s']} at {[round(v,2) for v in r[3]]} over: {ov}")
            if e['k']=='w' and e['s'][2]>.24 and e['s'][0]>.3 and e['s'][1]>.35:
                lo=r[3][1]-e['s'][1]/2-fl;print(f"{h:7}{q['id']:8}{top:.2f}   wall {e['id']:9}{e['n'][:34]:35}{e['s']} low {lo:.2f} top {lo+e['s'][1]:.2f}",'LOW' if lo<1.33 else '')
