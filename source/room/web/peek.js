/* Looking in from the street. Every house has a strip of small pictures, six for each room (peek/<house>.jpg, made by peek.js for the furnishings
   a house comes with). When you leave a house, the rooms you changed are photographed again and kept on this device. */
window.Peek=(()=>{
const BOX='house-peek-1',N=96,url=h=>'peek-own/'+h+'.jpg';let D=null;
const info=async()=>D||(D=await(await fetch('peek/peek.json?v='+window.VER)).json().catch(()=>({})));
const own=async h=>{try{return await(await caches.open(BOX)).match(url(h))}catch(e){return null}};
const hash=s=>{let h=5381;for(let i=0;i<s.length;i++)h=(h*33^s.charCodeAt(i))>>>0;return h.toString(36)};
/* what is in each room, as one short word a room */
const sig=(d,R)=>{const L=R.map(()=>[]);for(const r of d.i||[]){const[x,y,z]=r[3];let b=-1,bd=.6;R.forEach((q,i)=>{const e=Math.hypot(Math.max(q.lo[0]-x,0,x-q.hi[0]),Math.max(q.lo[1]-y,0,y-q.hi[1]),Math.max(q.lo[2]-z,0,z-q.hi[2]));if(e<bd-.001){bd=e;b=i}});if(b>=0)L[b].push([r[1],r[2],r[3].map(v=>Math.round(v*20)),Math.round((r[4]||0)*10),r[9]||0].join())}
 return R.map((q,i)=>hash(L[i].sort().join(';')+'|'+Object.keys(d.s||{}).filter(k=>k.slice(0,k.lastIndexOf('.'))===q.id).sort().map(k=>k+JSON.stringify(d.s[k])).join()))};
const img=async b=>{const u=URL.createObjectURL(b),i=new Image();i.src=u;await i.decode();URL.revokeObjectURL(u);return i};
/* the engine's plain dots as a drawing */
const paint=s=>{const w=s.px*6,h=s.px*s.r.length,q=atob(s.rgb),I=new ImageData(w,h);for(let i=0,j=0;i<q.length;i+=3,j+=4){I.data[j]=q.charCodeAt(i);I.data[j+1]=q.charCodeAt(i+1);I.data[j+2]=q.charCodeAt(i+2);I.data[j+3]=255}const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').putImageData(I,0,0);return c};
return{paint,
/* for the street: one house after the other goes to the engine; a part of a building comes as [part, building, [from, to height]] */
async street(houses,put,send){let I;try{I=await info()}catch(e){return}for(const e of houses){const[h,to,y]=[].concat(e),q=I[h.split('~')[0]];if(!q)continue;try{let r=await own(h);if(!r||!r.ok)r=await fetch('peek/'+h.split('~')[0]+'.jpg?v='+window.VER);if(!r.ok)continue;const m=await img(await r.blob()),c=document.createElement('canvas');c.width=m.width;c.height=m.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(m,0,0);send('st',{peek:{h:to||h,y,w:c.width,t:c.height,b:put(g.getImageData(0,0,c.width,c.height).data.buffer),r:q.b}})}catch(e){}}},
/* on the way out: rooms that are not as they were last pictured. ask(rooms) gets the engine's pictures */
async leave(h,R,now,first,store,ask){try{const I=(await info())[h.split('~')[0]];if(!I||!window.caches)return;const K='house.peek.'+h,a=sig(now,R),b=store.get(K,null)||sig(first,R),L=I.r.filter(i=>a[i]!==b[i]);if(!L.length){store.set(K,a);return}
 const s=await ask(L,N);if(!s||!s.r.length)return;const old=await own(h),base=await img(await(old&&old.ok?old:await fetch('peek/'+h.split('~')[0]+'.jpg?v='+window.VER)).blob()),fresh=paint(s),c=document.createElement('canvas');c.width=N*6;c.height=N*I.r.length;const g=c.getContext('2d');g.drawImage(base,0,0);
 s.r.forEach((r,k)=>g.drawImage(fresh,0,k*N,N*6,N,0,I.r.indexOf(r)*N,N*6,N));const out=await new Promise(r=>c.toBlob(r,'image/jpeg',.86));await(await caches.open(BOX)).put(url(h),new Response(out,{headers:{'Content-Type':'image/jpeg'}}));for(const r of s.r)b[r]=a[r];store.set(K,b)}catch(e){console.warn('peek',e.message)}},sig}})();
