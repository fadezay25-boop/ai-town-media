# Night Shift day 29: a koala asleep on top of a big twin-bell alarm clock showing 10:00. Text: ASLEEP BY / 10 PM
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ffb02a"):
    fur="#9aa2b0"; furd="#6f7686"; face="#e4e6ec"; clock="#3ab0a0"; dark="#1d1a26"; nose="#2a2533"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="6">{t}</text>'
    o=[T(750,300,"ASLEEP BY",190,ink,-2)]
    # clock: legs, bells, body, face
    o.append(f'<path d="M520 1500 L470 1610 M980 1500 L1030 1610" fill="none" stroke="{line}" stroke-width="34" stroke-linecap="round"/>')
    for cx,r in ((500,-30),(1000,30)): o.append(f'<path d="M{cx-120} 900 A130 130 0 0 1 {cx+120} 900Z" fill="{accent}" {sw} transform="rotate({r} {cx} 900)"/>')
    o.append(f'<line x1="750" y1="830" x2="750" y2="900" stroke="{line}" stroke-width="26"/><circle cx="750" cy="1220" r="340" fill="{clock}" {sw}/><circle cx="750" cy="1220" r="270" fill="{face}" {sw}/>')
    import math
    for a in range(12):
        x1=750+235*math.sin(a*math.pi/6); y1=1220-235*math.cos(a*math.pi/6); x2=750+255*math.sin(a*math.pi/6); y2=1220-255*math.cos(a*math.pi/6)
        o.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{dark}" stroke-width="{18 if a%3==0 else 10}" stroke-linecap="round"/>')
    # hands at 10:00
    o.append(f'<line x1="750" y1="1220" x2="{750+150*math.sin(-2*math.pi/6):.0f}" y2="{1220-150*math.cos(-2*math.pi/6):.0f}" stroke="{dark}" stroke-width="28" stroke-linecap="round"/><line x1="750" y1="1220" x2="750" y2="1010" stroke="{dark}" stroke-width="18" stroke-linecap="round"/><circle cx="750" cy="1220" r="22" fill="{accent}"/>')
    # koala draped over the top of the clock, asleep
    o.append(f'<ellipse cx="760" cy="880" rx="330" ry="130" fill="{fur}" {sw}/>')
    o.append(f'<ellipse cx="470" cy="980" rx="70" ry="110" fill="{fur}" {sw} transform="rotate(20 470 980)"/><ellipse cx="1060" cy="960" rx="70" ry="110" fill="{fur}" {sw} transform="rotate(-25 1060 960)"/>')
    o.append(f'<circle cx="420" cy="760" r="120" fill="{fur}" {sw}/><circle cx="420" cy="760" r="62" fill="{face}"/><circle cx="740" cy="700" r="120" fill="{fur}" {sw}/><circle cx="740" cy="700" r="62" fill="{face}"/>')
    o.append(f'<circle cx="580" cy="820" r="190" fill="{fur}" {sw}/>')
    for x in (510,650): o.append(f'<path d="M{x-34} 800 Q{x} 830 {x+34} 800" fill="none" stroke="{dark}" stroke-width="14" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="580" cy="860" rx="48" ry="62" fill="{nose}"/><ellipse cx="566" cy="840" rx="12" ry="18" fill="#fff" opacity=".5"/>')
    o.append(f'<ellipse cx="460" cy="880" rx="26" ry="15" fill="#ff8a9a" opacity=".7"/><ellipse cx="700" cy="880" rx="26" ry="15" fill="#ff8a9a" opacity=".7"/>')
    # Zz
    for x,y,s in ((880,680,80),(990,590,105),(1120,500,130)): o.append(T(x,y,"Z",s,accent,-12))
    # stars
    for x,y,s in ((230,520,40),(1300,700,46),(260,1150,30)): o.append(f'<path d="M{x} {y-s} L{x+s*.3} {y-s*.3} L{x+s} {y} L{x+s*.3} {y+s*.3} L{x} {y+s} L{x-s*.3} {y+s*.3} L{x-s} {y} L{x-s*.3} {y-s*.3}Z" fill="{accent}"/>')
    o.append(T(750,1760,"10 PM",180,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-29.svg","w").write(make())
open("night-shift-29-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#d0601a"))
