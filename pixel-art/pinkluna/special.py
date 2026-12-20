# PinkLuna's special: deep breath, then she yells "I DON'T CAREEE!" with fists down and back
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"build.py")).read().split("\n")
cut=next(i for i,l in enumerate(src) if l.startswith("GROUND=89"))
exec("\n".join(src[:cut+1]))
FRONT=False; BX=8
s=Sprite(80,96); sp=s
seq=[(False,dict(lean=-3,head_dx=-1,near=(-6,4),far=(8,6),arm_n=(-160,30),arm_f=(160,-30),breath=-1),150),
     (True, dict(lean=3,head_dx=1,near=(-12,2),far=(14,4),arm_n=(-35,5),arm_f=(-30,5)),110),
     (True, dict(lean=3,head_dx=2,near=(-12,2),far=(14,4),arm_n=(-38,5),arm_f=(-33,5)),110),
     (True, dict(lean=3,head_dx=1,near=(-12,2),far=(14,4),arm_n=(-35,5),arm_f=(-30,5)),110),
     (True, dict(lean=3,head_dx=2,near=(-12,2),far=(14,4),arm_n=(-38,5),arm_f=(-33,5)),320),
     (False,dict(lean=0,near=(-8,4),far=(10,6),arm_n=(10,40),arm_f=(15,40)),160)]
for i,(y,kw,ms) in enumerate(seq):
    if i: s.add_frame(copy=False)
    YELL=y; pose(**kw); s.set_duration(ms)
export("special",s,40,False)
print(ANIMS["special"])
from PIL import Image
im=Image.new("RGBA",(80*6,96),(58,64,92,255))
for i in range(6): im.alpha_composite(s.composite(i+1),(i*80,0))
im.resize((im.width*3,im.height*3),Image.NEAREST).save("special_check.png")
