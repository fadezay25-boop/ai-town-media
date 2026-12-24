# Night Shift day 25: a wide-eyed tarsier clinging to a branch, blowing a New Year noisemaker. Text: MIDNIGHT IS / MY MORNING
def make(line="#f6ecd8", ink="#f6ecd8", accent="#ffd24a"):
    body="#b07a52"; belly="#e8c49a"; wing="#8a5a3a"; beak="#ff9a3a"; hat="#ff5a7a"; branch="#b07a4a"
    sw=f'stroke="{line}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"'
    T=lambda x,y,t,s,f,r=0: f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" font-family="DejaVu Sans,Arial,sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" letter-spacing="6">{t}</text>'
    o=[T(750,330,"MIDNIGHT IS",160,ink,-3)]
    # confetti
    for x,y,r,c in ((250,560,20,accent),(1260,520,18,hat),(1320,1100,16,accent),(190,1080,18,hat),(330,800,12,belly),(1200,820,14,accent)):
        o.append(f'<rect x="{x-r}" y="{y-r/2}" width="{r*2}" height="{r}" rx="4" transform="rotate({x%60-30} {x} {y})" fill="{c}"/>')
    # branch
    o.append(f'<path d="M260 1380 Q750 1330 1240 1390 L1240 1440 Q750 1390 260 1440Z" fill="{branch}" {sw}/>')
    o.append(f'<path d="M1080 1385 Q1150 1300 1230 1290 Q1200 1350 1110 1395" fill="#5aa86a" {sw}/>')
    # body
    o.append(f'<path d="M560 1380 Q470 1150 520 930 Q560 720 750 710 Q940 720 980 930 Q1030 1150 940 1380Z" fill="{body}" {sw}/>')
    o.append(f'<path d="M620 1360 Q580 1180 620 1030 Q750 960 880 1030 Q920 1180 880 1360Z" fill="{belly}" {sw}/>')
    # wings
    o.append(f'<path d="M560 1080 Q470 1250 540 1370" fill="none" stroke="{line}" stroke-width="80" stroke-linecap="round"/><path d="M560 1080 Q470 1250 540 1370" fill="none" stroke="{body}" stroke-width="52" stroke-linecap="round"/>')
    for dx in (-30,0,30): o.append(f'<circle cx="{540+dx}" cy="1392" r="22" fill="{belly}" {sw}/>')
    o.append(f'<path d="M940 1080 Q1000 1040 1050 990" fill="none" stroke="{line}" stroke-width="80" stroke-linecap="round"/><path d="M940 1080 Q1000 1040 1050 990" fill="none" stroke="{body}" stroke-width="52" stroke-linecap="round"/>')
    # ear tufts
    o.append(f'<ellipse cx="540" cy="740" rx="95" ry="120" transform="rotate(-25 540 740)" fill="{body}" {sw}/><ellipse cx="540" cy="745" rx="50" ry="72" transform="rotate(-25 540 745)" fill="{hat}" opacity=".55"/>')
    o.append(f'<ellipse cx="960" cy="740" rx="95" ry="120" transform="rotate(25 960 740)" fill="{body}" {sw}/><ellipse cx="960" cy="745" rx="50" ry="72" transform="rotate(25 960 745)" fill="{hat}" opacity=".55"/>')
    o.append(f'<ellipse cx="750" cy="890" rx="250" ry="200" fill="{body}" {sw}/>')
    # giant eyes, wide awake
    for x in (630,870):
        o.append(f'<circle cx="{x}" cy="860" r="118" fill="#fff8e0" {sw}/>')
        o.append(f'<circle cx="{x+10}" cy="868" r="70" fill="{line if line!="#f6ecd8" else "#1d1a26"}"/>')
        o.append(f'<circle cx="{x+28}" cy="840" r="20" fill="#fff"/>')
    # beak + noisemaker
    o.append(f'<ellipse cx="750" cy="985" rx="26" ry="16" fill="{wing}" {sw}/>')
    o.append(f'<path d="M760 1000 L1080 940 L1090 990 L770 1030Z" fill="{accent}" {sw}/>')
    o.append(f'<path d="M1085 930 Q1180 900 1200 960 Q1180 1020 1090 1000" fill="{hat}" {sw}/>')
    for i in range(3):
        o.append(f'<path d="M{1230+i*20} {900+i*40} l60 -{20-i*10}" fill="none" stroke="{accent}" stroke-width="14" stroke-linecap="round"/>')
    # feet
    for x in (680,820):
        o.append(f'<path d="M{x-50} 1385 q20 -40 50 0 q30 -40 50 0" fill="{beak}" {sw}/>')
    o.append(T(750,1700,"MY MORNING",158,accent,0))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1800">'+''.join(o)+'</svg>'
open("night-shift-25.svg","w").write(make())
open("night-shift-25-light.svg","w").write(make(line="#1d2440",ink="#1d2440",accent="#e0782a"))
