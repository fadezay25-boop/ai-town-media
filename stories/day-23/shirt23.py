# Night Shift day 23: a sleepy cat curled in an open gift box. Text: BEST GIFT / THE BOX
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ff7a5a"):
    box="#3f7fd0"; boxd="#2c5fa8"; rib="#f2c24a"; cat="#f0a85a"; catd="#c87a34"
    o=[]
    T=lambda x,y,t,s,f: f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" stroke="{line}" stroke-width="0" text-anchor="middle" letter-spacing="6">{t}</text>'
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    # stars
    for x,y,r in ((260,420,22),(1250,380,26),(1180,620,16),(320,700,14),(760,300,18)):
        o.append(f'<path d="M{x} {y-r*2} L{x+r*.5} {y-r*.5} L{x+r*2} {y} L{x+r*.5} {y+r*.5} L{x} {y+r*2} L{x-r*.5} {y+r*.5} L{x-r*2} {y} L{x-r*.5} {y-r*.5}Z" fill="{rib}"/>')
    o.append(T(750,560,"BEST GIFT:",150,ink))
    # open lid tilted behind
    o.append(f'<g transform="rotate(-14 1100 820)"><rect x="880" y="760" width="460" height="110" rx="16" fill="{boxd}" {sw}/><rect x="1080" y="760" width="70" height="110" fill="{rib}" {sw}/></g>')
    # cat curled sleeping, peeking over box rim
    o.append(f'<ellipse cx="750" cy="1000" rx="300" ry="150" fill="{cat}" {sw}/>')
    o.append(f'<path d="M520 960 Q470 880 560 860 Q620 860 640 930" fill="{cat}" {sw}/>')  # tail tip
    o.append(f'<circle cx="760" cy="900" r="150" fill="{cat}" {sw}/>')
    o.append(f'<path d="M650 810 L660 690 L740 770Z" fill="{cat}" {sw}/><path d="M870 810 L860 690 L780 770Z" fill="{cat}" {sw}/>')
    o.append(f'<path d="M672 790 L676 730 L716 770Z" fill="{accent}"/><path d="M848 790 L844 730 L804 770Z" fill="{accent}"/>')
    o.append(f'<path d="M690 900 Q715 925 740 900" fill="none" {sw}/><path d="M780 900 Q805 925 830 900" fill="none" {sw}/>')
    o.append(f'<path d="M748 940 L772 940 L760 954Z" fill="{accent}"/><path d="M760 954 Q745 975 728 966 M760 954 Q775 975 792 966" fill="none" stroke="{line}" stroke-width="10" stroke-linecap="round"/>')
    for s in (-1,1): o.append(f'<path d="M{760+s*70} 950 L{760+s*170} 935 M{760+s*70} 965 L{760+s*170} 975" stroke="{line}" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<path d="M640 1010 Q700 990 760 1010 Q820 990 880 1010" fill="{cat}" {sw}/>')  # paws on rim
    for x in (690,830): o.append(f'<ellipse cx="{x}" cy="1012" rx="52" ry="30" fill="{cat}" {sw}/>')
    # stripes
    o.append(f'<path d="M720 770 Q760 790 800 770 M705 800 Q760 825 815 800" fill="none" stroke="{catd}" stroke-width="14" stroke-linecap="round"/>')
    # box front
    o.append(f'<rect x="400" y="1010" width="700" height="420" rx="22" fill="{box}" {sw}/>')
    o.append(f'<rect x="715" y="1010" width="70" height="420" fill="{rib}" {sw}/>')
    o.append(f'<rect x="400" y="1180" width="700" height="60" fill="{rib}" {sw}/>')
    o.append(f'<path d="M750 1030 Q640 940 600 1020 Q640 1070 750 1030 Q860 940 900 1020 Q860 1070 750 1030Z" fill="{rib}" {sw}/>')
    o.append(f'<text x="750" y="1660" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="180" fill="{accent}" text-anchor="middle" letter-spacing="10">THE BOX</text>')
    # zzz
    o.append(T(1010,760,"z",90,ink)); o.append(T(1080,690,"z",70,ink)); o.append(T(1135,635,"z",54,ink))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-23.svg","w").write(make())
open("night-shift-23-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#e0502a"))
