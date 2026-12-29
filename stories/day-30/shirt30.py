# Night Shift day 30: a round duck zipped into a giant puffer jacket, only its face and feet poking out, snow falling. Text: PUFFER / SEASON
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ffb02a"):
    jacket="#e0483a"; jd="#a8302a"; duck="#ffd84a"; beak="#ff8a2a"; dark="#1d1a26"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="6">{t}</text>'
    o=[T(750,300,"PUFFER",220,ink,-2)]
    # feet
    for x in (620,880): o.append(f'<path d="M{x-70} 1500 Q{x} 1440 {x+70} 1500 Q{x+40} 1530 {x} 1510 Q{x-40} 1530 {x-70} 1500Z" fill="{beak}" {sw}/>')
    # puffer body: stacked rounded quilted bands
    o.append(f'<ellipse cx="750" cy="1100" rx="430" ry="400" fill="{jacket}" {sw}/>')
    for y,rx in ((880,330),(1010,410),(1140,425),(1270,370),(1390,250)):
        o.append(f'<path d="M{750-rx} {y} Q750 {y+60} {750+rx} {y}" fill="none" stroke="{jd}" stroke-width="18" stroke-linecap="round"/>')
    o.append(f'<line x1="750" y1="830" x2="750" y2="1490" stroke="{line}" stroke-width="14"/><rect x="730" y="980" width="40" height="70" rx="12" fill="{accent}" {sw}/>')
    # hood ring + duck face peeking
    o.append(f'<circle cx="750" cy="760" r="250" fill="{jacket}" {sw}/><circle cx="750" cy="770" r="185" fill="{duck}" {sw}/>')
    o.append(f'<path d="M600 640 Q620 560 680 590" fill="none" stroke="{line}" stroke-width="14"/>')
    for x in (685,815): o.append(f'<circle cx="{x}" cy="740" r="30" fill="{dark}"/><circle cx="{x+10}" cy="730" r="10" fill="#fff"/>')
    o.append(f'<path d="M680 800 Q750 770 820 800 Q790 860 750 862 Q710 860 680 800Z" fill="{beak}" {sw}/>')
    o.append(f'<ellipse cx="640" cy="820" rx="28" ry="16" fill="#ff8a9a" opacity=".75"/><ellipse cx="860" cy="820" rx="28" ry="16" fill="#ff8a9a" opacity=".75"/>')
    # tiny wing tips out of sleeves
    o.append(f'<ellipse cx="340" cy="1150" rx="60" ry="90" fill="{jacket}" {sw} transform="rotate(25 340 1150)"/><ellipse cx="1160" cy="1150" rx="60" ry="90" fill="{jacket}" {sw} transform="rotate(-25 1160 1150)"/>')
    o.append(f'<path d="M300 1230 l-30 40 l50 -10 l10 40 l20 -60Z" fill="{duck}" {sw}/><path d="M1200 1230 l30 40 l-50 -10 l-10 40 l-20 -60Z" fill="{duck}" {sw}/>')
    # snowflakes
    for x,y,s in ((230,560,40),(1290,560,46),(210,1000,34),(1300,1000,30),(320,1420,28),(1200,1430,32)):
        o.append(f'<g stroke="{accent}" stroke-width="12" stroke-linecap="round"><line x1="{x-s}" y1="{y}" x2="{x+s}" y2="{y}"/><line x1="{x-s/2}" y1="{y-s*.87}" x2="{x+s/2}" y2="{y+s*.87}"/><line x1="{x-s/2}" y1="{y+s*.87}" x2="{x+s/2}" y2="{y-s*.87}"/></g>')
    o.append(T(750,1740,"SEASON",200,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-30.svg","w").write(make())
open("night-shift-30-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#d0601a"))
