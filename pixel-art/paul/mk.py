# Paul: built from the thug rig. Wolverine hair, mutton chops, tattoo sleeves, grey tank top, claws.
import os, re
src = open("../thug/build.py").read()
PAL = '''SKIN="#e0a888"; SKIN_S="#b87e62"
TANK="#a4a6aa"; TANK_S="#7c7e84"; TANK_H="#c4c6ca"
SLV=SKIN; SLV_S=SKIN_S; BODY=SKIN; BODY_S=SKIN_S
JN="#3c4a68"; JN_S="#2a344c"; JN_H="#566890"
SH="#4a3424"; SH_H="#7a5a40"; OUT="#120e18"
HAIR="#4a3326"; HAIR_S="#2e2019"; GRAY="#9a948c"; CHOP="#4e3a2c"; CHOP_H="#8a8076"
EYE="#1a1418"; IRIS="#4a7ad0"; INK="#2e2e3a"; INK2="#5a5a6a"; WASH="#9a96a0"; STUB="#c09078"; CHOP_M="#6a4c38"; CLAW="#d4d8e2"; CLAW_H="#ffffff"; CLAW_S="#8a90a0"
CLAWS=True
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
    along(sx,sy+3,ex,ey,lambda i,o,L: ink if (i+abs(o)*2)%6<2 else (ink2 if (i+abs(o)*2)%6==2 else None),3)
    # forearm: a dagger with thorns
    along(ex,ey,wx,wy,lambda i,o,L: ink if (o==0 and 1<=i<=L-1) or (i==2 and abs(o)<=2) or (i%3==0 and abs(o)==2) else None,3)
    if not dark:                               # skull on the shoulder
        X,Y=round(sx),round(sy+1)
        for dx,dy in ((-1,-2),(0,-2),(1,-2),(-2,-1),(-1,-1),(0,-1),(1,-1),(2,-1),(-2,0),(0,0),(2,0),(-1,1),(0,1),(1,1),(-1,2),(1,2)): P_(X+dx,Y+dy,WASH)
        for dx,dy in ((-1,0),(1,0),(0,2)): P_(X+dx,Y+dy,ink)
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
    P([(29,23),(37,23),(46,27),(49,32),(47,44),(44,53),(22,53),(19,44),(17,32),(20,27)],SKIN)   # bare, V-shaped torso
    P([(17,32),(20,30),(22,44),(22,53),(19,44)],SKIN_S)                                         # lats in shadow
    P([(49,32),(47,44),(45,50),(46,38)],SKIN_S)
    s.line(20+ox,28+oy,26+ox,25+oy,SKIN_S); s.line(46+ox,28+oy,40+ox,25+oy,SKIN_S)                # traps
    # pecs: heavy lower edge, split in the middle
    s.line(23+ox,36+oy,32+ox,38+oy,SKIN_S); s.line(34+ox,38+oy,43+ox,36+oy,SKIN_S); s.line(33+ox,30+oy,33+ox,38+oy,SKIN_S)
    s.line(24+ox,37+oy,32+ox,39+oy,"#a06a52"); s.line(34+ox,39+oy,42+ox,37+oy,"#a06a52")
    R(26,31,30,33,"#f0bca0"); R(36,31,40,33,"#f0bca0")                                           # light on the chest
    # six-pack and obliques
    for y in (41,45,49): R(29,y,32,y+2,"#eab496"); R(34,y,37,y+2,"#eab496"); s.line(29+ox,y+3+oy,37+ox,y+3+oy,SKIN_S)
    s.line(33+ox,40+oy,33+ox,52+oy,SKIN_S); s.line(26+ox,41+oy,28+ox,51+oy,SKIN_S); s.line(40+ox,41+oy,38+ox,51+oy,SKIN_S)
    # chest hair down the middle
    for x,y in ((31,30),(33,31),(35,30),(32,32),(34,33),(33,34),(31,34),(35,35),(33,36),(32,37),(34,37),(33,43),(33,47),(33,51)): px(x,y,CHOP)
    # body ink: thorny tribal up both sides
    for x,y in ((21,33),(22,35),(21,37),(23,38),(22,40),(20,35),(24,36),(22,42),(23,44),(21,46)): px(x,y,INK)
    for x,y in ((44,32),(45,34),(43,35),(46,36),(44,38),(45,40),(43,41),(44,43)): px(x,y,INK)
    for x,y in ((23,34),(21,39),(45,37),(44,33)): px(x,y,INK2)
    pts([(27,25),(26,26),(28,26),(25,27)],INK)
    R(22,53,44,55,"#2a2a30"); R(31,53,34,55,"#b8a050")'''
src = re.sub(r'def torso\(\):.*?\n\ndef head', TORSO+'\n\ndef head', src, flags=re.S)

HEAD = '''def head():
    R(30,21,37,26,SKIN_S)                                                # thick neck
    s.ellipse(26+ox,9+oy,39+ox,25+oy,SKIN); R(33,20,39,24,SKIN); px(39,20,SKIN)   # square jaw
    R(25,14,27,19,SKIN_S); pts([(26,16),(26,17)],SKIN)                     # ear
    # stubble on chin and upper lip
    pts([(35,24),(37,24),(36,23),(38,23),(39,22),(35,20),(37,20)],STUB)
    # heavy brows pulled down into a scowl, squinting blue eyes
    R(29,13,32,13,HAIR_S); pts([(32,14),(33,14)],HAIR_S); R(36,14,39,13,HAIR_S); px(35,14,HAIR_S)
    pts([(30,15),(31,15)],EYE); px(32,15,IRIS); px(36,15,IRIS); px(37,15,EYE); px(38,15,EYE)
    pts([(30,16),(31,16),(32,16),(36,16),(37,16)],SKIN_S)
    px(34,15,SKIN_S); R(34,16,34,18,SKIN_S); px(35,19,SKIN_S); px(36,19,"#7a4a3c"); px(37,18,"#f0c0a0")   # nose
    R(34,21,38,22,"#4a1e1a"); R(35,21,37,21,"#e8e0d4"); px(33,22,"#5a2a24"); px(39,22,"#5a2a24")      # snarl, teeth showing
    px(32,18,SKIN_S); px(32,19,SKIN_S)                                                                  # cheekbone
    # mutton chops: start narrow in front of the ear, widen down the cheek, flare out past the jaw, point at the mouth
    P([(28,12),(30,12),(31,16),(33,20),(33,22),(30,24),(27,24),(24,24),(26,21),(27,18),(27,15)],CHOP)
    P([(29,14),(30,17),(31,20),(29,22),(28,18)],CHOP_M)
    pts([(24,24),(25,24),(25,23),(26,22)],GRAY); pts([(29,23),(31,22)],CHOP_M)
    P([(39,18),(40,20),(41,23),(39,24),(38,22)],CHOP); px(40,23,GRAY)                                   # far chop
    # hair: dark core swept up and back into two big points, grey at the temples
    P([(24,16),(23,11),(22,6),(19,0),(27,3),(31,2),(35,2),(39,3),(45,-1),(43,6),(41,11),(39,11),(36,9),(32,10),(29,11),(27,12),(27,15)],HAIR)
    P([(22,8),(20,1),(26,4)],HAIR_S); P([(41,8),(44,0),(39,4)],HAIR_S)
    pts([(27,6),(30,5),(34,5),(37,6),(31,8),(35,8)],HAIR_S)
    pts([(27,11),(28,11),(26,12),(25,13),(39,10),(40,10)],GRAY)
    pts([(20,1),(21,2),(44,0),(43,1)],GRAY)'''
src = re.sub(r'def head\(\):.*?\n\ndef spark_at', HEAD+'\n\ndef spark_at', src, flags=re.S)
src = src.replace('"thug"','"paul"').replace("thug_","paul_").replace('"..", "lib"','"..", "lib"')
open("build.py","w").write(src)
