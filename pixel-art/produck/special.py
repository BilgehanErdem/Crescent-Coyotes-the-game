# ProDuck's special: super jump, dive, and a superhero landing (one knee down, fist on the ground)
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"build.py")).read().split("\n")
cut=next(i for i,l in enumerate(src) if l.startswith("GROUND=89"))
exec("\n".join(src[:cut+1]))
FRONT=False; BX=16
s=Sprite(96,96); sp=s
def crouch(lean): return dict(lean=lean,near=(30,70),far=(35,75),arm_n=(-30,10),arm_f=(-25,10))
HERO=dict(near=(-8,88),far=(80,92),arm_n=(-120,15),arm_f=(4,-4),far_front=True,breath=12,head_dx=3,lean=4)
seq=[(crouch(0),100),
     (dict(near=(4,0),far=(9,4),arm_n=(-150,20),arm_f=(150,10),air=True),70),
     (dict(near=(55,95),far=(65,100),arm_n=(30,80),arm_f=(60,60),air=True),180),
     (dict(near=(-20,10),far=(30,40),arm_n=(-150,10),arm_f=(160,10),air=True),90),      # diving down, arms up
     (HERO,300),
     (dict(HERO,head_dx=2,breath=11),500)]
for i,(kw,ms) in enumerate(seq):
    if i: s.add_frame(copy=False)
    pose(**kw); s.set_duration(ms)
    if i>=4:   # cracks in the road under the fist and knee
        for x,y in ((BX+44,90),(BX+40,91),(BX+48,91),(BX+36,92),(BX+52,92),(BX+20,91),(BX+16,92)): s.px(x,y,"#2a2937")
export("special",s,32+BX,False)
print(ANIMS["special"])
from PIL import Image
im=Image.new("RGBA",(96*6,96),(58,64,92,255))
for i in range(6): im.alpha_composite(s.composite(i+1),(i*96,0))
im.resize((im.width*3,im.height*3),Image.NEAREST).save("special_check.png")
