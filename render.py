# -*- coding: utf-8 -*-
"""Aesthetic candidate v2: 15-story asymmetric front page (1 + 2 + 3 + 3 + 6).

Same 15 verified 6 Dec 2026 stories as the shipped entry, re-laid as a real
newspaper front page: 12-col grid, 24 px margins, hairline rules instead of
rounded cards, a smaller masthead date, a filled lead illustration, tinted spot
panels, a "where it happened" map with numbered pins, and CLAIM / REPORTED /
CONFIRMED / OFFICIAL / SCHEDULED status tags.  No facts change.  For judging
only; entry.png is untouched.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
from icons import draw_icon

W=H=1024; HERE=os.path.dirname(os.path.abspath(__file__))
BG=(247,244,235); INK=(23,23,22); MUTED=(92,88,80); RED=(179,38,30)
RULE=(198,193,181); HAIR=(214,209,197); PAPER=(252,251,246)
CAT={"conflict":(168,52,40),"security":(43,60,104),"disaster":(166,78,36),
     "politics":(44,88,140),"election":(124,62,118),"climate":(44,122,88),
     "tech":(16,104,112),"world":(92,90,96),"sport":(38,116,116),
     "economy":(170,116,26),"energy":(150,92,30)}

def tint(c,a=0.16): return tuple(int(v*a+247*(1-a)) for v in c)
def vf(s,v):
    f=ImageFont.truetype(os.path.join(HERE,"fonts","IBMPlexSans-VF.ttf"),s); f.set_variation_by_name(v); return f
def serif(s): return ImageFont.truetype(os.path.join(HERE,"fonts","IBMPlexSerif-Bold.ttf"),s)
REG=lambda s:vf(s,"Regular"); MED=lambda s:vf(s,"Medium"); SEMI=lambda s:vf(s,"SemiBold"); BOLD=lambda s:vf(s,"Bold")

def trk(d,xy,t,f,fill,sp=2):
    x,y=xy
    for ch in t:
        d.text((x,y),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+sp

def wrap(d,t,f,mw):
    out,cur=[],""
    for w in t.split():
        q=w if not cur else cur+" "+w
        if d.textlength(q,font=f)<=mw: cur=q
        else:
            if cur: out.append(cur)
            cur=w
    if cur: out.append(cur)
    return out

def fit(d,t,f,mw,ml):
    L=wrap(d,t,f,mw)
    if len(L)<=ml: return L
    k=L[:ml]
    while d.textlength(k[-1]+"\u2026",font=f)>mw and " " in k[-1]: k[-1]=k[-1].rsplit(" ",1)[0]
    k[-1]+="\u2026"; return k

def lines(d,xy,L,f,fill,lh):
    x,y=xy
    for ln in L: d.text((x,y),ln,font=f,fill=fill); y+=lh
    return y

def status_tag(d,x,y,txt,col):
    f=BOLD(10); w=d.textlength(txt,font=f)+10
    d.rectangle([x,y,x+w,y+14],outline=col,width=1); d.text((x+5,y+2),txt,font=f,fill=col)

# ---------------- content (same 15 facts as entry A) ----------------
LEAD=dict(n=1,region="MIDDLE EAST",place="HORMUZ",cat="conflict",icon="tanker",
  headline="Five oil tankers ablaze in the Strait of Hormuz",
  deck="IRGC says the tankers burned after blasts; oil traffic is far below pre-war levels.",
  status="CLAIM",src="Al Jazeera \u00b7 Times of India")
SEC=[dict(n=2,region="ASIA",place="CHINA",cat="security",icon="satellite",
   headline="US calls China\u2019s space-weapon test \u2018brazen\u2019",
   deck="A satellite fired at a missile, a US admiral says.",status="OFFICIAL",src="Japan Times"),
  dict(n=3,region="EUROPE",place="AZORES",cat="disaster",icon="flood",
   headline="Floods sweep cars through Azores streets",
   deck="Torrential rain swamps S\u00e3o Miguel; five hurt, dozens homeless.",status="CONFIRMED",src="Al Jazeera")]
FEAT=[dict(n=4,region="AMERICAS",place="VENEZUELA",cat="politics",icon="car",
   headline="Machado convoy stoned in Venezuela",
   deck="Chavistas attack her pilgrimage cars; nobody hurt.",status="REPORTED"),
 dict(n=5,region="AFRICA",place="THE GAMBIA",cat="election",icon="marbles",
   headline="Gambia votes with marbles; result due",
   deck="Adama Barrow seeks a third term; polls put him ahead.",status="SCHEDULED"),
 dict(n=6,region="ASIA",place="INDIA",cat="politics",icon="quota",
   headline="India: seven states ratify women\u2019s quota",
   deck="Nears the 14-state bar for 33% of legislature seats.",status="SCHEDULED")]
SECOND=[dict(n=7,region="AFRICA",place="NIGERIA",cat="conflict",icon="warning",
   headline="Nigeria: 30+ killed in Plateau attacks",
   deck="Armed men burn villages, a youth group says.",status="REPORTED"),
 dict(n=8,region="OCEANIA",place="AUSTRALIA",cat="climate",icon="heat",
   headline="Australia bakes above 40\u00b0C",
   deck="Sydney's first big heatwave; fire bans across NSW.",status="REPORTED"),
 dict(n=9,region="WORLD",place="TECHNOLOGY",cat="tech",icon="lock",
   headline="AI models find internet encryption flaws",
   deck="OpenAI, Anthropic say unreleased models found old flaws.",status="CONFIRMED")]
BRIEFS=[
 dict(n=10,region="MIDDLE EAST",text="F1: Hadjar takes first pole for Abu Dhabi finale",status="SCHEDULED",geo=(24.5,54.4)),
 dict(n=11,region="AMERICAS",text="Pentagon puts $58.3bn price tag on munitions gap",status="REPORTED",geo=(38.9,-77.1)),
 dict(n=12,region="AMERICAS",text="Georgia beats Texas 34-17 for third straight SEC title",status="CONFIRMED",geo=(33.0,-83.0)),
 dict(n=13,region="WORLD",text="UN: 75 states urge human control of AI weapons",status="CONFIRMED",geo=None),
 dict(n=14,region="MIDDLE EAST",text="Beirut: Hezbollah backers block roads for a fifth day",status="REPORTED",geo=(33.9,35.5)),
 dict(n=15,region="AMERICAS",text="Modi heads to Ottawa as India\u2013Canada trade deal nears",status="SCHEDULED",geo=(45.4,-75.7)),
]
GEO={1:(26.6,56.5),2:(35.0,105.0),3:(37.8,-25.7),4:(8.0,-66.0),5:(13.4,-15.3),
     6:(20.0,77.0),7:(9.2,9.5),8:(-25.0,133.0)}
for b in BRIEFS:
    if b.get("geo"): GEO[b["n"]]=b["geo"]

SOURCES="Sources: Al Jazeera \u00b7 AP \u00b7 Reuters \u00b7 BBC \u00b7 Times of India \u00b7 CNA \u00b7 ABC \u00b7 AFP"

def hero_illustration(d,x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(240,231,214))          # sky
    d.ellipse([x+w*0.05,y+h*0.08,x+w*0.05+40,y+h*0.08+40],fill=(232,196,150))  # sun
    d.rectangle([x,y+h*0.60,x+w,y+h],fill=(146,156,148))   # sea
    d.rectangle([x,y+h*0.60,x+w,y+h*0.60+2],fill=(120,132,124))
    ships=[(0.10,1.05),(0.40,1.35),(0.72,0.95)]
    for bx,s in ships:
        hw=96*s; hh=15*s; hy=y+h*0.60; sx=x+w*bx
        d.polygon([(sx,hy),(sx+hw,hy),(sx+hw-9*s,hy+hh),(sx+9*s,hy+hh)],fill=(58,48,42))
        d.rectangle([sx+hw*0.62,hy-11*s,sx+hw*0.82,hy],fill=(58,48,42))  # deckhouse
        for fx in (0.22,0.50):
            fxp=sx+hw*fx
            d.polygon([(fxp,hy),(fxp+6,hy-15*s),(fxp+12,hy)],fill=RED)
            # smoke
            d.ellipse([fxp+2,hy-26*s,fxp+14,hy-14*s],fill=(205,198,186))
    nf=serif(int(h*0.56)); d.text((x+12,y+2),"5",font=nf,fill=RED)

def map_panel(d,x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(238,237,228))
    for gx in range(1,6): d.line([(x+w*gx/6,y),(x+w*gx/6,y+h)],fill=(226,224,212),width=1)
    d.line([(x,y+h/2),(x+w,y+h/2)],fill=(226,224,212),width=1)
    conts=[[(-168,66),(-140,70),(-95,72),(-58,60),(-55,47),(-72,26),(-100,20),(-120,30),(-135,42)],
     [(-80,10),(-58,10),(-35,-5),(-40,-22),(-55,-35),(-72,-54),(-75,-38),(-80,-8)],
     [(-10,60),(28,70),(42,45),(16,38),(2,43),(-9,50)],
     [(-17,30),(12,35),(35,30),(42,10),(40,-16),(24,-34),(14,-20),(8,4),(-15,8)],
     [(40,70),(140,68),(150,45),(120,18),(100,4),(76,8),(60,25),(45,42)],
     [(112,-20),(130,-12),(152,-26),(145,-38),(120,-33),(113,-26)]]
    def px(lon,lat): return (x+(lon+180)/360*w, y+(90-lat)/180*h)
    for poly in conts: d.polygon([px(lo,la) for lo,la in poly],fill=(201,197,184))
    for n,(lat,lon) in GEO.items():
        cx,cy=px(lon,lat)
        d.ellipse([cx-7,cy-7,cx+7,cy+7],fill=RED)
        f=BOLD(9); s=str(n); tw=d.textlength(s,font=f)
        d.text((cx-tw/2,cy-5),s,font=f,fill=(255,255,255))

def panel_story(d,x,y,w,h,s,ih,mode):
    col=CAT[s["cat"]]
    d.rectangle([x,y,x+w,y+3],fill=col)
    # tinted illustration panel
    d.rectangle([x,y+3,x+w,y+3+ih],fill=tint(col,0.14))
    d.rounded_rectangle([x+6,y+7,x+6+ih-8,y+3+ih-4],radius=6,fill=col)
    draw_icon(d,x+6+(ih-8)*.18,y+7+(ih-12)*.18,(ih-8)*.64,s["icon"],tint(col,0.14),col)
    nf=serif(int(ih*0.62)); d.text((x+w-ih*0.7,y+2),str(s["n"]),font=nf,fill=tint(col,0.55))
    yy=y+3+ih+7
    d.text((x,yy),s["region"]+" \u00b7 "+s["place"]+" \u00b7 6 DEC",font=BOLD(10),fill=col)
    yy+=14
    hf=serif(21 if mode=="feat" else 19); hl=fit(d,s["headline"],hf,w,2)
    yy=lines(d,(x,yy),hl,hf,INK,23 if mode=="feat" else 21)
    df=REG(12); dl=fit(d,s["deck"],df,w,2 if mode=="feat" else 1)
    yy=lines(d,(x,yy+1),dl,df,MUTED,15)
    status_tag(d,x,y+h-16,s["status"],col)

def build(out):
    img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
    M=24; colw=70; gut=12
    def cx(i): return M+i*(colw+gut)
    def wd(n): return n*colw+(n-1)*gut
    right=W-M
    # header
    d.rectangle([M,26,M+wd(8),30],fill=RED)
    trk(d,(M,36),"THE WORLD IN ONE IMAGE",BOLD(17),RED,2)
    d.text((M-2,52),"6 December 2026",font=serif(62),fill=INK)
    dx=cx(8)
    d.text((dx,34),"SUNDAY",font=serif(20),fill=RED)
    d.text((dx,60),"15 STORIES \u00b7 6 CONTINENTS \u00b7 10 FIELDS",font=BOLD(10),fill=INK)
    d.text((dx,76),"ANY TIME ZONE",font=BOLD(9),fill=MUTED)
    d.rectangle([M,120,right,122],fill=HAIR)
    # hero
    hy=128; leadw=wd(8); lx=M; hh=266
    d.rectangle([lx,hy,lx+leadw,hy+4],fill=RED)
    hero_illustration(d,lx,hy+6,leadw,108)
    ky=hy+120
    d.text((lx,ky),"MIDDLE EAST \u00b7 HORMUZ \u00b7 6 DEC",font=BOLD(11),fill=CAT["conflict"])
    hf=serif(31); y2=lines(d,(lx,ky+15),["Five oil tankers ablaze","in the Strait of Hormuz"],hf,INK,32)
    df=REG(14); dl=fit(d,LEAD["deck"],df,leadw,2)
    y2=lines(d,(lx,y2+4),dl,df,MUTED,18)
    status_tag(d,lx,y2+7,LEAD["status"],CAT["conflict"])
    d.text((lx+54,y2+8),"Al Jazeera \u00b7 Times of India",font=REG(11),fill=MUTED)
    # right 2 secondary
    rx=cx(8); sw=wd(4)
    for i,s in enumerate(SEC):
        sy=hy+i*136; col=CAT[s["cat"]]
        d.rectangle([rx,sy,rx+sw,sy+3],fill=col)
        ih=42
        d.rounded_rectangle([rx+sw-ih-4,sy+9,rx+sw-4,sy+9+ih],radius=6,fill=col)
        draw_icon(d,rx+sw-ih-4+ih*.16,sy+9+ih*.16,ih*.68,s["icon"],PAPER,col)
        d.text((rx,sy+9),s["region"]+" \u00b7 "+s["place"]+" \u00b7 6 DEC",font=BOLD(10),fill=col)
        hf2=serif(19); hl2=fit(d,s["headline"],hf2,sw-ih-10,2)
        yy=lines(d,(rx,sy+25),hl2,hf2,INK,22)
        df2=REG(12); dl2=fit(d,s["deck"],df2,sw,2)
        yy=lines(d,(rx,yy+1),dl2,df2,MUTED,15)
        status_tag(d,rx,sy+118,s["status"],col)
        if i==0: d.rectangle([rx-6,hy+128,rx+sw,hy+129],fill=HAIR)
    # feature row
    fy=406; fh=176
    for i,s in enumerate(FEAT): panel_story(d,cx(i*4),fy,wd(4),fh,s,54,"feat")
    # secondary row
    sy=592; sh=146
    for i,s in enumerate(SECOND): panel_story(d,cx(i*4),sy,wd(4),sh,s,44,"sec")
    # map + briefs
    my=748; mh=200; map_w=wd(5)
    d.text((M,my),"WHERE IT HAPPENED",font=BOLD(11),fill=INK)
    map_panel(d,M,my+18,map_w,mh-18)
    bx=cx(5); bw=wd(7)
    d.text((bx,my),"ALSO ON SUNDAY 6 DECEMBER",font=BOLD(11),fill=RED)
    d.rectangle([bx,my+18,bx+bw,my+19],fill=HAIR)
    col2=bx+bw//2+8
    for i,b in enumerate(BRIEFS):
        coln=i//3; row=i%3
        x=(bx if coln==0 else col2); yy=my+26+row*56
        d.text((x,yy),"%s \u00b7 %s"%(str(b["n"]),b["region"]),font=BOLD(9),fill=CAT["politics"])
        tf=MED(13); tl=fit(d,b["text"],tf,(bw//2)-12,2)
        lines(d,(x,yy+12),tl,tf,INK,15)
    # footer
    d.rectangle([M,956,right,958],fill=RULE)
    d.text((M,964),SOURCES,font=MED(11),fill=MUTED)
    d.text((right-190,964),"6 December 2026 \u00b7 any time zone",font=MED(10),fill=(150,146,135))
    img.save(out,format="PNG",optimize=False); return img

if __name__=="__main__":
    out=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,"design","v4_aesthetic.png")
    build(out); print("wrote",out,os.path.getsize(out),"bytes")
