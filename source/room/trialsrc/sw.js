/* Opens the locked files with the key kept on this device. Without a valid code nothing here can be read. */
const ROOT=new URL('./',self.location).pathname,BOX='box-1',DAY=864e5,dec=new TextDecoder;
const TYPE={html:'text/html; charset=utf-8',js:'text/javascript; charset=utf-8',css:'text/css; charset=utf-8',json:'application/json',txt:'text/plain; charset=utf-8',wasm:'application/wasm',jpg:'image/jpeg',png:'image/png',svg:'image/svg+xml',webp:'image/webp',woff2:'font/woff2',ttf:'font/ttf',mp3:'audio/mpeg',ogg:'audio/ogg',wav:'audio/wav'};
self.addEventListener('install',()=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const db=(m,f)=>new Promise((ok,no)=>{const o=indexedDB.open('gate',1);o.onupgradeneeded=()=>o.result.createObjectStore('s');o.onerror=()=>no(o.error);o.onsuccess=()=>{const t=o.result.transaction('s',m),r=f(t.objectStore('s'));t.oncomplete=()=>{ok(r&&r.result);o.result.close()};t.onerror=()=>no(t.error)}});
const get=k=>db('readonly',s=>s.get(k)),put=(k,v)=>db('readwrite',s=>s.put(v,k));
const open=async(key,b)=>new Uint8Array(await crypto.subtle.decrypt({name:'AES-GCM',iv:b.subarray(0,12)},key,b.subarray(12)));
const unzip=async b=>new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
let S=null,busy=null;
async function check(){   // who is this, may they still, and which files are there now -> '' or why not
  const me=await get('me').catch(()=>null);if(!me)return'code';let j=null,now=Date.now();const c=await caches.open(BOX);
  try{const r=await fetch(ROOT+'k.json?t='+now,{cache:'no-store'});if(r.ok){j=await r.json();const d=Date.parse(r.headers.get('date')||'');if(d)now=Math.max(now,d);await put('list',j);await put('seen',Date.now())}}catch(e){}
  if(!j){j=await get('list');const s=await get('seen')||0;if(!j||Math.abs(Date.now()-s)>3*DAY)return'net'}
  const t=j.t[me.id];if(!t)return'gone';let q;try{q=JSON.parse(dec.decode(await open(me.kek,b64(t))))}catch(e){return'gone'}
  if(now>q.until)return'over';
  if(!S||S.m!==j.m){const key=await crypto.subtle.importKey('raw',b64(q.k),'AES-GCM',false,['decrypt']);const u=ROOT+'f/'+j.m;let r=await c.match(u);if(!r){r=await fetch(u);if(!r.ok)return'net';await c.put(u,r.clone())}
    const L=JSON.parse(dec.decode(await unzip(await open(key,new Uint8Array(await r.arrayBuffer())))));S={m:j.m,key,L,n:q.n};
    const ok=new Set(Object.values(L).map(x=>x[0]));ok.add(j.m);for(const r of await c.keys())if(!ok.has(r.url.split('/').pop()))c.delete(r)}
  return''}
const ready=()=>S?Promise.resolve(''):busy=busy||check().finally(()=>busy=null);
async function file(p){const x=S.L[p];if(!x)return null;const c=await caches.open(BOX),u=ROOT+'f/'+x[0];let r=await c.match(u);if(!r){r=await fetch(u);if(!r.ok)throw Error(r.status);c.put(u,r.clone()).catch(()=>{})}
  const b=await open(S.key,new Uint8Array(await r.arrayBuffer()));return x[1]?unzip(b):b}
const send=(b,p)=>new Response(b,{headers:{'Content-Type':TYPE[p.split('.').pop()]||'application/octet-stream','Content-Length':b.length,'Cache-Control':'no-store'}});
async function page(){let w;try{w=await check()}catch(e){w='net'}if(w)return Response.redirect(ROOT+'?'+w,302);
  let t=dec.decode(await file('index.html'));t=t.replace('<head>',`<head><script>window.TN=${+S.n};</script>`);return send(new TextEncoder().encode(t),'index.html')}
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||!u.pathname.startsWith(ROOT+'play/'))return;const p=decodeURIComponent(u.pathname.slice(ROOT.length+5));
  if(e.request.mode==='navigate')return e.respondWith(p===''||p==='index.html'?page():Response.redirect(ROOT+'play/',302));
  e.respondWith((async()=>{try{if(await ready())return new Response('',{status:403});const b=await file(p);return b?send(b,p):new Response('',{status:404})}catch(x){return new Response('',{status:503})}})())});
