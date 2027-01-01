import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats32b import BEATS,SERIES,TITLE,OUTRO
import json, random
# cast: Arjun (green beanie, orange hoodie, narrator), Uncle Raj (blue cap + coveralls, mustache), Mrs. Lin (purple coat, glasses, yellow scarf)
def arjun(x,y,s=.78,**k): return person(x,y,s,hat="#3ac06a",hatband="#2a9a52",coat="#ff8a2a",skin="#a86a3a",**k)
def raj(x,y,s=1.0,**k): return person(x,y,s,hat="#2f5a9a",cap=True,coat="#3a6ac0",pants="#3a6ac0",skin="#a86a3a",mustache="#1a1014",**k)
def lin(x,y,s=.92,**k): return person(x,y,s,hat=None,coat="#7a4fd0",skin="#f0c8a0",hair="#1a1014",glasses=True,scarf="#ffd84a",**k)
def spray(x,y0=120,y1=900,seed=1,ice=False,o=1):
    r=random.Random(seed); c="#cfeeff" if ice else "#8fd2ff"
    out=R(x-16,y0-20,32,y1-y0+20,"#8a8f9a",8,5)
    if ice: out+=''.join(P(f"M{x-40+i*16} {y0+20} l8 {r.randint(120,420)} l8 -{r.randint(120,420)}Z","#e8f6ff",3,"#9ac8e8") for i in range(6))+R(x-60,y0,120,y1-y0,"#e8f6ff",10,0,o=.35)
    else: out+=''.join(L(x+r.randint(-60,60),r.randint(y0,y1),x+r.randint(-70,70),r.randint(y0,y1),c,r.choice([4,5,6]),o=round(r.uniform(.4,.9),2)) for _ in range(40))+R(x-70,y0,140,y1-y0,c,20,0,o=.18*o)
    return out
def brush(x,y,h=520,c1="#3a7ae0",c2="#ff6aa8"):
    o=R(x-70,y-h,140,h,c1,40,5)+''.join(R(x-70,y-h+i*40,140,20,c2,10,0,o=.8) for i in range(h//40))+L(x,y-h-40,x,y+10,"#8a8f9a",12)
    return o
def tunnel(lights=True,dark=False):
    o=R(-10,-10,1100,1100,"#1a1e2c" if dark else "#3a4256")+R(-10,-10,1100,110,"#262c3c")
    if lights:o+=''.join(R(x,60,120,20,"#fff3c8",8,0)+glow(x+60,80,120,"glow",.4) for x in(120,480,840))
    o+=R(-10,860,1100,240,"#5a6070")+''.join(R(x,930,60,14,"#3a3d4c",4) for x in range(40,1080,110))+R(-10,980,1100,20,"#ffd84a",0,0,o=.8)
    o+=''.join(T(540,150+0,"",1) for _ in range(0))
    return o
def pickup(x,y,s=1):
    o=R(-260,-150,300,120,"#d83a3a",24,6)+P("M40 -150 L40 -230 Q40 -250 60 -250 L170 -250 Q200 -250 220 -200 L250 -150Z","#d83a3a",6)+P("M70 -230 L160 -230 Q180 -230 196 -200 L205 -160 L70 -160Z","#8fd2ff",4)
    o+=R(40,-150,220,120,"#d83a3a",16,6)+C(-160,-30,46,"#2a2d3c",6)+C(160,-30,46,"#2a2d3c",6)+C(-160,-30,18,"#c8cdd6",3)+C(160,-30,18,"#c8cdd6",3)+R(240,-120,26,20,"#ffd84a",4,3)
    return G(o,x,y,s)
def foam(x,y,n=8,seed=3):
    r=random.Random(seed); return ''.join(C(x+r.randint(-90,90),y+r.randint(-30,30),r.randint(18,36),"#fff",3,"#cfd8e8") for _ in range(n))
def gauge(x,y,r=90,a=30):
    import math
    ex,ey=x+r*.7*math.cos(math.radians(180+a)),y+r*.7*math.sin(math.radians(180+a))
    return C(x,y,r,"#f4f4f4",8)+P(f"M{x-r+16} {y} A{r-16} {r-16} 0 0 1 {x-r*.5} {y-r*.75}",sw=14,s="#e0483a")+P(f"M{x+r*.5} {y-r*.75} A{r-16} {r-16} 0 0 1 {x+r-16} {y}",sw=14,s="#3ac06a")+L(x,y,ex,ey,K,8)+C(x,y,12,K)
S=[]
# 1 chased into tunnel, sprayers come on
b=tunnel()+spray(150,140,880,1)+brush(700,860,500)+crowd([(60,900,.5),(120,940,.5)],seed=2)
b+=arjun(420,1040,pose="up",mood="shock",look=-14,flip=True)+raj(580,1050,pose="pull",mood="brave",look=-10,flip=True)+T(560,220,"THE SPRAYERS CAME ON",50,"#ffd84a",sw=11)
S.append(b)
# 2 zombie jumps back from water
b=tunnel()+spray(520,140,900,4)+zombie(360,980,.8,"#6b5a6a",pose="up",rot=-14,i=2)+T(330,520,"!",110,"#ff5a3a",sw=12)+crowd([(160,960,.6),(260,930,.56)],seed=4)
b+=''.join(C(400+i*30,700+i*20,8,"#8fd2ff") for i in range(5))+arjun(820,1040,pose="point",mood="shock",look=-14,flip=True)+T(540,220,"NOT ONE WOULD CROSS",52,"#ffd84a",sw=11)
S.append(b)
# 3 walls of water both ends, truck in middle
b=tunnel()+spray(90,140,880,5)+spray(990,140,880,6)+pickup(560,920,1.0)+crowd([(-10,880,.4)],seed=5)+zombie(1070,880,.4,flip=True,i=5)
b+=raj(220,1060,.9,pose="hold",mood="brave",look=10)+arjun(900,1060,.7,pose="down",mood="worry",look=-10,flip=True)+foam(560,640,6)+T(540,220,"WATER IN FRONT AND BEHIND",44,"#fff",sw=11)
S.append(b)
# 4 Mrs Lin shares granola + tea
b=tunnel()+pickup(300,900,.9)+R(560,720,420,40,"#8a5a3a",8,5)+R(600,620,60,100,"#c8342a",10,4)+C(630,610,10,"#fff",o=.5)+''.join(R(700+i*80,680,60,40,"#e8a850",8,4) for i in range(3))
b+=P("M620 600 q-10 -40 10 -70 M640 600 q10 -40 -10 -70",sw=5,s="#fff",o=.6)+lin(760,1060,pose="hold",mood="happy",look=-10)+arjun(560,1060,.7,pose="reach",mood="happy",look=10)+raj(960,1070,.9,pose="down",mood="calm",look=-10,flip=True)
b+=T(540,220,"SPLIT THREE WAYS",58,"#ffd84a",sw=11)
S.append(b)
# 5 disco brushes at night
b=tunnel(False,True)+brush(260,880,560,"#3a7ae0","#ff6aa8")+brush(820,880,560,"#ff6aa8","#6ac8e0")+glow(260,500,240,"glowb",.6)+glow(820,500,240,"glowr",.5)
b+=''.join(C(x,y,6,c,o=.8) for x,y,c in((400,300,"#ff6aa8"),(500,420,"#6ac8e0"),(640,280,"#ffd84a"),(700,460,"#9aff8a"),(560,200,"#ff6aa8")))
b+=lin(460,1060,.85,pose="wave",mood="happy",look=10)+raj(640,1060,.9,pose="hug",mood="worry",look=-10,flip=True)+T(540,200,"IT LOOKS LIKE A DISCO",50,"#ffd84a",sw=11)
S.append(b)
# 6 tank on the roof, a third full
b=R(-10,-10,1100,1100,"url(#dusk)")+stars(20,300,3)+R(-10,600,1100,500,"#5a6070")+R(120,560,840,300,"#3a4256",8,6)+T(540,700,"CAR WASH",70,"#6ac8e0",sw=8)+R(360,160,360,400,"#c8cdd6",30,8)
b+=R(380,420,320,120,"#8fd2ff",20,0,o=.9)+''.join(L(360,y,720,y,K,4,o=.5) for y in(293,426))+T(780,300,"2/3",40,"#fff",sw=8)+T(780,440,"1/3",48,"#ffd84a",sw=8)
b+=raj(240,560,.6,pose="point",mood="worry",look=14)+L(160,560,160,880,"#8a8f9a",8)+''.join(L(140,y,180,y,"#8a8f9a",6) for y in range(600,880,40))+T(540,960,"THREE DAYS OF WATER",54,"#ffd84a",sw=11)
S.append(b)
# 7 pressure duty dial, zombies step closer
b=tunnel()+spray(900,160,880,7,o=.5)+crowd([(1000,940,.5),(1060,960,.5)],seed=7)+gauge(400,560,130,40)+T(400,760,"PRESSURE",40,"#fff",sw=8)
b+=arjun(260,1060,.8,pose="reach",mood="worry",look=14)+T(540,220,"A LITTLE CLOSER EACH HOUR",44,"#ffd84a",sw=11)
S.append(b)
# 8 cold wind, puddles crackle, hand on glass
b=R(-10,-10,1100,1100,"#3a4256")+R(140,140,800,560,"#c8cdd6",14,8)+R(170,170,740,500,"url(#sky)",6,4)+R(170,520,740,150,"url(#snowg)")+snow(60,8,170,670)
b+=''.join(P(f"M{x} 600 l30 -20 l20 24 l30 -16",sw=4,s="#fff") for x in(240,480,700))+''.join(P(f"M{x} {y} q60 -20 120 0",sw=6,s="#fff",o=.7) for x,y in((220,260),(560,320),(360,400)))
b+=lin(540,1060,.85,pose="reach",mood="shock",look=0)+T(540,770,"IT GOT COLD",64,"#cfeeff",sw=12)
S.append(b)
# 9 spray freezing into icicles
b=tunnel()+spray(300,140,880,9,ice=True)+spray(780,140,880,10,ice=True)+glow(540,500,300,"glowb",.4)
b+=arjun(540,1060,.78,pose="ears",mood="shock",look=0)+T(540,220,"A WALL OF GLASS",60,"#cfeeff",sw=12)
S.append(b)
# 10 zombie foot on ice
b=tunnel(dark=True)+R(-10,860,1100,240,"#cfeeff",0,0,o=.8)+spray(540,140,880,11,ice=True)+zombie(300,970,.9,"#4e6078",pose="reach",i=4)+crowd([(120,940,.6),(60,980,.62)],seed=11)
b+=P("M280 980 l40 -10 l30 10",sw=6,s="#fff")+lin(860,1060,.85,pose="hug",mood="shock",look=-14,flip=True)+arjun(720,1060,.7,pose="down",mood="shock",look=-14,flip=True)+T(540,220,"ICE ISN'T WATER",60,"#ffd84a",sw=11)
S.append(b)
# 11 choice
b=tunnel()+spray(980,140,880,12)+spray(90,140,880,13,ice=True)+pickup(560,1000,1.1)+crowd([(40,960,.5)],seed=13)
b+=R(70,330,440,170,"#2f6a9a",26,8)+T(290,402,"1",62,"#fff",sw=9)+T(290,474,"DRIVE THROUGH",34,"#fff",sw=9)
b+=R(570,330,440,170,"#c43c3c",26,8)+T(790,402,"2",62,"#fff",sw=9)+T(790,474,"WAIT FOR THE THAW",28,"#fff",sw=9)+T(540,258,"WHAT WOULD YOU DO?",52,"#fff",sw=11)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":OUTRO,"text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("car-wash.json","w"))
