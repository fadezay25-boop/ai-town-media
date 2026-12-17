import sys
def S(light):
    O="#23264a" if light else "#f4ead2"; leaf="#4f9a68"; leaf2="#3a7d5a"; pot="#d9734a"; acc="#ffd25a" if not light else "#f0a020"; ink="#1f2244"; txt="#23264a" if light else "#f4ead2"; mask="#6a5fc0"
    st=f'stroke="{O}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    def P(d,f="none",x=st):return f'<path d="{d}" fill="{f}" {x}/>'
    o=''
    def lf(x,y,r,s,c=leaf):
        return f'<g transform="translate({x},{y}) rotate({r}) scale({s})">'+P("M0 0 Q-16 -90 0 -150")+P("M0 -120 C-190 -150 -210 -360 0 -470 C210 -360 190 -150 0 -120Z",c)+P("M0 -140 V-420",x=f'stroke="{O}" stroke-width="11" stroke-linecap="round"')+P("M-122 -290 L-58 -264 M122 -290 L58 -264 M-100 -212 L-50 -196 M100 -212 L50 -196",x=f'stroke="{O}" stroke-width="20" stroke-linecap="round"')+'</g>'
    o+=lf(690,800,-62,.95,leaf2)+lf(810,800,62,.95,leaf2)+lf(700,780,-30,1.12)+lf(800,780,30,1.12)+lf(750,780,0,1.3,leaf2)
    # pot with sleepy face
    o+=P("M480 840 L540 1230 Q545 1270 590 1270 H910 Q955 1270 960 1230 L1020 840Z",pot)+P("M440 740 H1060 Q1084 740 1084 764 V846 Q1084 870 1060 870 H440 Q416 870 416 846 V764 Q416 740 440 740Z",pot)
    # mask
    o+=P("M498 960 Q430 945 496 925 M1004 960 Q1070 945 1006 925")+P("M528 930 Q750 890 972 930 Q990 1050 880 1066 Q800 1070 750 1010 Q700 1070 620 1066 Q510 1050 528 930Z",mask)
    z=f'stroke="{O}" stroke-width="15" stroke-linecap="round"'
    o+=P("M594 978 q40 34 80 0 M826 978 q40 34 80 0",x=z)
    o+='<circle cx="584" cy="1110" r="28" fill="#ffb08a"/><circle cx="916" cy="1110" r="28" fill="#ffb08a"/>'+f'<ellipse cx="750" cy="1128" rx="20" ry="25" fill="{ink}"/>'
    # zzz
    for x,y,k in((1290,600,1.0),(1370,440,1.3),(1270,310,.8)):o+=f'<path transform="translate({x},{y}) scale({k})" d="M-38 -42 H38 L-38 42 H38" fill="none" stroke="{acc}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round"/>'
    # moon sticker + empty watering can tipped? drop
    o+=f'<path d="M215 400 a95 95 0 1 0 80 150 a78 78 0 1 1 -80 -150Z" fill="{acc}"/>'
    o+=f'<text x="750" y="1475" font-family="DejaVu Sans" font-weight="800" font-size="168" text-anchor="middle" textLength="1180" lengthAdjust="spacingAndGlyphs" fill="{txt}">WATER ME</text><text x="750" y="1650" font-family="DejaVu Sans" font-weight="800" font-size="168" text-anchor="middle" textLength="1180" lengthAdjust="spacingAndGlyphs" fill="{acc}">TOMORROW</text>'
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+o+'</svg>'
D='/home/claude/ai-town-media/designs/night-shift-18'
open(D+'.svg','w').write(S(False));open(D+'-light.svg','w').write(S(True))
