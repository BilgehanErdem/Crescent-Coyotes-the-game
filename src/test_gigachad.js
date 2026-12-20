const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));
const srv=http.createServer((q,r)=>{let f=q.url==='/'?'/page.html':decodeURIComponent(q.url.split('?')[0]);const fp=path.join(process.cwd(),f);
 if(!fs.existsSync(fp)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':f.endsWith('.png')?'image/png':f.endsWith('.mp3')?'audio/mpeg':'text/html; charset=utf-8'});r.end(fs.readFileSync(fp))}).listen(8785);
fs.writeFileSync('page.html','<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none!important}body{margin:0}</style></head><body>'+fs.readFileSync('index.html','utf8')+'</body></html>');
await p.goto('http://localhost:8785/'); await p.waitForSelector('#pick-wade'); await p.click('#pick-wade'); await p.waitForTimeout(400);
for(const air of [false,true]){
  const r=await p.evaluate(([air])=>{ running=false; cancelAnimationFrame(raf);
    ents=ents.filter(e=>!e.enemy); lock=cam; P.hp=P.max=100; P.inv=0; P.state='idle'; setAnim(P,'idle'); P.z=0;
    const B=ent('babavoss',P.x+60,P.y,true); const S=BOSS.babavoss; B.boss=true; B.sc=S.sc; B.hp=B.max=500; B.dmg=S.dmg; B.spd=S.spd; B.cool=1e9; B.spT=1e9; B.resist=S.resist; ents.push(B);
    bossSpecial(B); let hit=null;
    for(let t=0;t<3000;t+=16.67){ if(air && t<900){ P.state='jump'; P.z=30; P.vz=0; P.jt=100 } update(16.67); if(P.hp<100 && hit===null) hit={hp:P.hp,state:P.state} } hit.after=[P.state,Math.round(P.z)];
    running=true; last=performance.now(); raf=requestAnimationFrame(loop); return hit },[air]);
  console.log(air?'jumping ':'on ground', JSON.stringify(r));
}
console.log('version', await p.evaluate(()=>[VERSION,$('ver').textContent]));
console.log('errors',JSON.stringify(errs)); await b.close(); srv.close() })();
