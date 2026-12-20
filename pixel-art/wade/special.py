# Wade's special: level change, then a diving double-leg takedown ("TAKEDOWN!")
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"build.py")).read().split("\n")
cut=next(i for i,l in enumerate(src) if l.startswith("GROUND=89"))
exec("\n".join(src[:cut+1]))
FRONT=True; BX=8
s=Sprite(96,96)
SHOOT=dict(lean=14,head_dx=3,near=(-50,-10),far=(40,85),arm_n=(80,10),arm_f=(85,5),far_front=True)
seq=[(dict(lean=2,near=(30,60),far=(35,65),arm_n=(40,60),arm_f=(50,55),far_front=True),140),   # level change
     (dict(SHOOT),70),
     (dict(SHOOT,lean=16,breath=2),220),
     (dict(SHOOT,lean=16,breath=2,spark="fist"),120),
     (dict(lean=4,near=(-14,6),far=(16,10),arm_n=(25,95),arm_f=(35,110),far_front=True),200)]
for i,(kw,ms) in enumerate(seq):
    if i: s.add_frame(copy=False)
    pose(**kw); s.set_duration(ms)
    if i in (1,2):                                  # speed lines behind him
        for y in (50,60,70,80): s.line(2,y,14+(y%20),y,"#9ad0ff")
export("special",s,32+BX,False)
print(ANIMS["special"])
from PIL import Image
im=Image.new("RGBA",(96*5,96),(58,64,92,255))
for i in range(5): im.alpha_composite(s.composite(i+1),(i*96,0))
im.resize((im.width*3,im.height*3),Image.NEAREST).save("special_check.png")
