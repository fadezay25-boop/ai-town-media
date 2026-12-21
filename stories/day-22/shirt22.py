import sys
def S(light):
    O="#23264a" if light else "#f4ead2"; shell="#3aa86a"; shell2="#2a7a4e"; skin="#9ccf7a"; hat="#ff6f5a"; acc="#f0a020" if light else "#ffd25a"; blue="#6ac8ff"
    st=f'stroke="{O}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    def P(d,f="none",x=st):return f'<path d="{d}" fill="{f}" {x}/>'
    o=''
    # snowflakes
    for x,y,s in((260,300,1),(1240,260,.8),(330,760,.7),(1210,720,1),(470,170,.6),(1050,160,.7)):
        o+=f'<g transform="translate({x},{y}) scale({s})">'+''.join(f'<path d="M0 -50 L0 50" stroke="{blue}" stroke-width="16" stroke-linecap="round" transform="rotate({a})"/>' for a in(0,60,120))+'</g>'
    # ground line
    o+=P("M240 1260 Q750 1210 1260 1260",x=f'stroke="{O}" stroke-width="16" fill="none" stroke-linecap="round"')
    # legs
    for x in(470,610,890,1030):o+=P(f"M{x-50} 1160 Q{x-60} 1260 {x} 1260 Q{x+60} 1260 {x+50} 1160Z",skin)
    # shell dome
    o+=P("M360 1170 Q370 650 760 640 Q1150 650 1160 1170Z",shell)
    o+=P("M520 1170 L560 900 L760 820 L960 900 L1000 1170 M560 900 L420 980 M960 900 L1100 980 M760 820 L760 660",x=f'stroke="{shell2}" stroke-width="22" fill="none" stroke-linejoin="round"')
    o+=P("M330 1160 Q760 1220 1190 1160 Q1200 1210 1170 1230 Q760 1280 350 1230 Q320 1210 330 1160Z",acc)
    # head peeking out at the front-left, sleepy
    o+=P("M380 1060 Q250 1060 240 940 Q240 830 340 820 Q440 820 450 930 Q455 1010 420 1060Z",skin)
    o+=P("M290 920 Q310 940 330 920",x=f'stroke="{O}" stroke-width="14" fill="none" stroke-linecap="round"')+P("M370 920 Q390 940 410 920",x=f'stroke="{O}" stroke-width="14" fill="none" stroke-linecap="round"')
    o+=P("M320 990 Q350 1010 380 990",x=f'stroke="{O}" stroke-width="14" fill="none" stroke-linecap="round"')
    o+=f'<ellipse cx="290" cy="965" rx="20" ry="12" fill="#ff8fa0"/><ellipse cx="410" cy="965" rx="20" ry="12" fill="#ff8fa0"/>'
    # knit hat with pompom
    o+=P("M240 860 Q240 690 345 690 Q450 690 452 860Z",hat)+P("M228 850 Q345 880 462 850 L462 900 Q345 930 228 900Z",acc)+f'<circle cx="345" cy="672" r="44" fill="#f4f4f4" {st}/>'
    # tiny sign on a stick: 1 mph
    o+=P("M1110 1250 L1150 760",x=f'stroke="{O}" stroke-width="18" stroke-linecap="round"')+P("M1060 660 L1300 640 L1310 800 L1070 820Z","#f4f4f4")
    o+=f'<text x="1185" y="760" text-anchor="middle" font-family="DejaVu Sans,Arial" font-weight="900" font-size="60" fill="#23264a" transform="rotate(-5 1185 740)">1 MPH</text>'
    def TX(y,t,size,f):return f'<text x="750" y="{y}" text-anchor="middle" font-family="DejaVu Sans,Arial" font-weight="900" font-size="{size}" fill="{f}" letter-spacing="4">{t}</text>'
    o+=TX(1500,"NEW YEAR",190,O)+TX(1680,"SLOW START",160,acc)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">{o}</svg>'
if __name__=="__main__":
    open(sys.argv[1],"w").write(S(False)); open(sys.argv[2],"w").write(S(True))
