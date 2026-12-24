const {chromium}=require('playwright');(async()=>{const S=process.env.OUT,b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:844}}),errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
const add=async n=>{await p.fill('#nn',n);await p.click('#add .btn')},mk=(g,r,o)=>({g,r,overall:o,sat:o,look:o,hard:'Just right',again:'Yes',best:[],done:5,total:9}),ok=(n,c)=>console.log(c?'ok  ':'FAIL',n);
await p.goto('http://localhost:8123/');ok('asks who first',await p.isVisible('#who'));await p.screenshot({path:S+'/w0.png'});await p.click('#add .btn');ok('blank name refused',await p.isVisible('#who'));
await add('Ann');ok('menu',(await p.innerText('#sw')).includes('Ann'));await p.screenshot({path:S+'/w1.png'});
const ids=()=>p.evaluate(()=>JSON.parse(localStorage['tidy.players']));let[a]=await ids();
await p.evaluate(([i,x])=>localStorage.setItem('tidy.answers.'+i,JSON.stringify({'beach-free':x})),[a.id,mk('beach','free',5)]);
await p.reload();ok('one player goes straight in',await p.isVisible('#hub'));await p.click('#sw');await add('<b>Ben</b>');ok('second starts empty',!(await p.isVisible('#toRes')));
let l=await ids();await p.evaluate(([i,d])=>localStorage.setItem('tidy.draft.'+i,JSON.stringify(d)),[l[1].id,{g:'beach',r:'free',best:[],overall:2,sat:2,look:2,hard:'Too easy',again:'No',note:'hey'}]);
await p.reload();ok('two players: asks',await p.isVisible('#who'));await p.screenshot({path:S+'/w2.png'});ok('name shown as text',(await p.innerText('#names')).includes('<b>Ben</b>'));
await p.click('#names button:nth-child(2)');ok('his draft came back',await p.inputValue('#note')==='hey');await p.click('#save');await p.evaluate(()=>navigator.clipboard.writeText=()=>Promise.reject());await p.click('#cp');const t=await p.inputValue('#txt');ok('his result',t.includes('from <b>Ben</b>')&&t.includes('liked 2/5'));
await p.click('#bk');await p.click('#sw');await p.click('#names button:nth-child(1)');await p.click('#toRes');await p.click('#cp');const u=await p.inputValue('#txt');ok('her result untouched',u.includes('from Ann')&&u.includes('liked 5/5'));
await p.click('#bk');await p.click('#sw');await add('ann');ok('same name reuses player',(await ids()).length===2);console.log('errors',errs);await b.close()})()
