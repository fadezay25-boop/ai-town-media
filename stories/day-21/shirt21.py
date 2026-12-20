import sys
def S(light):
    O="#23264a" if light else "#f4ead2"; body="#a8755a"; body2="#c9977a"; hat="#7a4fd0"; acc="#f0a020" if light else "#ffd25a"; pink="#ff7a9a"; tusk="#fffaf0"
    st=f'stroke="{O}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    def P(d,f="none",x=st):return f'<path d="{d}" fill="{f}" {x}/>'
    o=''
    # confetti + a clock showing almost midnight
    for x,y,r,c in((260,360,20,acc),(1240,330,-25,pink),(330,700,35,"#6ac8ff"),(1200,680,15,acc),(420,240,-40,"#6ac8ff"),(1100,220,30,pink)):
        o+=f'<rect x="{x-24}" y="{y-10}" width="48" height="20" rx="8" fill="{c}" transform="rotate({r} {x} {y})"/>'
    o+=P("M750 210 m-150 0 a150 150 0 1 0 300 0 a150 150 0 1 0 -300 0",acc)+P("M750 210 L750 100 M750 210 L700 140",x=f'stroke="{O}" stroke-width="20" stroke-linecap="round"')
    o+=f'<circle cx="750" cy="210" r="16" fill="{O}"/>'
    # pillow
    o+=P("M300 1180 Q750 1060 1200 1180 Q1240 1300 1200 1360 Q750 1420 300 1360 Q260 1300 300 1180Z","#6ac8ff")
    # walrus body (big round blob lying on pillow)
    o+=P("M380 1220 Q360 800 750 760 Q1140 800 1120 1220 Q750 1320 380 1220Z",body)
    o+=P("M520 1200 Q540 1000 750 990 Q960 1000 980 1200 Q750 1260 520 1200Z",body2)
    # flippers
    o+=P("M430 1180 Q330 1230 360 1290 Q440 1290 480 1230Z",body)+P("M1070 1180 Q1170 1230 1140 1290 Q1060 1290 1020 1230Z",body)
    # sleepy eyes
    o+=P("M610 900 Q650 930 690 900",x=f'stroke="{O}" stroke-width="16" fill="none" stroke-linecap="round"')+P("M810 900 Q850 930 890 900",x=f'stroke="{O}" stroke-width="16" fill="none" stroke-linecap="round"')
    # muzzle, nose, whisker dots
    o+=P("M600 990 Q600 920 750 930 Q900 920 900 990 Q750 1050 600 990Z",body2)+P("M720 935 Q750 915 780 935 Q750 960 720 935Z",O)
    for x,y in((650,975),(690,990),(810,990),(850,975)):o+=f'<circle cx="{x}" cy="{y}" r="9" fill="{O}"/>'
    # tusks
    o+=P("M690 1010 Q680 1110 700 1150 Q720 1100 720 1015Z",tusk)+P("M810 1010 Q820 1110 800 1150 Q780 1100 780 1015Z",tusk)
    # party hat, tilted, with pompom
    o+=f'<g transform="rotate(-18 900 760)">'+P("M820 800 L900 520 L980 800Z",hat)+P("M845 720 L955 720 M870 640 L930 640",x=f'stroke="{acc}" stroke-width="18" stroke-linecap="round"')+f'<circle cx="900" cy="515" r="36" fill="{pink}" {st}/></g>'
    # noisemaker drooping from the mouth
    o+=P("M760 1040 Q860 1080 960 1060 Q1030 1050 1050 1100 Q1010 1130 960 1110",x=f'stroke="{O}" stroke-width="40" fill="none" stroke-linecap="round"')+P("M760 1040 Q860 1080 960 1060 Q1030 1050 1050 1100 Q1010 1130 960 1110",x=f'stroke="{pink}" stroke-width="22" fill="none" stroke-linecap="round"')
    # Zs
    for x,y,s in((1050,760,1),(1150,640,.8),(1230,540,.6)):o+=f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial" font-weight="900" font-size="{int(110*s)}" fill="{acc}" stroke="{O}" stroke-width="10" paint-order="stroke">Z</text>'
    # text
    def TX(y,t,size,f):return f'<text x="750" y="{y}" text-anchor="middle" font-family="DejaVu Sans,Arial" font-weight="900" font-size="{size}" fill="{f}" stroke="{O if not light else "#23264a"}" stroke-width="0" letter-spacing="4">{t}</text>'
    o+=TX(1560,"NEW YEAR",190,O)+TX(1730,"SAME BEDTIME",128,acc)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">{o}</svg>'
if __name__=="__main__":
    open(sys.argv[1],"w").write(S(False)); open(sys.argv[2],"w").write(S(True))
