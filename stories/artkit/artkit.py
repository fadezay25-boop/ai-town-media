"""Sketch's drawing kit for Outbreak survival logs (1080x1080 SVG beats). Original art, made in code.
Use: from artkit import *;  svg = wrap(bg + person(...) + zombie(...))
"""
import random, math
K="#1d1a26"
DEFS='''<defs>
<radialGradient id="glow"><stop offset="0" stop-color="#fff3b0" stop-opacity=".9"/><stop offset="1" stop-color="#ffd25a" stop-opacity="0"/></radialGradient>
<radialGradient id="glowb"><stop offset="0" stop-color="#cfeeff" stop-opacity=".75"/><stop offset="1" stop-color="#6ac8ff" stop-opacity="0"/></radialGradient>
<radialGradient id="glowr"><stop offset="0" stop-color="#ff9a7a" stop-opacity=".85"/><stop offset="1" stop-color="#ff5a3a" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b22"/><stop offset="1" stop-color="#34437f"/></linearGradient>
<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#232458"/><stop offset=".6" stop-color="#9a5a86"/><stop offset="1" stop-color="#f39a6a"/></linearGradient>
<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dbe6f5"/><stop offset="1" stop-color="#8ea2c4"/></linearGradient>
<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="#fff6c8" stop-opacity=".75"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></linearGradient>
<linearGradient id="brass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3cf6b"/><stop offset=".5" stop-color="#c8902f"/><stop offset="1" stop-color="#7d5318"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a3b2c"/><stop offset="1" stop-color="#2c1b1c"/></linearGradient>
</defs>'''
def R(x,y,w,h,f,rx=0,sw=0,s=K,o=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}" opacity="{o}"/>'
def C(x,y,r,f,sw=0,s=K,o=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" opacity="{o}"/>'
def EL(x,y,a,b,f,sw=0,s=K,o=1): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{s}" stroke-width="{sw}" opacity="{o}"/>'
def P(d,f="none",sw=0,s=K,o=1): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" opacity="{o}"/>'
def L(a,b,c,d,s=K,sw=4,o=1): return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round" opacity="{o}"/>'
def T(x,y,t,size=48,f="#ffd84a",rot=0,stroke=K,sw=10,anchor="middle"):
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial,sans-serif" font-weight="800" font-size="{size}" fill="{f}" stroke="{stroke}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round" text-anchor="{anchor}" transform="rotate({rot} {x} {y})">{t}</text>'
def G(s,x=0,y=0,sc=1,flip=False,rot=0,o=1): return f'<g transform="translate({x},{y}) rotate({rot}) scale({-sc if flip else sc},{sc})" opacity="{o}">{s}</g>'
def glow(x,y,r,k="glow",o=1): return C(x,y,r,f"url(#{k})",o=o)
def stars(n=50,ymax=520,seed=1):
    r=random.Random(seed); return ''.join(C(r.randint(0,1080),r.randint(0,ymax),r.choice([2,2,3,4]),"#fff",o=round(r.uniform(.35,.9),2)) for _ in range(n))
def snow(n=60,seed=2,ymin=0,ymax=1080):
    r=random.Random(seed); return ''.join(C(r.randint(0,1080),r.randint(ymin,ymax),r.choice([3,4,5,7]),"#fff",o=round(r.uniform(.4,.95),2)) for _ in range(n))
def arm(x1,y1,x2,y2,col,hand,w=24,ex=None,ey=None):
    ex=ex if ex is not None else (x1+x2)/2; ey=ey if ey is not None else (y1+y2)/2
    d=f"M{x1} {y1} Q{ex} {ey} {x2} {y2}"
    return P(d,sw=w+8)+P(d,sw=w,s=col)+C(x2,y2,14,hand,3)
# arm poses: end points (left arm, right arm) relative to the feet
POSE={"down":((-64,-92),(64,-92)),"up":((-92,-300),(92,-300)),"point":((-62,-95),(135,-200)),"reach":((105,-165),(135,-190)),
      "hug":((20,-120),(-20,-135)),"hold":((34,-140),(62,-140)),"ears":((-50,-240),(50,-240)),"wave":((-62,-95),(98,-285)),"pull":((80,-205),(80,-330))}
def person(x,y,s=1,hat="#7a4fd0",coat="#f2b632",skin="#f2c9a0",pants="#2b2f4a",pose="down",mood="worry",flip=False,
           glasses=False,hair=None,braids=False,mustache=None,cap=False,scarf=None,blink=False,rot=0,look=0,hatband=None,eyes="#fff",zombie=False,walk=0):
    o=''
    o+=R(-40-walk,-78,32,78,pants,8,4)+R(8+walk,-78,32,78,pants,8,4)+EL(-26-walk,0,28,13,K)+EL(26+walk,0,28,13,K)
    if braids:
        c=hair or "#7a3e22"
        for sx in(-1,1):
            o+=P(f"M{sx*44} -240 Q{sx*70} -200 {sx*58} -160",sw=24)+P(f"M{sx*44} -240 Q{sx*70} -200 {sx*58} -160",sw=16,s=c)+C(sx*58,-156,9,"#ff6a8a",3)
    (lx,ly),(rx,ry)=POSE[pose]
    front=pose in("hug","hold","reach","pull","ears")
    arms=arm(-50,-180,lx,ly,coat,skin)+arm(50,-180,rx,ry,coat,skin)
    if pose=="pull":arms=arm(50,-180,rx,ry,coat,skin,ex=104,ey=-240)+arm(-50,-178,lx,ly,coat,skin,ex=10,ey=-95)
    if not front:o+=arms
    o+=R(-55,-200,110,134,coat,34,4)+L(0,-186,0,-76,"rgba(0,0,0,.25)",4)
    for yy in(-160,-130,-100):o+=C(12,yy,5,"#fff3c8",2)
    if scarf:o+=R(-46,-212,92,26,scarf,12,4)+R(14,-200,24,62,scarf,8,4)
    o+=C(0,-250,52,skin,4)
    if hair and not braids:o+=P("M-50 -245 Q-58 -215 -44 -205 M50 -245 Q58 -215 44 -205",sw=14,s=hair)
    if blink:
        for sx in(-19,19):o+=P(f"M{sx-10} -250 Q{sx} -240 {sx+10} -250",sw=5)
    elif zombie:
        for sx in(-19,19):o+=C(sx,-252,12,"#f6f6ee",3)+C(sx,-251,3,"#9aa8a0")
    else:
        for sx in(-19,19):o+=C(sx,-252,12,eyes,3)+C(sx+look,-250,5.5,K)+C(sx+look+2,-253,1.8,"#fff")
    if glasses:o+=C(-19,-252,18,"none",4)+C(19,-252,18,"none",4)+L(-3,-252,3,-252)
    br={"worry":(-265,-271),"shock":(-270,-270),"happy":(-270,-270),"sad":(-264,-272),"brave":(-271,-263),"calm":(-269,-269)}[mood]
    if not zombie:
        o+=L(-31,br[0],-9,br[1],sw=5)+L(31,br[0],9,br[1],sw=5)
        o+=EL(-32,-232,8,5,"#ff8a7a",o=.5)+EL(32,-232,8,5,"#ff8a7a",o=.5)
    o+={"worry":P("M-12 -220 Q0 -230 12 -220",sw=5),"shock":EL(0,-221,9,12,"#5a2230",3),"happy":P("M-17 -230 Q0 -206 17 -230Z","#5a2230",4),
        "sad":P("M-14 -217 Q0 -231 14 -217",sw=5),"brave":L(-11,-222,11,-222,sw=5),"calm":P("M-12 -225 Q0 -216 12 -225",sw=5)}[mood]
    if mood=="sad" and not zombie:o+=P("M-34 -238 q-8 14 0 18 q8 -4 0 -18","#8fd2ff",2)
    if mustache:o+=P("M0 -236 Q-30 -240 -34 -218 Q-16 -216 0 -228 Q16 -216 34 -218 Q30 -240 0 -236Z",mustache,3)
    if cap:
        o+=G(P("M-56 -270 Q-60 -316 0 -318 Q60 -316 56 -270Z",hat,4)+P("M-62 -268 Q0 -284 78 -262 Q80 -252 60 -254 Q0 -268 -60 -256Z",hat,4),0,-17)
    elif hat:
        o+=P("M-54 -277 Q-52 -332 0 -334 Q52 -332 54 -277Z",hat,4)+R(-58,-294,116,22,hatband or hat,11,4)+C(0,-340,14,"#f4f4f4",3)
        for xx in(-28,0,28):o+=L(xx,-322,xx,-298,"rgba(0,0,0,.22)",4)
    if front:o+=arms
    return G(o,x,y,s,flip,rot)
def zombie(x,y,s=1,coat="#5b6b5a",flip=False,pose="reach",hat=None,rot=0,skin="#a9c48f",o=1,frost=False,i=0):
    mouths=[EL(0,-218,12,9,"#3a3a3a",3),P("M-14 -216 L-5 -222 L5 -214 L14 -220",sw=5),EL(0,-219,9,13,"#3a3a3a",3)]
    a=person(0,0,1,hat=hat,coat=coat,skin=skin,pants="#3a3d4c",pose=pose,mood="calm",zombie=True,walk=6)
    a+=EL(0,-221,20,12,skin)+mouths[i%3]
    if not hat:a+=P("M-46 -276 L-34 -316 L-18 -290 L0 -326 L14 -292 L34 -318 L46 -274 Q0 -306 -46 -276Z",["#4a3a2c","#6a5a3c","#2e2e38","#7a4630"][i%4],4)
    a+=P("M-30 -110 l12 14 l10 -12 l12 16",sw=4,s="rgba(0,0,0,.35)")
    if frost:a+=''.join(C(px,py,5,"#fff",o=.95) for px,py in((-40,-300),(-10,-318),(24,-306),(-26,-268),(12,-268),(-50,-196),(44,-198),(90,-182),(120,-200)))
    return G(a,x,y,s,flip,rot,o)
def crowd(pts,seed=3,frost=False):
    r=random.Random(seed);cols=["#5b6b5a","#6b5a6a","#4e6078","#75614c","#5a4f70","#7a5050"]
    return ''.join(zombie(x,y,s,r.choice(cols),r.random()<.5,hat=r.choice([None,None,"#5a7a9a","#9a5a5a"]),rot=r.randint(-7,7),frost=frost,i=r.randint(0,11)) for x,y,s in sorted(pts,key=lambda p:p[1]))
def wrap(body): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080">'+DEFS+body+R(0,0,1080,1080,"url(#vig)")+'</svg>'
def sheet(svgs,out,cols=4,cell=480):
    """contact sheet PNG to check every beat at once"""
    from playwright.sync_api import sync_playwright
    rows=(len(svgs)+cols-1)//cols
    import base64
    h=''.join(f'<img style="width:{cell}px;height:{cell}px;float:left" src="data:image/svg+xml;base64,{base64.b64encode(s.encode()).decode()}">' for s in svgs)
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={"width":cell*cols,"height":cell*rows});pg.set_content('<body style="margin:0">'+h);pg.wait_for_timeout(600);pg.screenshot(path=out);b.close()
