# Night Shift day 28: an otter floating on its back in a dark pond, holding a steaming mug on its belly. Text: NEW YEAR / SAME COZY
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ffb02a"):
    fur="#a06a3e"; face="#e8c49a"; water="#4aa8d8"; mug="#e0483a"; dark="#1d1a26"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="6">{t}</text>'
    o=[T(750,300,"NEW YEAR",200,ink,-3)]
    # pond ring + ripples
    o.append(f'<ellipse cx="750" cy="1130" rx="640" ry="230" fill="{water}" {sw}/>')
    for rx,ry,op in ((520,170,.5),(400,120,.35)): o.append(f'<ellipse cx="750" cy="1150" rx="{rx}" ry="{ry}" fill="none" stroke="{line}" stroke-width="10" opacity="{op}"/>')
    # otter body floating on back
    o.append(f'<ellipse cx="760" cy="1030" rx="430" ry="150" fill="{fur}" {sw}/>')
    o.append(f'<ellipse cx="760" cy="1000" rx="300" ry="90" fill="{face}" opacity=".85"/>')
    # tail and feet
    o.append(f'<path d="M1170 1040 Q1330 1000 1360 900 Q1300 1060 1180 1100Z" fill="{fur}" {sw}/>')
    o.append(f'<ellipse cx="1110" cy="930" rx="60" ry="40" fill="{fur}" {sw} transform="rotate(-30 1110 930)"/><ellipse cx="1010" cy="910" rx="55" ry="38" fill="{fur}" {sw} transform="rotate(-20 1010 910)"/>')
    # head
    o.append(f'<circle cx="370" cy="920" r="170" fill="{fur}" {sw}/><ellipse cx="350" cy="960" rx="120" ry="95" fill="{face}"/>')
    o.append(f'<circle cx="250" cy="790" r="42" fill="{fur}" {sw}/><circle cx="480" cy="790" r="42" fill="{fur}" {sw}/>')
    for x in (300,420): o.append(f'<path d="M{x-28} 900 Q{x} 924 {x+28} 900" fill="none" stroke="{dark}" stroke-width="14" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="360" cy="950" rx="30" ry="20" fill="{dark}"/><path d="M330 985 Q360 1010 390 985" fill="none" stroke="{dark}" stroke-width="10" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="260" cy="960" rx="26" ry="15" fill="#ff8a9a" opacity=".7"/><ellipse cx="460" cy="960" rx="26" ry="15" fill="#ff8a9a" opacity=".7"/>')
    for d in (-1,1):
        for k in range(2): o.append(f'<line x1="{360+d*50}" y1="{962+k*16}" x2="{360+d*130}" y2="{950+k*30}" stroke="{line}" stroke-width="6" stroke-linecap="round"/>')
    # mug on belly, paws hugging it
    o.append(f'<rect x="640" y="760" width="190" height="200" rx="30" fill="{mug}" {sw}/><path d="M830 800 Q910 810 900 870 Q890 920 830 920" fill="none" {sw.replace("16","28")}/><path d="M830 800 Q910 810 900 870 Q890 920 830 920" fill="none" stroke="{mug}" stroke-width="12"/>')
    o.append(f'<ellipse cx="735" cy="770" rx="88" ry="22" fill="#6a3a1e" {sw}/><circle cx="735" cy="870" r="40" fill="none" stroke="{line}" stroke-width="12"/><path d="M712 870 l16 18 l30 -38" fill="none" stroke="{line}" stroke-width="12" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="620" cy="900" rx="56" ry="40" fill="{fur}" {sw}/><ellipse cx="850" cy="950" rx="56" ry="40" fill="{fur}" {sw}/>')
    for i,x in enumerate((690,740,790)): o.append(f'<path d="M{x} 720 Q{x-30+i*5} 660 {x} 610 Q{x+30} 560 {x} 500" fill="none" stroke="{line}" stroke-width="14" stroke-linecap="round" opacity=".8"/>')
    # stars
    for x,y,s in ((200,520,40),(1290,560,46),(1180,420,28),(320,420,26)): o.append(f'<path d="M{x} {y-s} L{x+s*.3} {y-s*.3} L{x+s} {y} L{x+s*.3} {y+s*.3} L{x} {y+s} L{x-s*.3} {y+s*.3} L{x-s} {y} L{x-s*.3} {y-s*.3}Z" fill="{accent}"/>')
    o.append(T(750,1640,"SAME COZY",185,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-28.svg","w").write(make())
open("night-shift-28-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#d0601a"))
