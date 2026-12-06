# -*- coding: utf-8 -*-
"""Render the 6 December 2026 world-news infographic to entry.png (24 stories).

Layout: 1024x1024, ~32 px margins, 16 px column gap (~309 px columns); a masthead
naming the full date, 3 lead headlines, then a 3x7 grid of 21 briefs (no ticker),
then a sources footer.  Date 54-58 px, headlines 30 px, body 23 px on a 24 px
line, each item at most 3 lines (subject + action first, a decisive fact after).

Deterministic: fixed canvas, integer layout, bundled IBM Plex fonts, no
randomness, no network.  Run:  python3 render.py [out_path]
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont
from icons import draw_icon

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))

BG=(246,243,234); CARD=(252,251,247); INK=(24,24,23); MUTED=(88,85,78)
RULE=(203,199,187); RED=(179,38,30); SHADOW=(223,219,208)
CAT={"conflict":(168,52,40),"security":(43,60,104),"disaster":(166,78,36),
     "politics":(44,88,140),"election":(124,62,118),"climate":(44,122,88),
     "tech":(16,104,112),"world":(92,90,96),"sport":(38,116,116),
     "economy":(170,116,26),"energy":(150,92,30)}

def vf(s,v):
    f=ImageFont.truetype(os.path.join(HERE,"fonts","IBMPlexSans-VF.ttf"),s); f.set_variation_by_name(v); return f
def serif(s): return ImageFont.truetype(os.path.join(HERE,"fonts","IBMPlexSerif-Bold.ttf"),s)
SANS_REG=lambda s:vf(s,"Regular"); SANS_MED=lambda s:vf(s,"Medium")
SANS_BOLD=lambda s:vf(s,"Bold")

def trk(d,xy,t,f,fill,sp=3):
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

def globe(d,cx,cy,r,col):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=col,width=3)
    d.line([cx-r,cy,cx+r,cy],fill=col,width=2)
    d.ellipse([cx-r*.42,cy-r,cx+r*.42,cy+r],outline=col,width=2)

DATE="6 December 2026"; KICKER="THE WORLD IN ONE IMAGE"

# 3 lead stories (verified: make.fun news edition 2026-12-06)
LEADS=[
 dict(region="MIDDLE EAST",place="HORMUZ",cat="conflict",icon="tanker",
   headline="Five tankers ablaze in Hormuz",
   detail="IRGC: tankers burned; oil flow far below pre-war."),
 dict(region="ASIA",place="CHINA",cat="security",icon="satellite",
   headline="US: China space test \u2018brazen\u2019",
   detail="A satellite fired at a missile, a US admiral says."),
 dict(region="EUROPE",place="AZORES",cat="disaster",icon="flood",
   headline="Cars swept by Azores floods",
   detail="Rain swamps S\u00e3o Miguel; five hurt, dozens homeless."),
]

# 21 briefs: (region, category, sentence) -- subject+action, then a decisive fact
BODY=[
 ("AMERICAS","politics","Chavistas stone Machado\u2019s convoy; nobody hurt, she says."),
 ("AFRICA","election","Gambia votes with marbles; Barrow seeks a third term."),
 ("ASIA","politics","India: 7 states ratify women\u2019s quota; 14 needed."),
 ("OCEANIA","climate","Australia bakes above 40\u00b0C; total fire bans in NSW."),
 ("AFRICA","conflict","Nigeria: 30+ killed in Plateau attacks; state blames bandits."),
 ("WORLD","tech","OpenAI, Anthropic models find internet encryption flaws."),
 ("MIDDLE EAST","sport","F1: Hadjar takes first pole for Abu Dhabi finale."),
 ("AMERICAS","economy","Pentagon puts $58.3bn price tag on munitions gap."),
 ("AMERICAS","sport","Georgia beats Texas 34-17 for third straight SEC title."),
 ("WORLD","world","UN: 75 states urge human control of AI weapons."),
 ("MIDDLE EAST","conflict","Beirut: Hezbollah backers block roads for a fifth day."),
 ("AMERICAS","economy","Modi heads to Ottawa as India\u2013Canada trade deal nears."),
 ("MIDDLE EAST","politics","Eisenkot adds six Bennett MKs; Yashar 27 seats, level with Likud."),
 ("EUROPE","sport","Snooker: Judd Trump to face world No.1 Wu Yize in UK final."),
 ("AFRICA","conflict","Sudan army vows to respect UN, aid sites after Nyala strike."),
 ("ASIA","politics","Ladakh hill council vote draws 72% turnout; 100 seats."),
 ("EUROPE","economy","EBRD: Ukraine\u2019s NABU, SAPO graft bodies probe all levels."),
 ("WORLD","economy","India\u2013UK seek fix for bulk Scotch tariff stuck at 150%."),
 ("ASIA","tech","Singapore: StanChart app, online banking down; MAS cited cyber step."),
 ("MIDDLE EAST","energy","CIA chief: Iran to lose all oil revenue by year-end."),
 ("WORLD","world","Doha: Iran\u2019s Araghchi says Gulf needs new collective security."),
]

SOURCES=("Sources: Al Jazeera \u00b7 AP \u00b7 Reuters \u00b7 BBC \u00b7 Times of India \u00b7 CNA \u00b7 ABC \u00b7 AFP")
FOOTNOTE="All events reported Sunday 6 December 2026 (any time zone)."

def build(out):
    img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
    M=32; right=W-M; cw=right-M; gap=16
    colw=(cw-2*gap)//3

    # masthead
    d.rectangle([M,14,right,20],fill=RED)
    trk(d,(M,26),"SUNDAY \u00b7 "+KICKER,SANS_BOLD(22),RED,2)
    lab="24 STORIES \u00b7 SIX CONTINENTS"; lf=SANS_MED(16)
    d.text((right-72-d.textlength(lab,font=lf),30),lab,font=lf,fill=MUTED)
    d.text((M-3,48),DATE,font=serif(56),fill=INK)
    globe(d,right-34,70,30,RED)
    d.rectangle([M,116,right,119],fill=INK)

    # 3 leads
    y=126; lh=166; pad=14
    for i,s in enumerate(LEADS):
        x=M+i*(colw+gap); col=CAT[s["cat"]]
        d.rounded_rectangle([x+3,y+4,x+colw+3,y+lh+4],radius=10,fill=SHADOW)
        d.rounded_rectangle([x,y,x+colw,y+lh],radius=10,fill=CARD)
        d.rounded_rectangle([x,y,x+colw,y+7],radius=10,fill=col); d.rectangle([x,y+4,x+colw,y+7],fill=col)
        icon=44; ix=x+colw-12-icon; iy=y+14
        d.rounded_rectangle([ix,iy,ix+icon,iy+icon],radius=7,fill=col)
        draw_icon(d,ix+icon*.16,iy+icon*.16,icon*.70,s["icon"],CARD,col)
        tk=SANS_BOLD(16); d.text((x+pad,y+14),s["region"],font=tk,fill=col)
        tw=d.textlength(s["region"],font=tk)+6
        d.text((x+pad+tw,y+16),"\u00b7 "+s["place"],font=SANS_MED(13),fill=MUTED)
        hf=serif(30); hw=colw-2*pad
        hl=fit(d,s["headline"],hf,hw,2); y2=lines(d,(x+pad,y+36),hl,hf,INK,34)
        bf=SANS_REG(20)
        bl=fit(d,s["detail"],bf,hw,2); lines(d,(x+pad,y2+4),bl,bf,MUTED,23)

    # 3 x 7 body grid
    btop=126+lh+10
    rowh=94
    for idx,(region,cat,text) in enumerate(BODY):
        c=idx%3; r=idx//3
        x=M+c*(colw+gap); y=btop+r*rowh; col=CAT.get(cat,MUTED)
        if r>0: d.rectangle([M, y, right, y+1], fill=(226,222,211))
        d.rectangle([x, y+6, x+3, y+rowh-8], fill=col)
        d.text((x+11,y+3),region,font=SANS_BOLD(12),fill=col)
        bf=SANS_MED(23)
        bl=fit(d,text,bf,colw-16,3)
        lines(d,(x+11,y+18),bl,bf,INK,24)

    # footer
    fy=H-52
    d.rectangle([M,fy,right,fy+2],fill=RULE)
    d.text((M,fy+7),SOURCES,font=SANS_MED(16),fill=MUTED)
    d.text((M,fy+28),FOOTNOTE,font=SANS_MED(13),fill=MUTED)
    cap="Info: make.fun news edition"
    d.text((right-d.textlength(cap,font=SANS_MED(13)),fy+28),cap,font=SANS_MED(13),fill=(150,146,135))

    img.save(out,format="PNG",optimize=False)
    return img

if __name__=="__main__":
    out=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,"entry.png")
    build(out); print("wrote",out,os.path.getsize(out),"bytes")
