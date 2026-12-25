// makes models light: node slim.mjs [ids...]   raw/<id>.bin -> site/items/<id>.bin
// The same shape to a fraction of a millimeter with far fewer triangles, plus lighter versions for when it is far away.
import {readFileSync,writeFileSync,readdirSync} from 'fs';import zlib from 'zlib';import {Worker,isMainThread,workerData,parentPort} from 'worker_threads';
import {MeshoptSimplifier as S,MeshoptEncoder as E} from '/home/user/tools/node_modules/meshoptimizer/index.js';
const oct=(x,z)=>{x=x/32767.5-1;z=z/32767.5-1;let y=1-Math.abs(x)-Math.abs(z);if(y<0){const t=x;x=(1-Math.abs(z))*(x>=0?1:-1);z=(1-Math.abs(t))*(z>=0?1:-1)}const l=Math.hypot(x,y,z)||1;return[x/l,y/l,z/l]};
export function slim(id){
 const b=new Uint8Array(zlib.inflateSync(readFileSync(`raw/${id}.bin`))),v=new DataView(b.buffer,b.byteOffset),hl=v.getUint32(0,true),h=JSON.parse(new TextDecoder().decode(b.subarray(4,4+hl)));let o=4+hl;o+=(4-o%4)%4;const out=[];let t0=0,t1=0,t2=0;const size=Math.hypot(...h.sp),e0=Math.min(6e-4,Math.max(1.5e-4,size*4e-4));
 for(const p of h.parts){const n=p.n,q=new Uint16Array(b.slice(o,o+n*18+(n*18)%4).buffer),c=b.slice(o+n*14,o+n*18);const Q=q.subarray(0,n*3),NN=q.subarray(n*3,n*5),UU=q.subarray(n*5,n*7);o+=n*18;o+=(4-(n*18)%4)%4;let I=new Uint32Array(b.slice(o,o+p.i*4).buffer);o+=p.i*4;t0+=p.i/3;
  // identical corners become one
  const map=new Map(),rm=new Uint32Array(n),key=[];let k=0;for(let i=0;i<n;i++){const s=`${Q[i*3]},${Q[i*3+1]},${Q[i*3+2]},${NN[i*2]>>5},${NN[i*2+1]>>5},${UU[i*2]>>2},${UU[i*2+1]>>2},${c[i*4]>>1},${c[i*4+1]>>1},${c[i*4+2]>>1},${c[i*4+3]>>1}`;let r=map.get(s);if(r===undefined){r=k++;map.set(s,r);key.push(i)}rm[i]=r}
  let J=[];for(let i=0;i<I.length;i+=3){const x=rm[I[i]],y=rm[I[i+1]],z=rm[I[i+2]];if(x!==y&&y!==z&&x!==z)J.push(x,y,z)}J=new Uint32Array(J);
  const P=new Float32Array(k*3),A=new Float32Array(k*9);let e3=0,eu=0;for(let j=0;j<k;j++){const i=key[j];for(let a=0;a<3;a++)P[j*3+a]=Q[i*3+a]/65535*h.sp[a];const N=oct(NN[i*2],NN[i*2+1]);A.set(N,j*9);A[j*9+3]=UU[i*2]/65535*p.u[2];A[j*9+4]=UU[i*2+1]/65535*p.u[3];for(let a=0;a<4;a++)A[j*9+5+a]=c[i*4+a]/255}
  for(let i=0;i<J.length;i+=3){const x=J[i],y=J[i+1];e3+=Math.hypot(P[x*3]-P[y*3],P[x*3+1]-P[y*3+1],P[x*3+2]-P[y*3+2]);eu+=Math.hypot(A[x*9+3]-A[y*9+3],A[x*9+4]-A[y*9+4])}
  // how far shading may drift is tied to how far the shape may: light and dark, the way a face points, and where the picture sits
  let L=[];if(J.length){const sc=S.getScale(P,3)||1,m=eu>1e-6?e3/eu:0,w=(e,n,a)=>[e/n,e/n,e/n,.35*m,.35*m,e/a,e/a,e/a,e/a].map(x=>x/sc),
   go=(src,e,n,a)=>S.simplifyWithAttributes(src,P,3,A,9,w(e,n,a),null,0,e,['ErrorAbsolute']);
   let ar=0,vo=0;for(let i=0;i<J.length;i+=3){const[a,b,c]=[J[i]*3,J[i+1]*3,J[i+2]*3],u=[0,1,2].map(q=>P[b+q]-P[a+q]),t=[0,1,2].map(q=>P[c+q]-P[a+q]),x=[u[1]*t[2]-u[2]*t[1],u[2]*t[0]-u[0]*t[2],u[0]*t[1]-u[1]*t[0]];ar+=Math.hypot(...x)/2;vo+=(P[a]*x[0]+P[a+1]*x[1]+P[a+2]*x[2])/6}
   const thin=Math.max(4*Math.abs(vo)/Math.max(ar,1e-9),.002);   // wires and rods must stay whole however far away
   let[J0]=go(J,e0,.12,.03);if(!J0.length)J0=J;let last=J0;L=[[0,J0]];for(const f of[5,16,40]){const e=Math.min(e0*f,thin*.3),[K]=go(J0,e,.25,.035);if(!K.length)break;if(K.length<last.length*.7){L.push([e,K]);last=K}}}
  else L=[[0,J]];
  const all=new Uint32Array(L.reduce((a,l)=>a+l[1].length,0));let z=0;for(const l of L){all.set(l[1],z);z+=l[1].length}
  // the order the graphics chip likes, and only the corners still in use
  const first=L[0][1].slice(),[re,m]=first.length?E.reorderMesh(first,true,true):[new Uint32Array(k).fill(0xffffffff),0];const back=new Uint32Array(m);for(let i=0;i<k;i++)if(re[i]!==0xffffffff)back[re[i]]=i;
  const out2=[first];for(const l of L.slice(1)){const s=l[1].map(x=>re[x]);out2.push(s)}
  // what the lighter ones use must all be there
  for(const s of out2.slice(1))for(const x of s)if(x===0xffffffff)throw Error(id+' lod vertex missing');
  const sub=(src,w)=>{const r=new src.constructor(m*w);for(let i=0;i<m;i++)for(let a=0;a<w;a++)r[i*w+a]=src[key[back[i]]*w+a];return r},raw=x=>new Uint8Array(x.buffer,x.byteOffset,x.byteLength);
  p.n=m;p.i=first.length;if(out2.length>1)p.l=out2.slice(1).map((s,i)=>[+L[i+1][0].toPrecision(3),s.length]);else delete p.l;t1+=p.i/3;t2+=out2[out2.length-1].length/3;out.push(raw(sub(Q,3)),raw(sub(NN,2)),raw(sub(UU,2)),raw(sub(c,4)));if((m*18)%4)out.push(new Uint8Array(4-(m*18)%4));for(const s of out2)out.push(raw(Uint32Array.from(s)))}
 const tail=b.slice(o);let hd=new TextEncoder().encode(JSON.stringify(h));const pad=(4-(4+hd.length)%4)%4,u=new Uint8Array(4);new DataView(u.buffer).setUint32(0,hd.length,true);const R=zlib.deflateSync(Buffer.concat([u,hd,new Uint8Array(pad),...out,tail]),{level:9});writeFileSync(`site/items/${id}.bin`,R);return[id,t0,t1,t2,R.length]}
if(isMainThread){let ids=process.argv.slice(2);if(!ids.length)ids=readdirSync('raw').filter(f=>f.endsWith('.bin')).map(f=>f.slice(0,-4));const K=Math.min(4,ids.length);let done=[],left=K;for(let i=0;i<K;i++)new Worker(new URL(import.meta.url),{workerData:ids.filter((_,j)=>j%K===i)}).on('message',r=>done.push(r)).on('error',e=>console.log('ERR',e.message)).on('exit',()=>{if(--left)return;const s=i=>done.reduce((a,r)=>a+r[i],0);console.log(done.length,'models; triangles',Math.round(s(1)),'->',Math.round(s(2)),'far',Math.round(s(3)),'MB',(s(4)/1e6).toFixed(1));writeFileSync('slim.json',JSON.stringify(done))})}
else{await S.ready;await E.ready;for(const id of workerData)try{parentPort.postMessage(slim(id))}catch(e){console.log('ERR',id,e.stack.split('\n').slice(0,3).join(' '))}}
