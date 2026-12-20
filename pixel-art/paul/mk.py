# Paul: built from the thug rig. Wolverine hair, mutton chops, tattoo sleeves, grey tank top, claws.
import os, re
src = open("../thug/build.py").read()
PAL = '''SKIN="#e6a484"; SKIN_S="#bf7a62"
TANK="#9c9ea4"; TANK_S="#74767e"; TANK_H="#bcbec4"
SLV=SKIN; SLV_S=SKIN_S; BODY=SKIN; BODY_S=SKIN_S
JN="#2c2e34"; JN_S="#1c1d22"; JN_H="#42444c"
SH="#16161a"; SH_H="#4a4a54"; OUT="#120e18"
HAIR="#4a2e22"; HAIR_S="#2a1a14"; HAIR_R="#7a4430"; HAIR_H="#9a6446"; GRAY="#a8a29a"; CHOP="#45382f"; CHOP_M="#6a5e56"; CHOP_H="#8a8076"
EYE="#1a1418"; IRIS="#4a7ad0"; INK="#34343e"; INK2="#55545f"; WASH="#9a96a0"; STUB="#b89484"
CLAW="#d4d8e2"; CLAW_H="#ffffff"; CLAW_S="#8a90a0"
CLAWS=False
L1, L2 = 15, 15
ARM_U, ARM_F = 11, 10'''
src = re.sub(r'SKIN="#d9a67e".*?ARM_U, ARM_F = 10, 9', PAL, src, flags=re.S)

ARM = """def arm(sx,sy,al,far,bend=None,front=False):
    if bend is None: bend = 14 + max(0,al)*0.7
    a=math.radians(al); b=math.radians(al+bend)
    ex,ey=sx+ARM_U*math.sin(a),sy+ARM_U*math.cos(a)
    wx,wy=ex+ARM_F*math.sin(b),ey+ARM_F*math.cos(b)
    dark = far and not front
    c = SLV_S if dark else SLV; sh = "#94604a" if dark else SKIN_S
    ink = "#22222c" if dark else INK; ink2 = "#3e3e4a" if dark else INK2
    seg(sx,sy,10,ex,ey,8,c); seg(ex,ey,8,wx,wy,7,c)
    mx,my=sx+(ex-sx)*.45,sy+(ey-sy)*.45; s.circle(round(mx),round(my),5,c,fill=True)        # biceps
    fx_,fy_=ex+(wx-ex)*.3,ey+(wy-ey)*.3; s.circle(round(fx_),round(fy_),4,c,fill=True)       # forearm muscle
    s.circle(round(ex),round(ey),3,c,fill=True); s.circle(round(sx),round(sy+1),5,c,fill=True)
    img=s._img(); W,H=img.size
    def onarm(x,y): return 0<=x<W and 0<=y<H and img.getpixel((x,y))[3]>0 and img.getpixel((x,y))[:3]==tuple(int(c[i:i+2],16) for i in (1,3,5))
    def P_(x,y,col):
        x,y=round(x),round(y)
        if onarm(x,y): s.px(x,y,col)
    def along(x0,y0,x1,y1,fn,half):
        L=max(1,int(math.hypot(x1-x0,y1-y0))); ux,uy=(x1-x0)/L,(y1-y0)/L; vx,vy=uy,-ux
        for i in range(L+1):
            for o in range(-half,half+1):
                col=fn(i,o,L)
                if col: P_(x0+ux*i+vx*o,y0+uy*i+vy*o,col)
    # shading on the back edge of the arm so it reads round, not flat
    along(sx,sy,ex,ey,lambda i,o,L: sh if o>=4 else None,6)
    along(ex,ey,wx,wy,lambda i,o,L: sh if o>=3 else None,5)
    # tattoo sleeve, upper arm: flames climbing toward the shoulder
    along(sx,sy+2,ex,ey,lambda i,o,L: (lambda v: ink if v<5 else (ink2 if v<7 else None))((i//2*37+(o+6)//2*91)%11),4)
    # forearm: a dagger with thorns
    along(ex,ey,wx,wy,lambda i,o,L: None if i>=L-1 else (lambda v: ink if v<4 else (ink2 if v<6 else None))((i//2*53+(o+6)//2*29)%11),3)
    cx,cy=round(wx+3*math.sin(b)),round(wy+3*math.cos(b))
    s.rect(cx-3,cy-3,cx+3,cy+3,SKIN_S if dark else SKIN)
    if not dark: s.rect(cx-3,cy+3,cx+3,cy+3,SKIN_S); s.px(cx+2,cy-2,SKIN_S)
    if CLAWS:                                   # three claws out of the knuckles
        ux,uy=math.sin(b),math.cos(b); vx,vy=uy,-ux
        for k in (-2,0,2):
            x0,y0=cx+3*ux+k*vx,cy+3*uy+k*vy
            s.line(round(x0),round(y0),round(x0+11*ux),round(y0+11*uy),CLAW_S if dark else CLAW)
            if not dark: s.px(round(x0+10*ux),round(y0+10*uy),CLAW_H)
    return cx,cy
"""
src = re.sub(r'def arm\(sx,sy,al,far,bend=None,front=False\):.*?return cx,cy\n', ARM, src, flags=re.S)

TORSO = '''def torso():
    P([(29,23),(37,23),(46,27),(49,32),(47,44),(44,53),(22,53),(19,44),(17,32),(20,27)],SKIN)   # traps, delts, V-shaped back
    P([(17,32),(20,30),(22,44),(22,53),(19,44)],SKIN_S); P([(49,32),(47,44),(45,50),(46,38)],SKIN_S)
    s.line(20+ox,28+oy,26+ox,25+oy,SKIN_S); s.line(46+ox,28+oy,40+ox,25+oy,SKIN_S)
    P([(25,27),(28,25),(30,33),(36,33),(38,25),(41,27),(43,40),(43,53),(23,53),(23,40)],TANK)   # grey tank top
    R(23,38,25,52,TANK_S); R(38,36,41,49,TANK_H); R(23,51,43,53,TANK_S)
    s.line(27+ox,38+oy,32+ox,39+oy,TANK_S); s.line(34+ox,39+oy,39+ox,38+oy,TANK_S)                  # pecs under the cotton
    for x,y in ((31,27),(34,27),(32,29),(35,29),(33,31),(30,29),(36,31),(33,28)): px(x,y,HAIR_S)   # chest hair
    for x,y in ((21,30),(22,32),(20,34),(22,36),(21,38),(44,30),(45,32),(43,33),(46,34)): px(x,y,INK)  # ink on the shoulders
    for x,y in ((23,31),(20,32),(45,30)): px(x,y,INK2)
    R(22,53,44,55,"#1e1e22"); R(31,53,34,55,"#8a8a90")'''
src = re.sub(r'def torso\(\):.*?\n\ndef head', TORSO+'\n\ndef head', src, flags=re.S)

HEAD = '''TRIM=int(os.environ.get("TRIM","1"))
def _near(d):   # full-length chop; the front (face-side) edge moves back toward the ear by d pixels
    return [(28,12),(30-min(d,1),12),(31-d,16),(33-d,20),(33-d,22),(30-d,24),(27,24),(24,24),(26,21),(27,18),(27,15)]
FARS=[[(39,18),(40,20),(41,23),(39,24),(38,22)],[(39,18),(40,20),(41,23),(40,24),(39,22)],[(40,19),(41,23),(40,24),(40,21)],[]]
STB=["#c49c88","#b89484","#a88a80"]

def head():
    R(30,21,37,26,SKIN_S)                                                # thick neck
    s.ellipse(26+ox,9+oy,39+ox,25+oy,SKIN); R(33,20,39,24,SKIN); px(39,20,SKIN)   # square jaw
    R(25,14,27,19,SKIN_S); pts([(26,16),(26,17)],SKIN)                     # ear
    # rough grey stubble over the lower face and under the jaw: denser toward the chin
    img=s._img(); W_,H_=img.size
    for y in range(17,27):
        for x in range(27,42):
            X,Y=x+ox,y+oy
            if not(0<=X<W_ and 0<=Y<H_) or img.getpixel((X,Y))[3]==0: continue
            if y<19: on=(x*3+y)%4==0; c=STB[0]
            elif y<25: on=(x+y)%2==0 or (x*5+y)%7==0; c=STB[1] if (x+y)%3 else STB[2]
            else: on=(x+y)%3==0; c=STB[1]
            if on: s.px(X,Y,c)
    # heavy brows pulled down into a scowl, squinting blue eyes
    R(29,13,32,13,HAIR_S); pts([(32,14),(33,14)],HAIR_S); R(36,14,39,13,HAIR_S); px(35,14,HAIR_S)
    pts([(30,15),(31,15)],EYE); px(32,15,IRIS); px(36,15,IRIS); px(37,15,EYE); px(38,15,EYE)
    pts([(30,16),(31,16),(32,16),(36,16),(37,16)],SKIN_S)
    px(34,15,SKIN_S); R(34,16,34,18,SKIN_S); px(35,19,SKIN_S); px(36,19,"#7a4a3c"); px(37,18,"#f0c0a0")   # nose
    R(34,21,38,21,"#6a2a24"); px(33,22,"#6a2a24"); px(39,22,"#6a2a24"); R(35,22,37,22,SKIN_S)        # grim frown
    px(32,18,SKIN_S)                                                                                     # cheekbone
    P(_near(TRIM),CHOP); pts([(28,15),(28,18)],CHOP_M); pts([(24,24),(25,24),(25,23),(26,22)],GRAY)
    if FARS[TRIM]: P(FARS[TRIM],CHOP)
    # hair: a big curly mop pushed up into spiky points, a grey streak from the temple back
    P([(24,16),(23,11),(21,8),(22,5),(19,2),(24,3),(25,-1),(28,2),(30,-1),(32,2),(34,0),(36,2),(39,-1),(40,3),(44,1),(42,6),(44,8),(41,11),(39,11),(36,9),(32,10),(29,11),(27,12),(27,15)],HAIR)
    pts([(26,4),(27,5),(31,3),(32,4),(37,3),(38,4),(29,7),(30,7),(34,6),(35,6),(40,6),(41,7),(24,9),(28,9),(36,9)],HAIR_R)
    pts([(26,3),(31,2),(37,2),(29,6),(34,5),(40,5)],HAIR_H)
    pts([(28,6),(33,7),(36,7),(25,7),(31,9),(38,8),(27,10),(33,9)],HAIR_S)
    pts([(25,10),(26,11),(24,12),(25,13),(26,12),(23,9),(39,10),(40,9)],GRAY); pts([(24,10),(25,11),(24,8)],"#868078")
'''
src = re.sub(r'def head\(\):.*?\n\ndef spark_at', HEAD+'\n\ndef spark_at', src, flags=re.S)
src = src.replace('"thug"','"paul"').replace("thug_","paul_").replace('"..", "lib"','"..", "lib"')
open("build.py","w").write(src)
