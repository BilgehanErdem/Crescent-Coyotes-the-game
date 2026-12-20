const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));
const srv=http.createServer((q,r)=>{let f=q.url==='/'?'/page.html':decodeURIComponent(q.url.split('?')[0]);const fp=path.join(process.cwd(),f);
 if(!fs.existsSync(fp)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':f.endsWith('.png')?'image/png':f.endsWith('.mp3')?'audio/mpeg':'text/html; charset=utf-8'});r.end(fs.readFileSync(fp))}).listen(8784);
fs.writeFileSync('page.html','<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none!important}body{margin:0}</style></head><body>'+fs.readFileSync('index.html','utf8')+'</body></html>');
await p.goto('http://localhost:8784/'); await p.waitForSelector('#pick-pinkluna'); await p.click('#pick-pinkluna'); await p.waitForTimeout(400);
const dmgTest=()=>p.evaluate(()=>{ const e=ent('thug',P.x+300,P.y,true); e.hp=e.max=500; ents.push(e); e.inv=0; hurt(e,10,false,1,'punch'); const d=500-e.hp; ents=ents.filter(x=>x!==e); return d });
console.log('start', await p.evaluate(()=>[JSON.stringify(POW),P.max]), 'dmg10->', await dmgTest());
for(const boss of ['paul','babavoss','anne']){
  const wi=await p.evaluate(w=>WAVES.findIndex(x=>x.boss===w),boss);
  await p.evaluate(wi=>{ ents=ents.filter(e=>!e.enemy); wave=wi; lock=null; cam=WAVES[wi].at-150; P.x=WAVES[wi].at+90; P.state='idle'; P.inv=9999; goT=5000 },wi);
  for(let i=0;i<40;i++){ await p.waitForTimeout(100); if(await p.evaluate(()=>!!ents.find(e=>e.boss))) break }
  await p.evaluate(()=>{ const B=ents.find(e=>e.boss); B.inv=0; B.state='idle'; hurt(B,99999,true,1,'kick') });
  await p.waitForTimeout(600); if(boss==='babavoss') await p.locator('#cv').screenshot({path:'cc_power.png'});
  console.log('after',boss, await p.evaluate(()=>[JSON.stringify(POW),P.max,Math.round(P.hp),powKind]), 'dmg10->', await dmgTest());
  await p.waitForTimeout(2600);
}
// regen: 1 stack -> 0.5 HP/s
const r=await p.evaluate(()=>{ P.hp=50; return P.hp }); await p.waitForTimeout(4000); console.log('regen 4s', r,'->', await p.evaluate(()=>P.hp.toFixed(1)), 'state', await p.evaluate(()=>P.state));
// joiner and new game reset
console.log('new game', await p.evaluate(()=>{ startGame('wade'); return [JSON.stringify(POW),P.max] }));
console.log('errors',JSON.stringify(errs)); await b.close(); srv.close() })();
