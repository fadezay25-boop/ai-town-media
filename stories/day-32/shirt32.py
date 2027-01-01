# Night Shift day 32: a sleepy mole peeking out of a snowy burrow, wearing a headlamp, one paw on a tiny mug. Text: STARTING / SLOW
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ffb02a"):
    fur="#8a6a9a"; belly="#c8a8c8"; snowc="#dfe9f6"; dark="#1d1a26"; nose="#ff8aa0"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="6">{t}</text>'
    o=[T(750,300,"STARTING",190,ink,-2)]
    # headlamp beam
    o.append(f'<path d="M720 865 L200 600 Q160 720 200 860 Z" fill="{accent}" opacity=".28"/>')
    # mole body
    o.append(f'<path d="M470 1400 Q440 900 750 860 Q1060 900 1030 1400 Z" fill="{fur}" {sw}/>')
    o.append(f'<path d="M600 1400 Q590 1150 750 1130 Q910 1150 900 1400 Z" fill="{belly}" {sw}/>')
    # head details: sleepy eyes, big nose
    for x in (660,840): o.append(f'<path d="M{x-40} 1010 Q{x} 1040 {x+40} 1010" fill="none" stroke="{dark}" stroke-width="14" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="750" cy="1085" rx="70" ry="50" fill="{nose}" {sw}/>')
    o.append(f'<ellipse cx="605" cy="1070" rx="26" ry="15" fill="{nose}" opacity=".6"/><ellipse cx="895" cy="1070" rx="26" ry="15" fill="{nose}" opacity=".6"/>')
    for s in (-1,1):
        for dy in (-10,20): o.append(f'<line x1="{750+s*80}" y1="{1090+dy}" x2="{750+s*200}" y2="{1070+dy*2}" stroke="{line}" stroke-width="8" stroke-linecap="round"/>')
    # headlamp strap + lamp
    o.append(f'<path d="M500 930 Q750 820 1000 930" fill="none" stroke="{dark}" stroke-width="34"/><path d="M500 930 Q750 820 1000 930" fill="none" stroke="{accent}" stroke-width="18"/>')
    o.append(f'<rect x="700" y="820" width="110" height="90" rx="26" fill="{accent}" {sw}/><circle cx="755" cy="865" r="26" fill="#fff6c8"/>')
    # paws + tiny mug
    o.append(f'<rect x="870" y="1250" width="120" height="120" rx="20" fill="{accent}" {sw}/><path d="M990 1280 q50 0 50 40 q0 40 -50 40" fill="none" {sw}/>')
    o.append(f'<path d="M905 1240 q-10 -50 10 -80 M955 1240 q10 -50 -10 -80" fill="none" stroke="{line}" stroke-width="10" stroke-linecap="round" opacity=".8"/>')
    for x in (560,930): o.append(f'<ellipse cx="{x}" cy="1340" rx="70" ry="44" fill="{belly}" {sw}/>')
    # snow mound
    o.append(f'<path d="M150 1480 Q330 1330 520 1390 Q750 1300 980 1390 Q1170 1330 1350 1480 Q750 1560 150 1480 Z" fill="{snowc}" {sw}/>')
    # snowflakes
    for x,y,s in ((250,900,36),(1280,620,44),(1250,980,30),(330,1180,26),(1180,1200,28)):
        o.append(f'<g stroke="{accent}" stroke-width="12" stroke-linecap="round"><line x1="{x-s}" y1="{y}" x2="{x+s}" y2="{y}"/><line x1="{x-s/2}" y1="{y-s*.87}" x2="{x+s/2}" y2="{y+s*.87}"/><line x1="{x-s/2}" y1="{y+s*.87}" x2="{x+s/2}" y2="{y-s*.87}"/></g>')
    o.append(T(750,1720,"SLOW",230,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-32.svg","w").write(make())
open("night-shift-32-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#d0601a"))
