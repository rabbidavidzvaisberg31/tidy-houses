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
        x=json.loads(e.read() or b'{}');print('refused',m,p.split('?')[0].split('/')[0],e.code,[(i.get('code'),i.get('title'),'' if '@' in str(i.get('detail')) else str(i.get('detail'))[:200]) for i in x.get('errors',[])])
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

# ---- set up: what is missing is added, what is there stays as it is
R=lambda t,i:dict(data=dict(type=t,id=i));TXT='Decorate and organize beautiful homes in 3D. Walk around, open things, move anything anywhere. Please tell us what you like and what does not work.'
if not all(rd['attributes'].get(k) for k in CT) and src:
    api('PATCH','betaAppReviewDetails/'+rd['id'],dict(data=dict(type='betaAppReviewDetails',id=rd['id'],attributes=dict({k:src[0][k] for k in CT},demoAccountRequired=False,notes='No account is needed. The game opens on a street; tap the house to go in.'))));print('contact copied from the other app')
if not lo:
    a=dict(locale='en-US',description=TXT);a.update(dict(feedbackEmail=src[1][0]) if src and src[1] else {});api('POST','betaAppLocalizations',dict(data=dict(type='betaAppLocalizations',attributes=a,relationships=dict(app=R('apps',app)))));print('description added')
me=[g for g in gs if g['attributes']['isInternalGroup']]
if not me:
    g=api('POST','betaGroups',dict(data=dict(type='betaGroups',attributes=dict(name='Me',isInternalGroup=True,hasAccessToAllBuilds=True),relationships=dict(app=R('apps',app)))),ok=True)
    if g:
        print('internal group made');u=[x['attributes'] for x in api('GET','users?limit=50',ok=True).get('data',[]) if 'ACCOUNT_HOLDER' in x['attributes'].get('roles',[])]
        if u:print('owner added' if api('POST','betaTesters',dict(data=dict(type='betaTesters',attributes=dict(email=u[0]['username'],firstName=u[0]['firstName'],lastName=u[0]['lastName']),relationships=dict(betaGroups=dict(data=[dict(type='betaGroups',id=g['data']['id'])])))),ok=True) else 'owner not added')
b=next(b for b in bs if b['pl']=='IOS' and b['attributes']['processingState']=='VALID' and not b['attributes']['expired']);print('build chosen',b['attributes']['version'])
fr=next((g for g in gs if not g['attributes']['isInternalGroup']),None)
if not fr:fr=api('POST','betaGroups',dict(data=dict(type='betaGroups',attributes=dict(name='Friends',publicLinkEnabled=True,publicLinkLimitEnabled=True,publicLinkLimit=100,feedbackEnabled=True),relationships=dict(app=R('apps',app)))))['data'];print('friends group made')
bl=api('GET',f"builds/{b['id']}/betaBuildLocalizations")['data']
if not bl:api('POST','betaBuildLocalizations',dict(data=dict(type='betaBuildLocalizations',attributes=dict(locale='en-US',whatsNew='Everything: furnish the house, visit the showroom, add homes, walk and drive around.'),relationships=dict(build=R('builds',b['id'])))))
elif not bl[0]['attributes'].get('whatsNew'):api('PATCH','betaBuildLocalizations/'+bl[0]['id'],dict(data=dict(type='betaBuildLocalizations',id=bl[0]['id'],attributes=dict(whatsNew='Everything: furnish the house, visit the showroom, add homes, walk and drive around.'))))
api('POST',f"betaGroups/{fr['id']}/relationships/builds",dict(data=[dict(type='builds',id=b['id'])]),ok=True)
if not b['rv']:print('sent for review' if api('POST','betaAppReviewSubmissions',dict(data=dict(type='betaAppReviewSubmissions',relationships=dict(build=R('builds',b['id'])))),ok=True) else 'not sent for review')
state();l=api('GET','betaGroups/'+fr['id'])['data']['attributes'].get('publicLink');print('link there',bool(l))
if l:   # only for the holder of the private key
    open('/tmp/l','w').write(l);print('SEALED',subprocess.check_output('openssl pkeyutl -encrypt -pubin -inkey .github/invite/pub.pem -pkeyopt rsa_padding_mode:oaep -in /tmp/l | base64 -w0',shell=True).decode())
