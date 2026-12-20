import sys, json
from PIL import Image, ImageDraw
name=sys.argv[1]
m=json.load(open(f'{name}/{name}_manifest.json'))['animations']
SC=3; BG=(58,64,92,255); rows=list(m.items())
W=max(v['frame_w']*v['frames'] for _,v in rows)*SC+150; H=(96*SC+26)*len(rows)+10
out=Image.new('RGBA',(W,H),BG); d=ImageDraw.Draw(out)
y=6
for k,v in rows:
    im=Image.open(f"{name}/{v['file']}")
    d.text((8,y+96*SC//2),k,fill=(255,224,102,255))
    for i in range(v['frames']):
        f=im.crop((i*v['frame_w'],0,(i+1)*v['frame_w'],96)).resize((v['frame_w']*SC,96*SC),Image.NEAREST)
        x=150+i*v['frame_w']*SC
        d.rectangle([x,y,x+v['frame_w']*SC-2,y+96*SC+18],outline=(84,92,128,255))
        out.alpha_composite(f,(x,y))
        d.text((x+6,y+96*SC+3),f"{k} {i+1}   {v['durations_ms'][i]} ms",fill=(220,224,240,255))
    y+=96*SC+26
out.convert('RGB').save(f'{name}_frames_numbered.png'); print(out.size)
