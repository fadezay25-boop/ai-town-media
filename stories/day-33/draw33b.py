import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats33b import BEATS,SERIES,TITLE,OUTRO
import json
# cast: Lily (yellow beanie, blue hoodie, narrator), Dad Marco (white baker cap + apron, beard-less mustache), Mr. Okafor (green sweater vest, glasses, gray cap)
def lily(x,y,s=.78,**k): return person(x,y,s,hat="#ffd84a",hatband="#d8a81a",coat="#3a7ae0",skin="#f0c49a",**k)
def dad(x,y,s=1.05,**k): return person(x,y,s,hat="#f4f4f4",coat="#f4f4f4",skin="#f0c49a",mustache="#6a3a1a",pants="#3a3d4c",scarf="#ff8a5a",**k)
def okafor(x,y,s=1.0,**k): return person(x,y,s,hat="#8a8f9a",cap=True,coat="#3a8a5a",skin="#6a4028",glasses=True,pants="#4a3a2a",**k)
def shop(warm=True):
    o=R(-10,-10,1100,1100,"#3a2420")+R(-10,-10,1100,60,"#2a1814")
    o+=''.join(R(x,0,60,1100,"#42281f" if (x//60)%2 else "#3a2420") for x in range(-10,1100,60))
    o+=R(-10,800,1100,300,"#c8a070")+''.join(L(x,800,x-80,1100,"#a8804f",4) for x in range(0,1200,120))
    return o
def bread(x,y,s=1,hot=True):
    o=EL(0,0,70,34,"#d88a3a",4)+''.join(P(f"M{dx-14} -20 Q{dx} -34 {dx+14} -20",sw=5,s="#f4c070") for dx in(-30,0,30))
    if hot:o+=''.join(P(f"M{dx} -50 q-12 -24 0 -48 q12 -24 0 -48",sw=5,s="#fff",o=.7) for dx in(-24,24))
    return G(o,x,y,s)
def roll(x,y,s=1): return G(C(0,0,34,"#e8a860",4)+P("M-18 -4 Q0 -22 18 -4 Q0 14 -18 -4",sw=5,s="#b8703a")+P("M-24 -16 Q0 -30 24 -16",sw=8,s="#fff"),x,y,s)
def oven(x,y,s=1,on=True): return G(R(-160,-300,320,300,"#8a8f9a",14,6)+R(-120,-240,240,150,"#2a1c1c" if not on else "#ff8a3a",10,5)+(glow(0,-165,170,"glowr",.6) if on else '')+R(-100,-60,200,20,"#c8cdd6",8,3)+''.join(C(-100+i*50,-270,12,"#ffd84a" if on else "#5a5a5a",3) for i in range(5)),x,y,s)
def window(x,y,w,h,z=(),blinds=False):
    o=R(x-12,y-12,w+24,h+24,"#8a5a3a",8,6)+R(x,y,w,h,"url(#sky)",4,4)+R(x,y+h*.72,w,h*.28,"url(#snowg)")
    if z:o+=crowd(z,seed=int(x)%5+2)
    if blinds:o+=''.join(R(x,y+i*28,w,22,"#e8d8b0",3,2) for i in range(int(h/28)))
    return o
def sack(x,y,s=1): return G(P("M-60 0 Q-70 -120 -40 -150 L40 -150 Q70 -120 60 0Z","#f0e6cc",5)+T(0,-60,"FLOUR",24,"#8a5a3a",sw=0),x,y,s)
def chalk(x,y,w,h,txt,sz=44): return R(x,y,w,h,"#2a3a30",12,10,"#8a5a3a")+''.join(T(x+w/2,y+70+i*(sz+14),t,sz,"#f4f4f4",sw=0) for i,t in enumerate(txt))
def van(x,y,s=1): return G(R(-260,-260,420,200,"#f4f4f4",30,6)+P("M160 -200 L250 -200 L290 -130 L290 -60 L160 -60Z","#f4f4f4",6)+R(180,-190,70,60,"#6ac8e0",8,4)+C(-160,-50,50,K)+C(-160,-50,22,"#c8cdd6")+C(200,-50,50,K)+C(200,-50,22,"#c8cdd6")+T(-50,-160,"BREAD",52,"#d88a3a",sw=0),x,y,s)
S=[]
# 1 frosting rolls, nose on window
b=shop()+window(560,160,440,400,[(780,560,.55)])+R(-10,640,1100,160,"#8a5a3a",0,6)+R(-10,620,1100,30,"#c8cdd6",6,5)
b+=''.join(roll(120+i*90,600,.8) for i in range(5))+lily(260,1060,pose="hold",mood="shock",look=16)+T(300,300,"4 AM",80,"#ffd84a",sw=12)
S.append(b)
# 2 sniffing crowd on Main Street, blinds down
b=shop()+window(80,170,920,460,[(200,620,.55),(340,628,.56),(480,620,.55),(620,630,.56),(760,622,.55),(900,628,.55)])
b+=''.join(P(f"M{x-30} 420 q15 -20 30 0 q15 -20 30 0",sw=5,s="#fff",o=.8) for x in(200,480,760))+R(80,160,920,130,"#e8d8b0",3,3)+''.join(L(80,175+i*28,1000,175+i*28,"#c8b890",3) for i in range(4))
b+=dad(540,1080,pose="pull",mood="brave",look=0)+T(540,110,"THEY WERE SNIFFING",54,"#fff",sw=11)
S.append(b)
# 3 timer dings, back door smoke, they turn
b=shop(False)+oven(300,800,1)+C(300,380,50,"#fff",5)+T(300,330,"DING!",48,"#ffd84a",sw=9)+R(640,200,340,600,"#5a3a2a",8,6)+R(670,230,280,540,"url(#dusk)",4,4)
b+=''.join(P(f"M{520+i*60} 620 q-20 -40 10 -80 q30 -40 0 -80",sw=14,s="#c8cdd6",o=.6) for i in range(3))+crowd([(760,760,.4),(880,770,.42)],seed=3)
b+=dad(520,1070,pose="reach",mood="worry",look=14)+T(540,140,"THEY TURNED AWAY",56,"#ffd84a",sw=11)
S.append(b)
# 4 bread in the alley, Okafor pulled in
b=R(-10,-10,1100,1100,"url(#dusk)")+R(-10,700,1100,400,"url(#snowg)")+R(-10,100,220,700,"#5a3a2a",0,5)+R(870,100,220,700,"#4a2a24",0,5)
b+=bread(540,700,1.4)+crowd([(300,780,.55),(420,760,.52),(660,762,.52),(780,782,.55),(540,860,.58)],seed=5)+T(540,200,"BREAD IN THE ALLEY",54,"#ffd84a",sw=11)
b+=okafor(120,1070,.8,pose="wave",mood="shock",look=10)
S.append(b)
# 5 flour count on chalkboard
b=shop(False)+chalk(120,140,560,420,["9 SACKS","x 30 LOAVES","= 270"],56)+''.join(sack(780+(i%3)*110,800-(i//3)*110,.8) for i in range(9))
b+=okafor(300,1070,pose="point",mood="calm",look=14)+lily(520,1060,.65,pose="hold",mood="happy",look=-10,flip=True)+T(330,650,"270 LOAVES",60,"#ffd84a",sw=12)
S.append(b)
# 6 sleeping on flour sacks, crowd grows
b=shop(False)+oven(920,800,.6)+''.join(sack(160+i*110,900,.9) for i in range(4))+C(260,800,34,"#f0c49a",3)+P("M224 790 Q260 750 296 790Z","#ffd84a",3)+P("M248 808 Q260 816 272 808",sw=4)
b+=window(90,140,500,320,[(170,460,.4),(260,465,.4),(350,460,.4),(440,466,.4),(520,460,.4)])+T(400,740,"Z z z",44,"#cfeeff",sw=8)+T(480,560,"FIFTY IN THE ALLEY",52,"#ffd84a",sw=11)
S.append(b)
# 7 wind changes, towel in vent
b=shop(False)+R(380,160,320,180,"#8a8f9a",10,6)+''.join(L(400,190+i*30,680,190+i*30,K,6) for i in range(5))+R(420,300,240,110,"#6ac8e0",14,5)
b+=''.join(P(f"M{720+i*40} {220+i*30} q60 -20 120 0 q60 20 120 0",sw=8,s="#c8cdd6",o=.6) for i in range(3))+okafor(380,1070,pose="up",mood="brave",look=0)
b+=T(540,120,"THE WIND CHANGED",60,"#ff8a5a",sw=12)+T(540,520,"WET TOWEL",40,"#fff",sw=9)
S.append(b)
# 8 radio + van plan
b=shop(False)+R(140,300,220,150,"#8a5a3a",20,6)+C(200,375,40,"#2a1c1c",4)+R(250,340,80,40,"#ffd84a",6,3)+L(320,300,360,220,"#c8cdd6",6)+van(700,760,1)
b+=''.join(bread(560+i*90,520,.5) for i in range(4))+dad(200,1080,pose="point",mood="brave",look=14)+T(540,180,"LET THEM FOLLOW THE VAN",48,"#ffd84a",sw=11)
S.append(b)
# 9 bake all night, route on chalkboard
b=shop()+chalk(100,120,880,380,["BAKERY  >  RIVER","> BRIDGE > GYM"],56)+P("M180 420 Q400 360 540 440 T920 400",sw=8,s="#ff8a5a")
b+=''.join(bread(120+i*130,740,.7) for i in range(7))+oven(850,900,.6)+okafor(260,1080,.9,pose="point",mood="calm",look=14)+lily(560,1070,.7,pose="hold",mood="brave",look=10)+T(540,580,"ALL NIGHT",50,"#ffd84a",sw=11)
S.append(b)
# 10 ovens go cold, raw dough
b=shop(False)+oven(300,760,1,False)+oven(780,760,1,False)+T(540,200,"THE OVENS WENT COLD",56,"#cfeeff",sw=11)
b+=''.join(EL(420+i*100,880,44,26,"#f4ead0",4) for i in range(3))+T(540,970,"RAW DOUGH",44,"#fff",sw=9)+dad(120,1090,.8,pose="ears",mood="shock",look=14)
S.append(b)
# 11 choice cards, faces turned
b=R(-10,-10,1100,1100,"url(#sky)")+stars(30,300,6)+R(-10,600,1100,500,"url(#snowg)")+crowd([(160,780,.5),(320,800,.52),(480,790,.5),(640,805,.52),(800,790,.5),(950,800,.52)],seed=16)
b+=R(70,330,440,170,"#2f6a9a",26,8)+T(290,402,"1",62,"#fff",sw=9)+T(290,474,"THROW THE BREAD",28,"#fff",sw=9)
b+=R(570,330,440,170,"#c43c3c",26,8)+T(790,402,"2",62,"#fff",sw=9)+T(790,474,"HIDE IN THE FREEZER",26,"#fff",sw=9)+T(540,258,"WHAT WOULD YOU DO?",52,"#fff",sw=11)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetB.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":OUTRO,"text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("bakery.json","w"))
