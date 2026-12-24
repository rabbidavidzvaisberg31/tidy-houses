// Plays one version with real pointer drags. node play.js game rule [w h] [maxSeconds]
const {chromium}=require('playwright');const [,,g,r,w=390,h=844,max=100]=process.argv;const S=process.env.OUT||'.';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await(await b.newContext({viewport:{width:+w,height:+h}})).newPage();const errs=[];p.on('console',m=>{if(['error','warning'].includes(m.type())&&!/GPU stall|fonts|GL Driver/.test(m.text()))errs.push(m.text().slice(0,300))});p.on('pageerror',e=>errs.push('PAGE '+e.message));
const t0=Date.now(),T=()=>((Date.now()-t0)/1e3).toFixed(0);await p.goto('http://localhost:8123/');await p.waitForTimeout(300);await p.fill('#nn','Test');await p.click('#add .btn');await p.click(`[data-g=${g}][data-r=${r}]`);
await p.waitForSelector('#hud:not([hidden])',{timeout:90000});const tl=T();
const dbg=async()=>{await p.evaluate(()=>{G.last=null;G.call('debug',{})});return p.evaluate(()=>G.last)};
await p.evaluate(()=>0);await p.waitForTimeout(2500);if(process.env.SHOT)await p.screenshot({path:`${S}/${g}-${r}-${w}-a.png`});
let moves=0,miss=0,ar=0,d;const drag=async(x,y,X,Y)=>{await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move((x+X)/2,(y+Y)/2+30);await p.mouse.move(X,Y+34);await p.waitForTimeout(60);await p.mouse.move(X,Y+34.5);await p.waitForTimeout(60);await p.mouse.up()};
let last=-1,stuck=0;while(Date.now()-t0<max*1000&&stuck<25){ if(await p.$('#survey:not([hidden])'))break; if(await p.$('#extra[hidden] ~ #tabs[hidden]')){await p.waitForTimeout(400);continue}
 if(process.env.FILL&&moves>=+process.env.FILL){if(process.env.SHOT)await p.screenshot({path:`${S}/${g}-${r}-${w}-b.png`});await p.evaluate(()=>{G.call('autofill',{});G.call('finish',{})});await p.waitForSelector('#survey:not([hidden])',{timeout:45000});break}
 d=await dbg();if(!d){await p.waitForTimeout(200);continue}
 if(d.done===last)stuck++;else{stuck=0;last=d.done}
 const it=d.items.filter(i=>i.st==='tray'&&i.a===d.area&&i.to.length&&i.x>5&&i.x<w-5&&i.y<h).sort((a,b)=>b.y-a.y),ex=d.ex.find(e=>!e.d&&e.a===d.area),src=d.src.find(s=>s.a===d.area&&s.n);
 if(moves===6&&process.env.SHOT)await p.screenshot({path:`${S}/${g}-${r}-${w}-b.png`});
 if(it.length&&!(ex&&ex.t==='dirt'&&stuck>3)){const i=it[stuck%it.length];await drag(i.x,i.y,...i.to);moves++;await p.waitForTimeout(30);const e=(await dbg()).items[i.i];if(e.st!=='placed')miss++;}
 else if(src){await p.mouse.click(src.x,src.y);await p.waitForTimeout(1000)}
 else if(ex){if(ex.t==='pic')await p.mouse.click(ex.x,ex.y);else if(ex.t==='jar'){await p.mouse.move(ex.x,ex.y);await p.mouse.down();await p.waitForTimeout(4500);await p.mouse.up()}else{await p.mouse.move(ex.x,ex.y);await p.mouse.down();for(let k=0;k<26;k++)await p.mouse.move(ex.x+(k%2?16:-16),ex.y+(k%3)*3);await p.mouse.up()}}
 else if(d.items.some(i=>i.st!=='placed'&&i.a!==d.area)||d.ex.some(e=>!e.d&&e.a!==d.area)){if(process.env.SHOT&&ar===0)await p.screenshot({path:`${S}/${g}-${r}-${w}-c.png`});ar=1-d.area;await p.click('#t'+ar);await p.waitForTimeout(900)}
 else if(r==='free'){await p.click('#paint');await p.waitForTimeout(300);if(process.env.SHOT)await p.screenshot({path:`${S}/${g}-${r}-${w}-c.png`});await p.click('#fin')}
 else await p.waitForTimeout(500)}
d=await dbg()||d;let sv=await p.waitForSelector('#survey:not([hidden])',{timeout:12000}).then(()=>true,()=>false);let res='';
if(sv){if(process.env.SHOT)await p.screenshot({path:`${S}/${g}-${r}-${w}-s.png`,fullPage:false});for(const s of['overall','sat','look'])await p.click(`[data-q=${s}][data-v="4"]`);await p.click('[data-q=hard][data-v="Just right"]');await p.click('[data-q=again][data-v=Yes]');await p.fill('#note','More plushies!');await p.click('#save');res=await p.innerText('#win h2');if(process.env.SHOT)await p.screenshot({path:`${S}/${g}-${r}-${w}-r.png`})}
console.log(JSON.stringify({g,r,load:tl,secs:T(),moves,miss,done:last,total:d&&d.total,rules:d&&d.rules,fps:d&&d.fps,scale:d&&d.scale,ba:await p.$eval('#ba',e=>!e.hidden),survey:sv,res,errs:[...new Set(errs)].slice(0,6)}));await b.close()})().catch(e=>{console.log(g,r,'FAIL',e.message.slice(0,400));process.exit(1)});
