const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{ if(m.type()==='error') errs.push('console: '+m.text()) });
const srv=http.createServer((q,r)=>{let f=q.url==='/'?'/page.html':decodeURIComponent(q.url.split('?')[0]);const fp=path.join(process.cwd(),f);
 if(!fs.existsSync(fp)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':f.endsWith('.png')?'image/png':f.endsWith('.mp3')?'audio/mpeg':'text/html; charset=utf-8'});r.end(fs.readFileSync(fp))}).listen(8780);
fs.writeFileSync('page.html','<!doctype html><html><head><meta charset="utf-8"><style>[hidden]{display:none!important}body{margin:0}</style></head><body>'+fs.readFileSync('index.html','utf8')+'</body></html>');
await p.goto('http://localhost:8780/'); await p.waitForSelector('#pick-wade');
const st=()=>p.evaluate(()=>({run:running,goT:Math.round(goT),st:P.state,anim:P.anim,f:P.f,x:Math.round(P.x),foes:ents.filter(e=>e.enemy).map(e=>e.state+':'+e.hp).join(' ')}));
const fails=[];
for(const c of ['sharkboy','produck','pinkluna','wade']){
  await p.evaluate(()=>showSelect()); await p.waitForTimeout(200); await p.click('#pick-'+c); await p.waitForTimeout(400);
  const setup=()=>p.evaluate(()=>{ P.max=P.hp=500; P.inv=0; P.state='idle'; setAnim(P,'idle'); P.x=cam+120; P.y=180; P.face=1; P.z=0;
    ents=ents.filter(e=>!e.enemy); lock=cam; for(const [dx,dy] of [[40,0],[90,4],[150,-4]]){ const e=ent('thug',P.x+dx,P.y+dy,true); e.hp=e.max=500; e.cool=99999; e.dmg=0; ents.push(e) } });
  const moves=[['punch x4',['j','j','j','j']],['kick x4',['k','k','k','k']],['jump',[' ']],['jump fwd',['d+ ']],['jump back',['a+ ']],['walk',['walk']],['special',['l']],['special again',['l']]];
  for(const [name,keys] of moves){
    await setup(); if(name.startsWith('special')) await p.evaluate(()=>{ P.sp=1 });
    const g0=(await st()).goT;
    for(const k of keys){
      if(k==='walk'){ await p.keyboard.down('d'); await p.waitForTimeout(400); await p.keyboard.up('d'); continue }
      if(k.includes('+')){ const [d,j]=k.split('+'); await p.keyboard.down(d); await p.keyboard.press(j); await p.waitForTimeout(150); await p.keyboard.up(d); continue }
      await p.keyboard.press(k); await p.waitForTimeout(140) }
    let s; for(let i=0;i<40;i++){ await p.waitForTimeout(100); s=await st(); if(s.st==='idle') break }
    const ok=s.run && s.goT>g0 && s.st==='idle';
    if(!ok) fails.push(c+' '+name+' '+JSON.stringify(s));
    console.log((ok?'ok  ':'FAIL')+' '+c.padEnd(9)+name.padEnd(14)+' state='+s.st+' foes: '+s.foes);
    if(name==='special'){ await p.keyboard.press('j'); await p.waitForTimeout(500); const s2=await st(); if(s2.st!=='idle'&&s2.st!=='attack') fails.push(c+' after special cannot attack '+JSON.stringify(s2)) }
  }
}
console.log('FAILS',JSON.stringify(fails,null,1)); console.log('errors',JSON.stringify(errs)); await b.close(); srv.close() })();
