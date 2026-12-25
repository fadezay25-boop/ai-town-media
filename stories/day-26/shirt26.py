# Night Shift day 26: a sleepy badger rolled up in a blanket burrito, a battery icon charging over its head. Text: RECHARGING / UNTIL JANUARY
def make(line="#f6ecd8", ink="#f6ecd8", accent="#7ad06a"):
    fur="#5a5f70"; stripe="#f4f4f4"; blanket="#e0483a"; blanket2="#ffd24a"; nose="#1d1a26"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="6">{t}</text>'
    o=[T(750,300,"RECHARGING",170,ink,-2)]
    # battery icon charging
    o.append(f'<rect x="590" y="400" width="300" height="150" rx="26" fill="none" {sw}/><rect x="890" y="445" width="30" height="60" rx="8" fill="{line}"/>')
    o.append(f'<rect x="620" y="430" width="70" height="90" rx="10" fill="{accent}"/><rect x="705" y="430" width="70" height="90" rx="10" fill="{accent}" opacity=".55"/>')
    o.append(f'<path d="M820 420 L780 480 L815 480 L790 535 L850 465 L815 465 Z" fill="{blanket2}" {sw}/>')
    # zzz
    for i,(x,y,s) in enumerate(((1060,560,90),(1150,470,70),(1220,400,55))): o.append(T(x,y,"z",s,accent,-10))
    # blanket burrito body
    o.append(f'<path d="M330 1060 Q330 860 560 820 L1040 800 Q1220 820 1230 1020 Q1240 1240 1040 1290 L520 1310 Q330 1290 330 1060Z" fill="{blanket}" {sw}/>')
    for x in (560,720,880,1040): o.append(f'<path d="M{x} 815 Q{x+40} 1050 {x-10} 1300" fill="none" stroke="{blanket2}" stroke-width="34" stroke-linecap="round"/>')
    o.append(f'<path d="M330 1060 Q330 860 560 820 L1040 800 Q1220 820 1230 1020 Q1240 1240 1040 1290 L520 1310 Q330 1290 330 1060Z" fill="none" {sw}/>')
    # blanket spiral end
    o.append(f'<ellipse cx="1150" cy="1050" rx="120" ry="200" fill="{blanket}" {sw}/><path d="M1150 900 Q1240 1000 1160 1100 Q1100 1160 1140 1200" fill="none" stroke="{blanket2}" stroke-width="22" stroke-linecap="round"/>')
    # badger head poking out left
    o.append(f'<ellipse cx="420" cy="900" rx="210" ry="180" fill="{fur}" {sw}/>')
    o.append(f'<path d="M420 725 Q390 830 330 1060 M420 725 Q450 830 510 1060" fill="none" stroke="{stripe}" stroke-width="70" stroke-linecap="round" opacity="0"/>')
    o.append(f'<path d="M380 728 Q330 860 250 980 L300 1000 Q380 880 420 760 Q460 880 540 1000 L590 980 Q510 860 460 728 Q420 715 380 728Z" fill="{stripe}" {sw}/>')
    for x in (275,565): o.append(f'<circle cx="{x}" cy="770" r="52" fill="{fur}" {sw}/><circle cx="{x}" cy="770" r="22" fill="{stripe}"/>')
    # sleeping eyes and nose
    for x in (330,510): o.append(f'<path d="M{x-40} 900 Q{x} 935 {x+40} 900" fill="none" stroke="{line if line!="#f6ecd8" else "#1d1a26"}" stroke-width="16" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="420" cy="1010" rx="46" ry="34" fill="{nose}" {sw}/>')
    o.append(f'<ellipse cx="300" cy="975" rx="30" ry="18" fill="#ff8a9a" opacity=".7"/><ellipse cx="540" cy="975" rx="30" ry="18" fill="#ff8a9a" opacity=".7"/>')
    # little paw holding a cocoa mug? no, a tiny plug
    o.append(f'<path d="M600 1200 Q700 1420 900 1460" fill="none" stroke="{line}" stroke-width="16" stroke-linecap="round"/><rect x="890" y="1430" width="80" height="60" rx="12" fill="{blanket2}" {sw}/><path d="M970 1445 h40 M970 1475 h40" stroke="{line}" stroke-width="14" stroke-linecap="round"/>')
    o.append(T(750,1700,"UNTIL JANUARY",150,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-26.svg","w").write(make())
open("night-shift-26-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#2a8a3a"))
