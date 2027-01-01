import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats32a import BEATS,SERIES,TITLE,OUTRO
import json
# cast: Tessa (teal beanie, yellow hoodie, narrator), Mom Gloria (pink uniform, dark hair), Big Sam (white cook cap + coat, mustache), Benny (red cap, blue coat, small)
def tessa(x,y,s=.8,**k): return person(x,y,s,hat="#2ab8b0",hatband="#1a8a84",coat="#ffd84a",skin="#c8905a",**k)
def mom(x,y,s=.95,**k): return person(x,y,s,hat=None,coat="#ff7aa8",skin="#c8905a",hair="#3a2014",scarf="#fff",**k)
def sam(x,y,s=1.08,**k): return person(x,y,s,hat="#f4f4f4",cap=True,coat="#f4f4f4",skin="#8a5a3a",mustache="#2a1a14",pants="#3a3d4c",**k)
def benny(x,y,s=.62,**k): return person(x,y,s,hat="#e0483a",cap=True,coat="#3a7ae0",skin="#c8905a",**k)
def notes(x,y,n=4,c="#ffd84a",seed=1):
    import random; r=random.Random(seed); o=''
    for i in range(n):
        nx,ny=x+r.randint(-140,140),y+r.randint(-120,60)
        o+=EL(nx,ny,16,12,c,3)+L(nx+14,ny,nx+14,ny-54,c,6)+P(f"M{nx+14} {ny-54} q20 6 22 24",sw=6,s=c)
    return o
def jukebox(x,y,s=1,lit=True):
    o=P("M-120 0 L-120 -260 Q-120 -380 0 -380 Q120 -380 120 -260 L120 0Z","#c8342a",6)+P("M-90 -20 L-90 -250 Q-90 -345 0 -345 Q90 -345 90 -250 L90 -20Z","#ffb02a" if lit else "#6a4a2a",4)
    o+=R(-70,-250,140,90,"#1d1a26",10,4)+''.join(R(-58+i*30,-238,22,66,["#ff6aa8","#6ac8e0","#9aff8a","#ffd84a"][i],4,0,o=.9 if lit else .3) for i in range(4))
    o+=''.join(L(-80,-140+i*26,80,-140+i*26,"#fff3c8",5,o=.7) for i in range(4))+R(-30,-300,60,30,"#1d1a26",8,3)+C(0,-285,8,"#ffd84a")
    if lit:o+=glow(0,-200,230,"glow",.35)
    return G(o,x,y,s)
def window_out(x,y,w,h,z=()):
    o=R(x-12,y-12,w+24,h+24,"#c8cdd6",10,6)+R(x,y,w,h,"url(#dusk)",4,4)+R(x,y+h*.7,w,h*.3,"url(#snowg)")
    o+=crowd(z,seed=int(x)%7+1) if z else ''
    o+=L(x+w/2,y,x+w/2,y+h,"#c8cdd6",10)
    return o
def diner(neon=True):
    o=R(-10,-10,1100,1100,"#3a2a40")+R(-10,-10,1100,70,"#2a1c2c")
    o+=''.join(R(x,y,90,90,"#f4f4f4" if (x//90+y//90)%2==0 else K,0,0) for x in range(-20,1100,90) for y in range(790,1100,90))
    if neon:o+=T(540,130,"DINER",80,"#ff6aa8",sw=6,stroke="#fff")+glow(540,110,260,"glowr",.3)
    return o
def counter(): return R(-10,640,1100,150,"#c8342a",0,6)+R(-10,620,1100,30,"#c8cdd6",6,5)+''.join(L(x,790,x,900,"#c8cdd6",10)+EL(x,790,46,16,"#ff6aa8",4) for x in(160,400,640,880))
def pancakes(x,y,n=4,s=1): return G(EL(0,10,110,22,"#fff",4)+''.join(EL(0,-i*22,84,20,"#e8a850",4) for i in range(n))+P(f"M-40 {-n*22+6} Q0 {-n*22-30} 40 {-n*22+6}","#ffe88a",3)+R(-14,-n*22-30,28,20,"#fff3c8",6,3),x,y,s)
def quarter(x,y,r=26): return C(x,y,r,"#c8cdd6",4)+C(x,y,r*.62,"none",3,"#8a8f9a")
def busstop(x,y,s=1): return G(L(0,0,0,-340,"#8a8f9a",14)+R(-70,-420,140,100,"#3a7ae0",16,5)+T(0,-358,"BUS",46,"#fff",sw=0),x,y,s)
def radio(x,y,s=1,on=True): return G(R(-110,-130,220,130,"#8a5a3a",22,6)+C(-50,-65,40,"#2a1c1c",4)+C(-50,-65,20,"#5a4a3a")+R(20,-100,70,36,"#ffd84a" if on else "#5a5a4a",6,3)+L(60,-130,110,-220,"#c8cdd6",6)+C(70,-30,12,"#c8cdd6",3),x,y,s)
S=[]
# 1 packed diner, man walks into window
b=diner()+window_out(80,200,920,360,[(760,540,.5)])+counter()+pancakes(300,610,4,.8)+pancakes(760,610,3,.7)
b+=tessa(230,1060,pose="point",mood="shock",look=16)+mom(840,1060,pose="hold",mood="worry",look=-10,flip=True)+T(540,330,"NEW YEAR PANCAKES",52,"#ffd84a",sw=11)
S.append(b)
# 2 Sam slams door, faces pressed to glass
b=diner()+window_out(60,200,600,420,[(160,600,.62),(300,610,.64),(440,600,.62),(560,615,.6)])+R(720,170,300,620,"#8a5a3a",10,6)+R(750,200,240,220,"url(#dusk)",4,4)+C(960,480,14,"#ffd84a",4)
b+=sam(700,1070,pose="reach",mood="brave",look=10)+jukebox(210,1060,.55,False)+T(540,300,"THEY PRESSED ON THE GLASS",44,"#fff",sw=11)
S.append(b)
# 3 jukebox plays, zombies sway outside
b=diner()+window_out(60,180,960,380,[(200,540,.5),(340,545,.52),(480,540,.5),(620,548,.52),(760,540,.5),(900,546,.5)])
b+=''.join(P(f"M{x-40} 450 q40 -30 80 0",sw=5,s="#fff",o=.7) for x in(200,480,760))+jukebox(300,1040,.9)+notes(300,560,5)+mom(800,1060,pose="ears",mood="shock",look=-14,flip=True)
b+=T(640,660,"THEY STOPPED",64,"#ffd84a",sw=12)
S.append(b)
# 4 quarters spill from tip jar
b=diner(False)+counter()+R(430,380,220,250,"#cfeeff",30,6,o=.8)+T(540,470,"TIPS",40,"#2a2440",sw=0)+''.join(quarter(300+(i*73)%480,560+(i*37)%70,22) for i in range(22))
b+=benny(760,1060,pose="up",mood="happy",look=-10,flip=True)+tessa(230,1060,pose="point",mood="happy",look=14)+T(540,300,"211 QUARTERS",66,"#ffd84a",sw=12)
S.append(b)
# 5 napkin math, quarter shift
b=diner(False)+R(160,300,520,420,"#fff",18,6)+T(420,400,"211 x 3 min",50,"#2a2440",sw=0)+T(420,490,"= 10 HOURS",58,"#c8342a",sw=0)+P("M220 540 Q420 600 620 540",sw=6,s="#3a7ae0")
b+=sam(850,1060,pose="point",mood="calm",look=-14,flip=True)+jukebox(900,690,.4)+quarter(300,650)+benny(300,1060,.6,pose="hold",mood="brave",look=10)+T(540,220,"THE QUARTER SHIFT",54,"#ffd84a",sw=11)
S.append(b)
# 6 sleeping in booths, crowd swaying in snow
b=diner(False)+window_out(60,140,960,380,[(220,500,.46),(420,505,.46),(620,500,.46),(820,505,.46)])+snow(40,4,140,520)
b+=''.join(R(x,620,300,200,"#c8342a",30,6)+R(x+20,640,260,90,"#ff6aa8",20,4) for x in(60,720))+''.join(C(x,690,30,"#c8905a",3)+P(f"M{x-12} 688 Q{x} 696 {x+12} 688",sw=4) for x in(170,830))
b+=pancakes(540,760,5,.9)+T(840,600,"Z z z",44,"#cfeeff",sw=8)+T(540,930,"SONGS ALL NIGHT",56,"#ffd84a",sw=11)
S.append(b)
# 7 jukebox skips, every head turns
b=diner()+window_out(60,180,960,400,[(200,560,.55),(360,565,.55),(520,560,.55),(680,568,.55),(840,560,.55)])
b+=jukebox(540,1060,.6,False)+T(700,780,"!",120,"#ff5a3a",sw=12)
b+=tessa(230,1060,pose="ears",mood="shock",look=10)+T(540,680,"ONE SECOND OF SILENCE",48,"#fff",sw=11)
S.append(b)
# 8 map plan, radio
b=diner(False)+R(120,220,840,420,"#f4e8c8",18,6)+P("M220 560 L420 420 L620 460 L840 300",sw=10,s="#c8342a")+C(220,560,22,"#ff6aa8",4)+T(230,610,"DINER",34,"#2a2440",sw=0)+busstop(840,420,.5)
b+=''.join(C(440+i*70,480-i*20,14,"#5b6b5a",3) for i in range(5))+radio(540,900,1)+notes(540,700,3,"#9aff8a",3)
b+=mom(200,1060,pose="point",mood="brave",look=14)+sam(880,1070,pose="hold",mood="calm",look=-12,flip=True)+T(540,170,"CARRY THE MUSIC",56,"#ffd84a",sw=11)
S.append(b)
# 9 nine quarters, door opens
b=diner(False)+R(620,140,420,660,"#8a5a3a",10,6)+R(650,170,360,600,"url(#dusk)",4,4)+R(650,580,360,190,"url(#snowg)")+crowd([(760,700,.4),(880,710,.42),(960,690,.38)],seed=9)
b+=jukebox(210,760,.55)+''.join(quarter(140+i*30,880,16) for i in range(9))+benny(230,1070,pose="reach",mood="brave",look=10)
b+=tessa(520,1060,pose="hold",mood="brave",look=10)+radio(560,980,.4)+T(540,300,"NINE QUARTERS LEFT",52,"#ffd84a",sw=11)
S.append(b)
# 10 walking through the swaying crowd outside
b=R(-10,-10,1100,1100,"url(#dusk)")+R(-10,620,1100,480,"url(#snowg)")+R(-10,280,360,360,"#3a2a40",6,5)+T(170,340,"DINER",40,"#ff6aa8",sw=0)+R(60,380,220,160,"#ffd25a",4,3,o=.7)+busstop(960,760,.7)+snow(40,6)
b+=crowd([(400,760,.5),(560,740,.48),(760,770,.5),(300,900,.56),(860,900,.56)],seed=12)
b+=tessa(520,980,.62,pose="hold",mood="worry",look=10)+radio(560,912,.28)+mom(620,990,.7,pose="hug",mood="worry",look=10)+benny(440,990,.48,pose="down",mood="shock",look=10)
b+=T(540,220,"STEP. SWAY. STEP.",58,"#ffd84a",sw=11)
S.append(b)
# 11 choice cards
b=R(-10,-10,1100,1100,"url(#sky)")+stars(30,300,5)+R(-10,600,1100,500,"url(#snowg)")+crowd([(160,780,.5),(320,800,.52),(480,790,.5),(640,805,.52),(800,790,.5),(950,800,.52)],seed=15)+busstop(980,1040,.6)
b+=R(70,330,440,170,"#2f6a9a",26,8)+T(290,402,"1",62,"#fff",sw=9)+T(290,474,"SING IT",34,"#fff",sw=9)
b+=R(570,330,440,170,"#c43c3c",26,8)+T(790,402,"2",62,"#fff",sw=9)+T(790,474,"RUN FOR THE BUS",30,"#fff",sw=9)+T(540,258,"WHAT WOULD YOU DO?",52,"#fff",sw=11)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":OUTRO,"text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("diner.json","w"))
