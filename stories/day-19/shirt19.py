import sys
def S(light):
    O="#23264a" if light else "#f4ead2"; fur="#9a7a5a"; fur2="#c9a984"; mask="#5a4030"; tree="#3a7d5a"; ham="#d9734a"; acc="#f0a020" if light else "#ffd25a"; star=acc
    st=f'stroke="{O}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    def P(d,f="none",x=st):return f'<path d="{d}" fill="{f}" {x}/>'
    o=''
    # two pine trees
    for x,f in((250,False),(1250,True)):
        s=-1 if f else 1
        o+=P(f"M{x-30} 1260 V1180 H{x+30} V1260Z","#6b4526")
        o+=P(f"M{x-200} 1190 L{x} 860 L{x+200} 1190Z",tree)+P(f"M{x-165} 960 L{x} 640 L{x+165} 960Z",tree)+P(f"M{x-120} 740 L{x} 440 L{x+120} 740Z",tree)
        o+=f'<path d="M{x} 380 l22 46 50 6 -38 34 10 50 -44 -26 -44 26 10 -50 -38 -34 50 -6Z" fill="{star}"/>'
    # hammock rope + body
    o+=P("M330 760 Q750 1140 1170 760",x=f'stroke="{O}" stroke-width="14" fill="none"')
    o+=P("M360 780 Q750 1240 1140 780 Q750 1060 360 780Z",ham)
    o+=P("M470 880 Q750 1150 1030 880",x=f'stroke="{O}" stroke-width="10" stroke-dasharray="6 34" fill="none"')
    # sloth: arms over the edge, sleepy face
    o+=P("M560 860 Q540 720 660 680 Q750 650 840 680 Q960 720 940 860 Q750 960 560 860Z",fur)
    o+=P("M610 790 Q600 700 750 700 Q900 700 890 790 Q880 860 750 862 Q620 860 610 790Z",fur2)
    o+=P("M630 770 Q660 735 700 765 Q690 800 650 798 Q625 792 630 770Z",mask)+P("M870 770 Q840 735 800 765 Q810 800 850 798 Q875 792 870 770Z",mask)
    z=f'stroke="{O}" stroke-width="12" stroke-linecap="round"'
    o+=P("M645 772 q20 16 40 0 M815 772 q20 16 40 0",x=z)+f'<ellipse cx="750" cy="806" rx="26" ry="18" fill="#3a2a22"/>'+P("M720 836 Q750 852 780 836",x=z)
    o+=P("M560 860 Q500 900 520 980 L560 975 Q560 920 600 890Z",fur)+P("M940 860 Q1000 900 980 980 L940 975 Q940 920 900 890Z",fur)
    for x in(520,980):o+=P(f"M{x-24} 975 l6 34 M{x} 978 l0 36 M{x+24} 975 l-6 34",x=z)
    # tiny night cap on the sloth
    o+=P("M640 700 Q700 580 860 560 Q900 620 860 700Z","#6a5fc0")+f'<circle cx="868" cy="556" r="30" fill="{acc}"/>'
    # zzz
    for x,y,k in((1000,560,.9),(1080,440,1.2),(1180,330,.8)):o+=f'<path transform="translate({x},{y}) scale({k})" d="M-34 -38 H34 L-34 38 H34" fill="none" stroke="{acc}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round"/>'
    # banner with the words, hanging from the hammock (words inside the art)
    o+=P("M300 1290 H1200 L1150 1400 L1200 1510 H300 L350 1400Z","#2f6a8a" if not light else "#3f86b0")
    o+=P("M750 1120 V1290",x=f'stroke="{O}" stroke-width="12"')
    o+=f'<text x="750" y="1438" font-family="DejaVu Sans" font-weight="800" font-size="110" text-anchor="middle" textLength="760" lengthAdjust="spacingAndGlyphs" fill="#f4ead2">LONGEST NIGHT</text>'
    o+=f'<text x="750" y="1660" font-family="DejaVu Sans" font-weight="800" font-size="170" text-anchor="middle" textLength="760" lengthAdjust="spacingAndGlyphs" fill="{acc}">CLUB</text>'
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+o+'</svg>'
D='/home/claude/ai-town-media/designs/night-shift-19'
open(D+'.svg','w').write(S(False));open(D+'-light.svg','w').write(S(True))
