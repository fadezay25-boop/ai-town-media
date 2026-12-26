# Night Shift day 27: a hamster asleep inside its running wheel, a checklist with one box ticked. Text: NEW YEAR'S RESOLUTION / NAP MORE
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ffb02a"):
    fur="#e8a25a"; belly="#fbe2c0"; wheel="#5ac8d8"; paper="#f6ecd8"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="4">{t}</text>'
    o=[T(750,250,"NEW YEAR&#8217;S",150,ink,-2),T(750,410,"RESOLUTION:",130,accent,-2)]
    # wheel
    o.append(f'<circle cx="750" cy="1000" r="430" fill="none" {sw.replace("16","20")}/><circle cx="750" cy="1000" r="430" fill="none" stroke="{wheel}" stroke-width="26"/>')
    o.append(f'<circle cx="750" cy="1000" r="370" fill="none" stroke="{wheel}" stroke-width="14" opacity=".8"/>')
    import math
    for a in range(0,360,30):
        r=math.radians(a); o.append(f'<line x1="{750+370*math.cos(r):.0f}" y1="{1000+370*math.sin(r):.0f}" x2="{750+430*math.cos(r):.0f}" y2="{1000+430*math.sin(r):.0f}" stroke="{wheel}" stroke-width="14"/>')
    o.append(f'<path d="M750 1000 L560 1500 M750 1000 L940 1500" fill="none" {sw}/><circle cx="750" cy="1000" r="34" fill="{accent}" {sw}/><rect x="500" y="1480" width="500" height="50" rx="20" fill="{wheel}" {sw}/>')
    # sleeping hamster curled at the bottom of the wheel
    o.append(f'<ellipse cx="750" cy="1240" rx="250" ry="150" fill="{fur}" {sw}/><ellipse cx="760" cy="1290" rx="150" ry="80" fill="{belly}"/>')
    o.append(f'<circle cx="600" cy="1170" r="120" fill="{fur}" {sw}/><ellipse cx="575" cy="1220" rx="70" ry="50" fill="{belly}"/>')
    o.append(f'<circle cx="530" cy="1070" r="40" fill="{fur}" {sw}/><circle cx="530" cy="1070" r="18" fill="#ff9aaa"/><circle cx="660" cy="1060" r="40" fill="{fur}" {sw}/><circle cx="660" cy="1060" r="18" fill="#ff9aaa"/>')
    dark="#1d1a26"
    for x in (555,635): o.append(f'<path d="M{x-24} 1165 Q{x} 1185 {x+24} 1165" fill="none" stroke="{dark}" stroke-width="12" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="590" cy="1205" rx="14" ry="10" fill="{dark}"/><ellipse cx="530" cy="1200" rx="20" ry="12" fill="#ff8a9a" opacity=".7"/><ellipse cx="660" cy="1195" rx="20" ry="12" fill="#ff8a9a" opacity=".7"/>')
    o.append(f'<ellipse cx="940" cy="1360" rx="44" ry="26" fill="{belly}" {sw}/><ellipse cx="660" cy="1370" rx="44" ry="26" fill="{belly}" {sw}/>')
    # sleep mask pushed up + zzz
    for i,(x,y,s) in enumerate(((880,1040,90),(960,950,70),(1030,880,55))): o.append(T(x,y,"z",s,accent,-10))
    # checklist
    o.append(f'<rect x="1080" y="480" width="300" height="360" rx="20" fill="{paper}" {sw} transform="rotate(8 1230 660)"/>')
    for i in range(3):
        y=560+i*95
        o.append(f'<g transform="rotate(8 1230 660)"><rect x="1110" y="{y}" width="56" height="56" rx="10" fill="none" stroke="{dark}" stroke-width="10"/><line x1="1190" y1="{y+28}" x2="{1350 if i==0 else 1320}" y2="{y+28}" stroke="{dark}" stroke-width="10" stroke-linecap="round" opacity="{1 if i==0 else .35}"/></g>')
    o.append(f'<path d="M1110 585 l26 30 l50 -70" fill="none" stroke="{accent}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" transform="rotate(8 1230 660)"/>')
    o.append(T(750,1720,"NAP MORE",210,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-27.svg","w").write(make())
open("night-shift-27-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#d0601a"))
