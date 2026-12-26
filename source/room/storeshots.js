// pictures for the App Store page, at the sizes Apple asks for: node storeshots.js <url> <phone|pad> [names]
const {chromium}=require('playwright'),fs=require('fs');
const V={ // name: [house, what to do, wait]
 street:['street',"G.call('st',{at:[1.5,1.62,30],yaw:.12,pitch:-.02})"],
 beach:['beach',"R(0)"],vic:['vic',"R(0)"],villa:['villa',"R(0)"],craft:['craft',"R(0)"],
 list:['beach',"document.querySelector('#all')?.click()"],kyoto:['kyoto',"R(0)"],treeh:['treeh',"R(0)"],lodge:['lodge',"R(0)"]};
(async()=>{const[,,url,kind,only]=process.argv,pad=kind==='pad';const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});fs.mkdirSync('store/'+kind,{recursive:true});
const extra=process.env.V?JSON.parse(process.env.V):{};const L={...V,...extra};const S=+process.env.DSF||(pad?2:3);
for(const n of(only?only.split(','):Object.keys(L))){const[h,js]=L[n];const p=await b.newPage({viewport:pad?{width:1032,height:1376}:{width:440,height:956},deviceScaleFactor:S,hasTouch:true,isMobile:true});
await p.addInitScript(h=>{for(const[k,v]of Object.entries({'house.seen':'1','house.street':'1','house.wx':'clear','house.lots':JSON.stringify({L1:'tudor',R1:'treeh',L2:'greek',R2:'kyoto',L3:'lodge',R3:'ranch'}),'house.mine':JSON.stringify(['tudor','treeh','greek','kyoto','lodge','ranch'])}))localStorage.setItem(k,v)},h);
await p.goto(url+'?house='+h+'&hq');const t=Date.now();while(!await p.evaluate(()=>window.READY).catch(()=>0)&&Date.now()-t<90000)await p.waitForTimeout(300);
await p.evaluate(js=>{window.R=i=>G.call('hop',{r:i});eval(js)},js).catch(async()=>{await p.addScriptTag({content:'window.R=i=>G.call("hop",{r:i});'+js}).catch(e=>console.log(n,e.message.slice(0,120)))});
await p.waitForTimeout(+process.env.W||15000);await p.screenshot({path:`store/${kind}/${n}.png`,timeout:90000});console.log(n,Math.round((Date.now()-t)/1000)+'s');await p.close()}await b.close()})().catch(e=>{console.log(e.message.slice(0,300));process.exit(1)});
