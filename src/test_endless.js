const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1000,height:760}});const p=await ctx.newPage();
const errs=[];p.on('pageerror',e=>errs.push(String(e)));
const srv=http.createServer((q,r)=>{let f=q.url==='/'?'/page.html':decodeURIComponent(q.url.split('?')[0]);const fp=path.join(process.cwd(),f);
 if(!fs.existsSync(fp)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':f.endsWith('.png')?'image/png':f.endsWith('.mp3')?'audio/mpeg':'text/html; charset=utf-8'});r.end(fs.readFileSync(fp))}).listen(8779);
fs.writeFileSync('page.html','<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none!important}body{margin:0}</style></head><body>'+fs.readFileSync('index.html','utf8')+'</body></html>');
await p.goto('http://localhost:8779/'); await p.waitForSelector('#pick-wade'); await p.click('#pick-wade'); await p.waitForTimeout(500);
// Paul regen
await p.evaluate(()=>{ P.max=P.hp=5000; ents=ents.filter(e=>!e.enemy); wave=WAVES.findIndex(w=>w.boss==='paul'); lock=null; cam=WAVES[wave].at-150; P.x=WAVES[wave].at+90; goT=5000 });
for(let i=0;i<30;i++){ await p.waitForTimeout(100); if(await p.evaluate(()=>!!ents.find(e=>e.boss))) break }
const h0=await p.evaluate(()=>{ const B=ents.find(e=>e.boss); B.hp=150; B.cool=99999; B.spT=99999; B.x=P.x+200; return B.hp });
await p.waitForTimeout(3000); console.log('paul regen 3s', h0,'->', await p.evaluate(()=>ents.find(e=>e.boss).hp.toFixed(1)));
// finish the last wave -> round 2
const hp1=await p.evaluate(()=>{ ents=ents.filter(e=>!e.enemy); wave=WAVES.length; lock=0; return 0 });
await p.waitForTimeout(400);
console.log('round', await p.evaluate(()=>[loopN,wave,Math.round(cam),Math.round(P.x),document.getElementById('over').hidden,roundT>0]));
await p.locator('#cv').screenshot({path:'cc_round2.png'});
await p.evaluate(()=>{ cam=0; P.x=200; }); await p.waitForTimeout(800);
console.log('round 2 foes', await p.evaluate(()=>ents.filter(e=>e.enemy).map(e=>e.char+':'+e.max+'/'+e.dmg)));
// die -> leaderboard
await p.evaluate(()=>{ P.inv=0; hurt(P,99999,true,1,'hurt') }); await p.waitForTimeout(2500);
console.log('over', await p.evaluate(()=>[$('over').hidden,$('lbForm').hidden,$('overText').textContent,document.activeElement.id]));
await p.fill('#lbName','Everest'); await p.keyboard.press('Enter'); await p.waitForTimeout(200);
console.log('saved', await p.evaluate(()=>[$('lbForm').hidden,[...document.querySelectorAll('#lbList li')].map(l=>l.textContent+(l.className?'*':''))]));
await p.locator('.stage').screenshot({path:'cc_lb.png'});
await p.reload(); await p.waitForSelector('#pick-wade'); console.log('persist', await p.evaluate(()=>localStorage.getItem('coyotes-leaderboard')));
console.log('errors',JSON.stringify(errs)); await b.close(); srv.close() })();
