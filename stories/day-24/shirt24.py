# Night Shift day 24: a fluffy yeti proudly holding a badly wrapped, tape-covered gift. Text: I WRAPPED IT / MYSELF
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ff6a5a"):
    fur="#cfe6f5"; furd="#9cc4e0"; face="#7ab0d8"; gift="#e0483a"; giftd="#b83228"; rib="#f2c24a"; tape="#fff6c8"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="6">{t}</text>'
    o=[]
    for x,y,r in ((230,640,18),(1270,600,22),(1300,1180,14),(200,1150,16)):
        o.append(f'<path d="M{x} {y-r*2} L{x+r*.5} {y-r*.5} L{x+r*2} {y} L{x+r*.5} {y+r*.5} L{x} {y+r*2} L{x-r*.5} {y+r*.5} L{x-r*2} {y} L{x-r*.5} {y-r*.5}Z" fill="{rib}"/>')
    o.append(T(750,330,"I WRAPPED IT",150,ink,-3))
    # body: big fluffy blob with scalloped edge
    body="M450 1420 Q380 1180 440 960 Q470 760 600 690 Q750 620 900 690 Q1030 760 1060 960 Q1120 1180 1050 1420 Q960 1460 900 1430 Q840 1470 750 1440 Q660 1470 600 1430 Q540 1460 450 1420Z"
    o.append(f'<path d="{body}" fill="{fur}" {sw}/>')
    # feet
    for x in (600,900): o.append(f'<ellipse cx="{x}" cy="1440" rx="110" ry="50" fill="{furd}" {sw}/>')
    # head tufts
    o.append(f'<path d="M640 700 Q660 600 720 660 Q750 570 790 660 Q840 600 860 700" fill="{fur}" {sw}/>')
    # face patch
    o.append(f'<ellipse cx="750" cy="860" rx="190" ry="140" fill="{face}" {sw}/>')
    o.append(f'<circle cx="680" cy="830" r="26" fill="{line}"/><circle cx="820" cy="830" r="26" fill="{line}"/>')
    o.append(f'<circle cx="688" cy="822" r="8" fill="{face}"/><circle cx="828" cy="822" r="8" fill="{face}"/>')
    o.append(f'<path d="M690 900 Q750 960 810 900 Z" fill="{accent}" {sw}/>')
    o.append(f'<ellipse cx="625" cy="890" rx="26" ry="14" fill="{accent}" opacity=".6"/><ellipse cx="875" cy="890" rx="26" ry="14" fill="{accent}" opacity=".6"/>')
    # tape stuck on head
    o.append(f'<rect x="770" y="640" width="150" height="44" rx="6" transform="rotate(28 845 662)" fill="{tape}" {sw}/>')
    # lumpy gift
    g="M520 1090 L560 1010 L700 1030 L820 990 L980 1040 L1000 1130 L970 1290 L820 1320 L640 1300 L530 1270 Z"
    o.append(f'<path d="{g}" fill="{gift}" {sw}/>')
    o.append(f'<path d="M560 1150 L700 1120 L860 1160 L990 1140" fill="none" stroke="{giftd}" stroke-width="14" stroke-linecap="round"/>')
    o.append(f'<path d="M740 1010 L760 1310" fill="none" stroke="{rib}" stroke-width="44"/><path d="M740 1010 L760 1310" fill="none" stroke="{line}" stroke-width="0"/>')
    o.append(f'<path d="M750 1010 Q640 900 600 990 Q650 1050 750 1010 Q860 900 900 990 Q850 1050 750 1010Z" fill="{rib}" {sw}/>')
    # tape strips everywhere
    for x,y,r in ((580,1080,-30),(930,1100,40),(860,1260,-20),(600,1230,15),(700,1190,70)):
        o.append(f'<rect x="{x-60}" y="{y-20}" width="120" height="40" rx="6" transform="rotate({r} {x} {y})" fill="{tape}" {sw}/>')
    # arms hugging gift
    o.append(f'<path d="M470 1000 Q420 1150 560 1200" fill="none" stroke="{line}" stroke-width="96" stroke-linecap="round"/><path d="M470 1000 Q420 1150 560 1200" fill="none" stroke="{fur}" stroke-width="66" stroke-linecap="round"/>')
    o.append(f'<path d="M1030 1000 Q1080 1150 940 1200" fill="none" stroke="{line}" stroke-width="96" stroke-linecap="round"/><path d="M1030 1000 Q1080 1150 940 1200" fill="none" stroke="{fur}" stroke-width="66" stroke-linecap="round"/>')
    o.append(T(750,1690,"MYSELF",200,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-24.svg","w").write(make())
open("night-shift-24-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#e0502a"))
