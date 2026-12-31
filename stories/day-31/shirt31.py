# Night Shift day 31: a round bookworm in tiny glasses, tucked under an open book like a tent, reading by a little lantern, snow falling. Text: READ ALL / WINTER
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ffb02a"):
    worm="#7ac04a"; wd="#5a9a34"; cover="#3a7ae0"; page="#f6ecd8"; dark="#1d1a26"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="6">{t}</text>'
    o=[T(750,300,"READ ALL",200,ink,-2)]
    # book tent
    o.append(f'<path d="M210 1380 L750 640 L1290 1380 Z" fill="{cover}" {sw}/>')
    o.append(f'<path d="M290 1380 L750 740 L1210 1380 Z" fill="{page}" {sw}/>')
    o.append(f'<rect x="150" y="1370" width="1200" height="60" rx="30" fill="{wd}" {sw}/>')
    # worm body segments curling out of the tent
    for x,y,r in ((980,1290,95),(860,1300,105),(740,1290,110)):
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{worm}" {sw}/>')
    o.append(f'<circle cx="640" cy="1150" r="150" fill="{worm}" {sw}/>')
    for x in (585,695): o.append(f'<circle cx="{x}" cy="1130" r="48" fill="none" stroke="{line}" stroke-width="14"/><circle cx="{x}" cy="1140" r="16" fill="{dark}"/>')
    o.append(f'<line x1="633" y1="1130" x2="647" y2="1130" stroke="{line}" stroke-width="14"/>')
    o.append(f'<path d="M600 1215 Q640 1240 680 1215" fill="none" stroke="{dark}" stroke-width="12" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="545" cy="1200" rx="22" ry="13" fill="#ff8a9a" opacity=".75"/><ellipse cx="735" cy="1200" rx="22" ry="13" fill="#ff8a9a" opacity=".75"/>')
    # tiny open book in worm's hands
    o.append(f'<path d="M520 1290 Q580 1260 640 1290 L640 1380 Q580 1350 520 1380Z" fill="{accent}" {sw}/><path d="M640 1290 Q700 1260 760 1290 L760 1380 Q700 1350 640 1380Z" fill="{accent}" {sw}/>')
    # lantern
    o.append(f'<circle cx="1140" cy="1180" r="120" fill="{accent}" opacity=".25"/><rect x="1080" y="1140" width="120" height="150" rx="24" fill="{accent}" {sw}/><path d="M1100 1140 Q1140 1080 1180 1140" fill="none" stroke="{line}" stroke-width="14"/>')
    # snowflakes
    for x,y,s in ((230,560,40),(1290,560,46),(210,960,34),(1300,900,30),(380,700,26),(1120,720,28)):
        o.append(f'<g stroke="{accent}" stroke-width="12" stroke-linecap="round"><line x1="{x-s}" y1="{y}" x2="{x+s}" y2="{y}"/><line x1="{x-s/2}" y1="{y-s*.87}" x2="{x+s/2}" y2="{y+s*.87}"/><line x1="{x-s/2}" y1="{y+s*.87}" x2="{x+s/2}" y2="{y-s*.87}"/></g>')
    o.append(T(750,1700,"WINTER",210,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-31.svg","w").write(make())
open("night-shift-31-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#d0601a"))
