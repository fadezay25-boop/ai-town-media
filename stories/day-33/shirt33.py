# Night Shift day 33: a sleepy narwhal soaking in a giant mug of cocoa, marshmallows bobbing, a tiny star on its horn tip. Text: COCOA / MODE
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ffb02a"):
    body="#6a8ac8"; belly="#b8d0f0"; mug="#c8463a"; cocoa="#6a3a24"; dark="#1d1a26"; pink="#ff8aa0"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="8">{t}</text>'
    o=[T(750,290,"COCOA",220,ink,-2)]
    # horn with a star on its tip
    o.append(f'<path d="M640 900 L470 470 L700 860 Z" fill="#f4ead0" {sw}/>')
    for t in (0.3,0.5,0.7): o.append(f'<line x1="{640-170*t-20}" y1="{900-430*t+10}" x2="{640-170*t+35}" y2="{900-430*t-5}" stroke="{line}" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<path d="M470 400 l22 48 52 6 -38 36 10 52 -46 -26 -46 26 10 -52 -38 -36 52 -6 Z" fill="{accent}" {sw}/>')
    # narwhal head/body rising from the cocoa
    o.append(f'<path d="M500 1130 Q480 820 760 800 Q1040 820 1020 1130 Z" fill="{body}" {sw}/>')
    o.append(f'<path d="M620 1130 Q630 990 760 980 Q890 990 900 1130 Z" fill="{belly}" opacity=".9"/>')
    for x in (680,840): o.append(f'<path d="M{x-38} 940 Q{x} 970 {x+38} 940" fill="none" stroke="{dark}" stroke-width="14" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="620" cy="1000" rx="30" ry="17" fill="{pink}" opacity=".7"/><ellipse cx="900" cy="1000" rx="30" ry="17" fill="{pink}" opacity=".7"/>')
    o.append(f'<path d="M730 1010 Q760 1035 790 1010" fill="none" stroke="{dark}" stroke-width="12" stroke-linecap="round"/>')
    # spots
    for x,y,r in ((580,880,16),(930,900,20),(860,850,12)): o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4a6aa8"/>')
    # giant mug
    o.append(f'<path d="M330 1100 L1170 1100 L1110 1560 Q1100 1620 1040 1620 L460 1620 Q400 1620 390 1560 Z" fill="{mug}" {sw}/>')
    o.append(f'<path d="M1150 1200 q170 0 170 150 q0 150 -200 150" fill="none" stroke="{line}" stroke-width="56" stroke-linecap="round"/><path d="M1150 1200 q170 0 170 150 q0 150 -200 150" fill="none" stroke="{mug}" stroke-width="28" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="750" cy="1105" rx="420" ry="60" fill="{cocoa}" {sw}/>')
    # fins on the rim
    o.append(f'<path d="M520 1100 q-80 -30 -120 20 q60 30 120 10 Z" fill="{body}" {sw}/><path d="M1000 1100 q80 -30 120 20 q-60 30 -120 10 Z" fill="{body}" {sw}/>')
    # marshmallows
    for x,y,r in ((420,1090,-12),(1050,1085,14),(980,1120,4)): o.append(f'<rect x="{x-38}" y="{y-30}" width="76" height="60" rx="14" fill="#fff6ec" transform="rotate({r} {x} {y})" {sw}/>')
    # steam
    for x in (430,1070): o.append(f'<path d="M{x} 1000 q-40 -60 0 -120 q40 -60 0 -120" fill="none" stroke="{line}" stroke-width="14" stroke-linecap="round" opacity=".75"/>')
    # mug stripe
    o.append(f'<path d="M370 1380 L1130 1380" stroke="{accent}" stroke-width="30" stroke-linecap="round"/>')
    o.append(T(750,1790,"MODE",190,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-33.svg","w").write(make())
open("night-shift-33-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#d0601a"))
