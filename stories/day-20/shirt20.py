import sys
def S(light):
    O="#23264a" if light else "#f4ead2"; ice="#9fd4ee"; ice2="#cfeefb"; frog="#5bbf5a"; frog2="#a6e07a"; hat="#d8483a"; acc="#f0a020" if light else "#ffd25a"
    st=f'stroke="{O}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    def P(d,f="none",x=st):return f'<path d="{d}" fill="{f}" {x}/>'
    z=f'stroke="{O}" stroke-width="12" stroke-linecap="round"'
    o=''
    # big crescent moon + three stars behind
    o+=P("M1130 250 A190 190 0 1 0 1250 600 A150 150 0 1 1 1130 250Z",acc)
    for x,y,k in((300,300,1),(460,180,.7),(1300,820,.8)):o+=f'<path transform="translate({x},{y}) scale({k})" d="M0 -50 l16 34 38 4 -28 26 8 38 -34 -20 -34 20 8 -38 -28 -26 38 -4Z" fill="{acc}"/>'
    # frozen pond (ellipse) with a fishing hole
    o+=P("M180 1110 Q750 900 1320 1110 Q750 1330 180 1110Z",ice)+P("M330 1100 Q520 1040 640 1090 M860 1160 Q1000 1130 1140 1150",x=f'stroke="{ice2}" stroke-width="14" fill="none" stroke-linecap="round"')
    o+=P("M940 1110 Q1040 1080 1120 1110 Q1040 1150 940 1110Z","#1d3a5a")
    # little bucket with one fish (sideways, bubbles)
    o+=P("M330 1060 L350 940 L490 940 L510 1060Z","#7a8aa0")+P("M340 940 Q420 880 500 940",x=f'stroke="{O}" stroke-width="10" fill="none"')
    o+=P("M380 940 Q420 900 470 930 L500 905 L495 960 L470 940 Q420 975 380 940Z","#ff9a5a")
    # frog sitting on a tiny stool, rod over the hole
    o+=P("M630 1070 h140 v24 h-140Z","#8a5a34")+P("M650 1094 l-20 60 M750 1094 l20 60",x=z)
    o+=P("M570 1060 Q560 830 700 800 Q840 830 830 1060 Q700 1110 570 1060Z",frog)  # body
    o+=P("M620 1040 Q620 900 700 890 Q780 900 780 1040 Q700 1070 620 1040Z",frog2)  # belly
    o+=P("M540 820 Q530 640 700 620 Q870 640 860 820 Q780 880 700 878 Q620 880 540 820Z",frog)  # head
    o+='<g transform="translate(0,-90)">'+P("M560 620 Q560 450 700 440 Q840 450 840 620Z",hat)+P("M550 600 H850 V650 H550Z",acc)+f'<circle cx="700" cy="430" r="48" fill="#f4ead2" {st}/>'+'</g>'
    for x in(600,800):o+=f'<circle cx="{x}" cy="640" r="70" fill="{frog}" {st}/><circle cx="{x}" cy="648" r="40" fill="#fff" {st}/><circle cx="{x+8}" cy="656" r="18" fill="#1d1a26"/>'
    o+=P("M620 790 Q700 840 780 790",x=z)+f'<ellipse cx="610" cy="770" rx="26" ry="14" fill="#ff8a7a" opacity=".7"/><ellipse cx="790" cy="770" rx="26" ry="14" fill="#ff8a7a" opacity=".7"/>'
    # knit hat with pom-pom and a long scarf
    o+=P("M580 860 Q700 910 820 860 L830 910 Q700 960 570 910Z","#3f86b0")+P("M760 900 L800 1040 L860 1030 L830 900Z","#3f86b0")
    # arms holding the rod; line into the hole with a bobber
    o+=P("M820 960 Q900 940 930 900",x=f'stroke="{O}" stroke-width="40" fill="none" stroke-linecap="round"')+P("M820 960 Q900 940 930 900",x=f'stroke="{frog}" stroke-width="22" fill="none" stroke-linecap="round"')
    o+=P("M900 940 L1230 640",x=f'stroke="{O}" stroke-width="18"')+P("M1230 640 Q1150 820 1030 1100",x=f'stroke="{O}" stroke-width="6" fill="none"')
    o+=f'<circle cx="1030" cy="1100" r="20" fill="{hat}" {st}/>'
    # feet on the ice, tiny shiver lines
    o+=P("M600 1080 q-50 10 -70 40 M600 1080 q-30 20 -20 50 M800 1080 q50 10 70 40 M800 1080 q30 20 20 50",x=z)
    o+=P("M480 700 l-40 -10 M480 740 l-46 6 M920 700 l40 -10 M920 740 l46 6",x=z)
    # words inside the art: ribbon banner
    o+=P("M260 1330 H1240 L1190 1440 L1240 1550 H260 L310 1440Z","#2f6a8a" if not light else "#3f86b0")
    o+=f'<text x="750" y="1482" font-family="DejaVu Sans" font-weight="800" font-size="120" text-anchor="middle" textLength="820" lengthAdjust="spacingAndGlyphs" fill="#f4ead2">COLD FEET</text>'
    o+=f'<text x="750" y="1720" font-family="DejaVu Sans" font-weight="800" font-size="170" text-anchor="middle" textLength="760" lengthAdjust="spacingAndGlyphs" fill="{acc}" stroke="{O if light else "none"}" stroke-width="6">CLUB</text>'
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+o+'</svg>'
D='/home/claude/ai-town-media/designs/night-shift-20'
open(D+'.svg','w').write(S(False));open(D+'-light.svg','w').write(S(True))
