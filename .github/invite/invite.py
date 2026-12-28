"""Looks at (mode "look") or sets up (mode "make") the TestFlight group with an invite link. The log is public: it says only what is there, never a name, an address or the link itself."""
import os,sys,time,json,subprocess,urllib.request,urllib.error,jwt
A='https://api.appstoreconnect.apple.com/v1/';B='com.tidyhouses.app';mode=open('.github/invite/mode').read().strip()
def tok():return jwt.encode(dict(iss=os.environ['ISSUER'].strip(),iat=int(time.time()),exp=int(time.time())+900,aud='appstoreconnect-v1'),os.environ['KEY'],algorithm='ES256',headers=dict(kid=os.environ['KEY_ID'].strip()))
T=tok()
def api(m,p,d=None,ok=False):
    q=urllib.request.Request(A+p,method=m,data=json.dumps(d).encode() if d else None,headers={'Authorization':'Bearer '+T,'Content-Type':'application/json'})
    try:
        r=urllib.request.urlopen(q,timeout=60).read();return json.loads(r) if r else {}
    except urllib.error.HTTPError as e:
        x=json.loads(e.read() or b'{}');print('refused',m,p.split('?')[0].split('/')[0],e.code,[(i.get('code'),i.get('title')) for i in x.get('errors',[])])
        if ok:return None
        sys.exit(1)
app=api('GET','apps?filter[bundleId]='+B)['data'][0]['id']
def state():
    bs=api('GET',f'builds?filter[app]={app}&sort=-uploadedDate&limit=8&include=preReleaseVersion,betaAppReviewSubmission,buildBetaDetail');inc={(i['type'],i['id']):i['attributes'] for i in bs.get('included',[])}
    for b in bs['data']:
        rel=lambda n:inc.get((lambda d:(d['type'],d['id']) if d else None)(b['relationships'].get(n,{}).get('data')),{});b['pl']=rel('preReleaseVersion').get('platform');b['rv']=rel('betaAppReviewSubmission').get('betaReviewState');b['bd']=rel('buildBetaDetail')
        print('build',b['attributes']['version'],b['pl'],b['attributes']['processingState'],'expired' if b['attributes']['expired'] else '',b['rv'],b['bd'].get('internalBuildState'),b['bd'].get('externalBuildState'))
    gs=api('GET',f'apps/{app}/betaGroups')['data']
    for i,g in enumerate(gs):a=g['attributes'];print('group',i,'internal' if a['isInternalGroup'] else 'external','link on' if a.get('publicLinkEnabled') else 'no link')
    return bs['data'],gs
CT=('contactFirstName','contactLastName','contactPhone','contactEmail')
bs,gs=state();rd=api('GET',f'apps/{app}/betaAppReviewDetail')['data'];lo=api('GET',f'apps/{app}/betaAppLocalizations')['data']
print('contact filled in',[bool(rd['attributes'].get(k)) for k in CT],'description',[bool(l['attributes'].get('description')) for l in lo],'feedback address',[bool(l['attributes'].get('feedbackEmail')) for l in lo])
src=None
for o in api('GET','apps?limit=50')['data']:   # the same owner's other apps: is the contact filled in there
    if o['id']==app:continue
    x=api('GET',f"apps/{o['id']}/betaAppReviewDetail",ok=True);y=api('GET',f"apps/{o['id']}/betaAppLocalizations",ok=True)
    if x and all(x['data']['attributes'].get(k) for k in CT):src=src or (x['data']['attributes'],[l['attributes'].get('feedbackEmail') for l in (y or {}).get('data',[]) if l['attributes'].get('feedbackEmail')])
print('contact known from another app of this account',bool(src),'feedback address too',bool(src and src[1]))
if mode!='make':sys.exit(0)
