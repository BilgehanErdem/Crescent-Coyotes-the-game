const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));
const srv=http.createServer((q,r)=>{let f=q.url==='/'?'/page.html':decodeURIComponent(q.url.split('?')[0]);const fp=path.join(process.cwd(),f);
 if(!fs.existsSync(fp)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':f.endsWith('.png')?'image/png':f.endsWith('.mp3')?'audio/mpeg':'text/html; charset=utf-8'});r.end(fs.readFileSync(fp))}).listen(8776);
fs.writeFileSync('page.html','<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none!important}body{margin:0}</style></head><body>'+fs.readFileSync('index.html','utf8')+'</body></html>');
await p.goto('http://localhost:8776/'); await p.waitForSelector('#pick-wade'); await p.waitForTimeout(400);
await p.screenshot({path:'cc_select.png'});
await p.click('#pick-wade'); await p.waitForTimeout(400);
await p.evaluate(()=>{ P.max=P.hp=5000 });
for(const cx of [0,560,900,1180,1420,2100]){ await p.evaluate(c=>{ ents=ents.filter(e=>!e.enemy); cam=c; P.x=c+150; lock=c; },cx); await p.waitForTimeout(150); await p.locator('#cv').screenshot({path:'cc_bg_'+cx+'.png'}) }
// Wade's takedown through a line of thugs
await p.evaluate(()=>{ cam=0; lock=0; P.sp=1; P.x=100; P.y=180; P.face=1; P.state='idle'; const a=ent('thug',150,180,true), c=ent('thug',190,182,true); for(const e of [a,c]){ e.hp=e.max=60; e.cool=5000 } ents.push(a,c) });
await p.keyboard.press('l'); await p.waitForTimeout(250); await p.locator('#cv').screenshot({path:'cc_wade_sp.png'});
await p.waitForTimeout(300);
console.log('wade', await p.evaluate(()=>[Math.round(P.x), ents.filter(e=>e.enemy).map(e=>e.state+':'+e.hp)]));
for(const want of ['paul','babavoss','anne']){
  const wi=await p.evaluate(w=>WAVES.findIndex(x=>x.boss===w),want);
  await p.evaluate(wi=>{ ents=ents.filter(e=>!e.enemy); wave=wi; lock=null; cam=WAVES[wi].at-150; P.x=WAVES[wi].at+90; P.state='idle'; P.hp=5000; goT=5000 },wi);
  for(let i=0;i<30;i++){ await p.waitForTimeout(100); if(await p.evaluate(()=>!!ents.find(e=>e.boss))) break }
  await p.waitForTimeout(1200);
  const info=await p.evaluate(()=>{ const B=ents.find(e=>e.boss); return B && [B.char,B.hp,B.resist,BOSS[B.char].title, mode] }); console.log('boss',JSON.stringify(info));
  await p.evaluate(()=>{ const B=ents.find(e=>e.boss); B.x=P.x+40; B.y=P.y; B.spT=0; B.state='idle'; P.inv=0; P.state='idle'; P.hp=5000 });
  let shot=false, seen=[];
  for(let i=0;i<30;i++){ await p.waitForTimeout(80); const s=await p.evaluate(()=>{ const B=ents.find(e=>e.boss); return [B.state,B.anim,B.f,P.hp,P.grounded||0] }); seen.push(s);
    if(!shot && s[0]==='special' && s[2]>=(want==='paul'?3:4)){ shot=true; await p.waitForTimeout(60); await p.locator('#cv').screenshot({path:'cc_'+want+'.png'}) } }
  const hp=seen.map(s=>s[3]); console.log(want,'special seen',seen.some(s=>s[0]==='special'),'player hp',hp[0],'->',Math.min(...hp),'grounded max',Math.round(Math.max(...seen.map(s=>s[4]))));
  if(want==='anne'){ await p.evaluate(()=>{ P.grounded=3000; P.state='idle' }); for(let i=0;i<10;i++){ await p.keyboard.press('j'); await p.waitForTimeout(30) }
    console.log('after mash', await p.evaluate(()=>Math.round(P.grounded))) }
  console.log('10 dmg ->', await p.evaluate(()=>{ const B=ents.find(e=>e.boss); const h=B.hp; B.inv=0; B.state='idle'; hurt(B,10,false,1,'punch'); return [h-B.hp,B.state] }));
  await p.evaluate(()=>{ const B=ents.find(e=>e.boss); B.inv=0; B.state='idle'; hurt(B,99999,true,1,'kick') });
  await p.waitForTimeout(2600);
  console.log('after boss', await p.evaluate(()=>[wave, WAVES[wave]&&(WAVES[wave].boss||WAVES[wave].foes.join('+')), ents.filter(e=>e.enemy).length, lock!==null]));
}
await p.evaluate(()=>{ ents=ents.filter(e=>!e.enemy); wave=WAVES.length; lock=0 }); await p.waitForTimeout(800);
console.log('end', await p.evaluate(()=>[document.getElementById('over').hidden, document.getElementById('overText').textContent]));
console.log('errors',JSON.stringify(errs)); await b.close(); srv.close() })();
