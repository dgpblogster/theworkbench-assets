"""2026 journey, US + Atlantic + Europe. Mercator. Holiday palette."""
import json, math, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG_TOP, BG_BOT = (4,21,16), (4,21,16)
LAND, BORDER, VIS = (21,70,52), (38,104,77), (34,136,92)
INK, MUTED, GOLD, RED = (255,248,236), (159,203,181), (245,200,92), (230,57,70)
YELLOW, YELLOW_EDGE = (198,158,46), (232,196,96)
F="C:/Windows/Fonts/"
def font(s,w="b"):
    return ImageFont.truetype(F+{"b":"segoeuib.ttf","sb":"seguisb.ttf","r":"segoeui.ttf","m":"consola.ttf"}[w],s)

# --- Mercator over the Atlantic window ---------------------------------
LON0,LON1 = -126.0, 26.0
LAT0,LAT1 =   22.0, 58.0
def merc_y(lat): return math.log(math.tan(math.pi/4 + math.radians(lat)/2))
MY0,MY1 = merc_y(LAT0), merc_y(LAT1)
TOP,BOT,SIDE = 104, 112, 40
AW,AH = W-2*SIDE, H-TOP-BOT
def px(lon,lat):
    x = SIDE + (lon-LON0)/(LON1-LON0)*AW
    y = TOP  + (MY1-merc_y(lat))/(MY1-MY0)*AH
    return (x,y)

STOPS=[("1","South Padre","TX","January",  -97.1681,26.1118,1),
       ("2","Atlanta",    "GA","February", -84.3880,33.7490,1),
       ("3","Spain",      "",  "April",     -3.7038,40.4168,0),
       ("4","Orlando",    "FL","April",    -81.3792,28.5383,1),
       ("5","Budapest",   "",  "May",       19.0402,47.4979,0),
       ("6","Las Vegas",  "NV","May",     -115.1398,36.1699,1),
       ("7","Provo",      "UT","September",-111.6585,40.2338,1),
       ("8","Nashville",  "TN","October",  -86.7816,36.1627,1)]
VIS_STATES={"Texas","Florida","Nevada","Georgia","Utah","Tennessee"}
VIS_COUNTRIES={"Spain","Hungary"}

im=Image.new("RGB",(W,H),BG_TOP); g=ImageDraw.Draw(im)
for y in range(H):
    t=y/H; g.line([(0,y),(W,y)],fill=tuple(int(a+(b-a)*t) for a,b in zip(BG_TOP,BG_BOT)))
lay=Image.new("RGBA",(W,H),(0,0,0,0)); dl=ImageDraw.Draw(lay)

def rings_of(geom):
    out=[]
    groups = geom["coordinates"] if geom["type"]=="MultiPolygon" else [geom["coordinates"]]
    for grp in groups:
        for ring in grp:
            if isinstance(ring,list) and len(ring)>2 and isinstance(ring[0],(list,tuple)) and len(ring[0])>=2:
                out.append(ring)
    return out

# countries first (gives Europe + Canada/Mexico context)
for f in json.load(open("map-src/world-110m.json",encoding="utf-8"))["features"]:
    nm=f["properties"].get("NAME") or f["properties"].get("name")
    for ring in rings_of(f["geometry"]):
        pts=[px(c[0],c[1]) for c in ring if LON0-60<c[0]<LON1+60 and LAT0-40<c[1]<LAT1+40]
        if len(pts)>2:
            dl.polygon(pts, fill=(YELLOW if nm in VIS_COUNTRIES else LAND)+(255,),
                       outline=((YELLOW_EDGE if nm in VIS_COUNTRIES else BORDER))+(255,))
# US states on top, so visited states read
for f in json.load(open("map-src/us-states.json"))["features"]:
    nm=f["properties"]["name"]
    if nm in {"Alaska","Hawaii","Puerto Rico"}: continue
    for ring in rings_of(f["geometry"]):
        pts=[px(c[0],c[1]) for c in ring]
        if len(pts)>2:
            dl.polygon(pts, fill=(VIS if nm in VIS_STATES else LAND)+(255,), outline=BORDER+(255,))
im.paste(lay,(0,0),lay)
d=ImageDraw.Draw(im,"RGBA")

def arc(a,b,lift=0.17,n=90):
    (x1,y1),(x2,y2)=a,b; dx,dy=x2-x1,y2-y1
    cx,cy=(x1+x2)/2-dy*lift,(y1+y2)/2+dx*lift
    return [((1-t)**2*x1+2*(1-t)*t*cx+t**2*x2,(1-t)**2*y1+2*(1-t)*t*cy+t**2*y2)
            for t in [i/n for i in range(n+1)]]

PTS=[px(s[4],s[5]) for s in STOPS]
for i in range(len(PTS)-1):
    seg=arc(PTS[i],PTS[i+1])
    d.line(seg,fill=RED+(70,),width=7,joint="curve")
    d.line(seg,fill=RED+(240,),width=3,joint="curve")
for (num,city,st,when,lo,la,conf),(x,y) in zip(STOPS,PTS):
    d.ellipse([x-14,y-14,x+14,y+14],fill=GOLD+(55,))
    d.ellipse([x-9,y-9,x+9,y+9],fill=GOLD,outline=(255,248,236,240),width=2)
    f=font(14,"b"); t=d.textlength(num,font=f)
    d.text((x-t/2,y-8),num,font=f,fill=(4,23,18))

d.text((46,26),"2026",font=font(52,"b"),fill=INK)
d.text((48,84),"eight stops, six states, three countries",font=font(21,"r"),fill=MUTED)

d.text((48,112),"\u25cf",font=font(14,"b"),fill=YELLOW_EDGE)
d.text((64,110),"Spain and Hungary: family, not conferences",font=font(16,"r"),fill=MUTED)
ly=H-86
d.line([(46,ly-14),(W-46,ly-14)],fill=BORDER+(200,),width=1)
CW=(W-92)/8
for i,(num,city,st,when,lo,la,conf) in enumerate(STOPS):
    x=46+i*CW
    d.text((x,ly),num,font=font(16,"b"),fill=GOLD)
    d.text((x+17,ly),f"{city}{', '+st if st else ''}",font=font(15,"sb"),fill=INK if conf else YELLOW_EDGE)
    d.text((x+17,ly+20),when,font=font(13,"m"),fill=MUTED)
d.text((46,H-32),"//",font=font(19,"m"),fill=GOLD)
d.text((72,H-32),"The Workbench",font=font(19,"m"),fill=MUTED)
d.text((W-250,H-32),"www.theworkbench.blog",font=font(17,"m"),fill=GOLD)
im.save("map-src/map-2026-atlantic.png",quality=95)
print("static saved", im.size)

# ---------------- animated version ----------------
BASE = im.copy()
# redraw base without route/markers/legend-highlight
base = Image.new("RGB",(W,H),BG_TOP); gg=ImageDraw.Draw(base)
for y in range(H):
    t=y/H; gg.line([(0,y),(W,y)],fill=tuple(int(a+(b-a)*t) for a,b in zip(BG_TOP,BG_BOT)))
base.paste(lay,(0,0),lay)
bd=ImageDraw.Draw(base,"RGBA")
bd.text((46,26),"2026",font=font(52,"b"),fill=INK)
bd.text((48,84),"eight stops, six states, three countries",font=font(21,"r"),fill=MUTED)
bd.text((48,112),"\u25cf",font=font(14,"b"),fill=YELLOW_EDGE)
bd.text((64,110),"Spain and Hungary: family, not conferences",font=font(16,"r"),fill=MUTED)
bd.line([(46,ly-14),(W-46,ly-14)],fill=BORDER+(200,),width=1)
bd.text((46,H-32),"//",font=font(19,"m"),fill=GOLD)
bd.text((72,H-32),"The Workbench",font=font(19,"m"),fill=MUTED)
bd.text((W-250,H-32),"www.theworkbench.blog",font=font(17,"m"),fill=GOLD)

ARCS=[arc(PTS[i],PTS[i+1]) for i in range(len(PTS)-1)]
frames=[]
def emit(upto, arc_i=None, arc_t=1.0, pop=1.0):
    fr=base.copy(); dd=ImageDraw.Draw(fr,"RGBA")
    for k in range(len(ARCS)):
        if k < (arc_i if arc_i is not None else upto): seg=ARCS[k]
        elif k==arc_i: seg=ARCS[k][:max(2,int(len(ARCS[k])*arc_t))]
        else: continue
        dd.line(seg,fill=RED+(70,),width=7,joint="curve")
        dd.line(seg,fill=RED+(240,),width=3,joint="curve")
    for i in range(upto+1):
        x,y=PTS[i]; r=9*(pop if i==upto else 1.0)
        dd.ellipse([x-r-5,y-r-5,x+r+5,y+r+5],fill=GOLD+(55,))
        dd.ellipse([x-r,y-r,x+r,y+r],fill=GOLD,outline=(255,248,236,240),width=2)
        if (pop if i==upto else 1.0)>0.75:
            f2=font(14,"b"); t2=dd.textlength(STOPS[i][0],font=f2)
            dd.text((x-t2/2,y-8),STOPS[i][0],font=f2,fill=(4,23,18))
    for i,(num,city,st,when,lo,la,conf) in enumerate(STOPS):
        on=i<=upto; x=46+i*CW
        dd.text((x,ly),num,font=font(16,"b"),fill=GOLD if on else (46,84,66))
        dd.text((x+17,ly),f"{city}{', '+st if st else ''}",font=font(15,"sb"),fill=(INK if conf else YELLOW_EDGE) if on else (56,94,76))
        dd.text((x+17,ly+20),when,font=font(13,"m"),fill=MUTED if on else (44,76,62))
    frames.append(fr.convert("P",palette=Image.ADAPTIVE,colors=128))

for _ in range(6): emit(0)
for k in range(len(ARCS)):
    for sdx in range(1,9): emit(k,arc_i=k,arc_t=sdx/8)
    for sdx in range(3):    emit(k+1,arc_i=k,arc_t=1.0,pop=0.6+0.2*sdx)
    emit(k+1,arc_i=k,arc_t=1.0)
for _ in range(10): emit(len(STOPS)-1)
import os
out="map-src/map-2026-atlantic.gif"
frames[0].save(out,save_all=True,append_images=frames[1:],duration=95,loop=0,optimize=True,disposal=2)
print(f"gif: {len(frames)} frames, {os.path.getsize(out)/1e6:.2f} MB, {len(frames)*0.068:.1f}s")
