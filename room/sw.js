/* Keeps every file of the game on the device. sums.txt (made by build.sh) gives each file's fingerprint, so after an
   update only what really changed is fetched again. Any trouble: straight to the network, as if this were not here. */
const BOX='house-files-1',root=new URL('./',self.location).pathname,far=root.startsWith('/tidy-houses/')?'/tidy-houses-files/h/':'';let sums=null,ver='';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const nameOf=p=>p.startsWith(root)?p.slice(root.length):far&&p.startsWith(far)?p.slice(far.length):null;   // the houses lie next door (index.html: FAR)
const box=()=>caches.open(BOX),keyOf=(f,h)=>root+f+'?h='+h;
let asking={};
async function list(v){   // the fingerprints of build v
  if(sums&&(!v||v===ver))return sums;const c=await box();
  if(!v){const k=(await c.keys()).filter(r=>r.url.includes('/sums.txt?v=')).pop();if(!k)return null;v=new URL(k.url).search.slice(3);if(sums&&v===ver)return sums}
  return asking[v]=asking[v]||(async()=>{try{const u=root+'sums.txt?v='+v;let r=await c.match(u);const fresh=!r;if(fresh){r=await fetch(u);if(!r.ok)return null;await c.put(u,r.clone())}
    const m=new Map((await r.text()).split('\n').map(l=>l.split(' ')));sums=m;ver=v;
    if(fresh)tidy(c,m,u);return m}finally{delete asking[v]}})()}
async function tidy(c,m,u){for(const r of await c.keys()){const x=new URL(r.url),f=x.pathname.slice(root.length);if(f==='sums.txt'){if(x.pathname+x.search!==u)c.delete(r)}else if(f!=='index.html'&&m.get(f)!==x.search.slice(3))c.delete(r)}}
async function give(e,f,v){const q=e.request,p=new URL(q.url).pathname;
  try{const m=await list(v),h=m&&m.get(f);if(!h)return fetch(q);const c=await box(),k=keyOf(f,h),old=await c.match(k);if(old)return old;
    const r=await fetch(p+'?h='+h);if(r.ok&&r.status===200)e.waitUntil(c.put(k,r.clone()).catch(()=>{}));return r}catch(x){return fetch(q)}}
async function page(q){const c=await box().catch(()=>null),net=fetch(q).then(r=>{if(r.ok&&c)c.put(root+'index.html',r.clone()).catch(()=>{});return r});
  const late=new Promise(r=>setTimeout(r,6000));   // no connection, or hardly any: the page as it was last time
  try{const r=await Promise.race([net,late]);if(r)return r}catch(x){}
  const old=c&&await c.match(root+'index.html');return old||net}
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==self.location.origin)return;
  const f=nameOf(u.pathname);if(f===null)return;if(q.mode==='navigate'){if(f===''||f==='index.html')e.respondWith(page(q));return}
  const v=u.searchParams.get('v');if(f==='sums.txt'||f==='sw.js')return;
  if(v||/^(engine\.|game-|fonts\/)/.test(f))e.respondWith(give(e,f,v))});
/* the first visit came straight from the network: keep what it already has */
self.addEventListener('message',e=>{const d=e.data;if(!d||!d.have)return;e.waitUntil((async()=>{const m=await list(d.v),c=await box();if(!m)return;for(const u of d.have){const x=new URL(u),f=nameOf(x.pathname),h=x.origin===self.location.origin&&f&&m.get(f);if(!h||await c.match(keyOf(f,h)))continue;try{const r=await fetch(u,{cache:'force-cache'});if(r.ok)await c.put(keyOf(f,h),r)}catch(y){}}})())});
