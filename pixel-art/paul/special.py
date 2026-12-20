# Paul's special: claws crossed, then a lunging double slash ("SNIKT!")
import os, math
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"build.py")).read().split("\n")
cut=next(i for i,l in enumerate(src) if l.startswith("GROUND=89"))
exec("\n".join(src[:cut+1]))
CLAWS=True
FRONT=True; BX=8
s=Sprite(112,96)
def slash(cx,cy,r,a0,a1,c="#ffffff",c2="#9ad8ff"):
    for k in range(3):
        for t in range(0,41):
            a=math.radians(a0+(a1-a0)*t/40); rr=r-k*2
            s.px(round(cx+rr*math.cos(a)),round(cy+rr*math.sin(a)),c if k==0 else c2)
seq=[(dict(lean=-3,near=(-10,14),far=(14,16),arm_n=(55,140),arm_f=(75,95),far_front=True),160),   # claws crossed
     (dict(lean=-3,near=(-10,14),far=(14,16),arm_n=(55,142),arm_f=(75,97),far_front=True,breath=1),140),
     (dict(lean=8,near=(-26,0),far=(26,20),arm_n=(-10,100),arm_f=(110,-20),far_front=True),60),
     (dict(lean=9,near=(-26,0),far=(26,20),arm_n=(-10,100),arm_f=(60,10),far_front=True),120),
     (dict(lean=9,near=(-26,0),far=(26,20),arm_n=(110,-20),arm_f=(30,60),reach=10),60),
     (dict(lean=9,near=(-26,0),far=(26,20),arm_n=(55,10),arm_f=(30,60),reach=14),140),
     (dict(lean=2,near=(-16,4),far=(17,12),arm_n=(20,95),arm_f=(30,100),far_front=True),180)]
for i,(kw,ms) in enumerate(seq):
    if i: s.add_frame(copy=False)
    pose(**kw); s.set_duration(ms)
    if i==3: slash(BX+62,46,24,-70,60)
    if i==5: slash(BX+66,48,26,70,-60); slash(BX+62,46,20,-70,60,"#c8eaff","#5a9ad0")
export("special",s,32+BX,False)
print(ANIMS["special"])
from PIL import Image
im=Image.new("RGBA",(112*7,96),(58,64,92,255))
for i in range(7): im.alpha_composite(s.composite(i+1),(i*112,0))
im.resize((im.width*2,im.height*2),Image.NEAREST).save("special_check.png")
