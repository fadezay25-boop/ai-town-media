import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats31a import BEATS,SERIES,TITLE
import json
# cast: Ollie (orange beanie, green hoodie), Dad Marco (red polo, black hair, mustache), Priya (purple hoodie, braids), June (pink helmet, yellow jacket, skates)
def ollie(x,y,s=.74,**k): return person(x,y,s,hat="#ff8a2a",hatband="#d86a1a",coat="#3ac06a",skin="#e8b890",**k)
def dad(x,y,s=1.0,**k): return person(x,y,s,hat=None,coat="#d83a3a",skin="#c8905a",hair="#2a1a14",mustache="#2a1a14",**k)
def priya(x,y,s=.92,**k): return person(x,y,s,hat=None,coat="#7a4fd0",skin="#b87a4a",braids=True,hair="#1a1014",**k)
def june(x,y,s=.8,skates=True,**k):
    o=person(0,0,1,hat="#ff6aa8",cap=True,coat="#ffd84a",skin="#f0c8a0",**k)
    if skates:o+=''.join(R(sx-34,-6,68,22,"#fff",8,4)+C(sx-20,24,10,"#e0483a",3)+C(sx+20,24,10,"#e0483a",3) for sx in(-26,26))
    return G(o,x,y,s)
def ball(x,y,r=40,c="#3a7ae0"): return C(x,y,r,c,5)+C(x-r*.25,y-r*.35,r*.14,K)+C(x+r*.15,y-r*.45,r*.14,K)+C(x+r*.05,y-r*.1,r*.14,K)+C(x-r*.4,y-r*.4,r*.25,"#fff",o=.25)
def pin(x,y,s=1,c="#f4f4f4"): return G(P("M0 -100 Q-16 -100 -14 -76 Q-10 -60 -6 -54 Q-26 -30 -20 0 L20 0 Q26 -30 6 -54 Q10 -60 14 -76 Q16 -100 0 -100Z",c,4)+R(-11,-70,22,7,"#e0483a",2,0),x,y,s)
def alley(dark=False,glow=False):
    wall="#14121e" if dark else "#2a2440"
    o=R(-10,-10,1100,1100,wall)+R(-10,-10,1100,60,"#1a1628")
    if not dark:o+=''.join(R(x,20,140,14,"#ff6aa8",7,0,o=.9) for x in(100,460,820))
    for i,cx in enumerate((180,540,900)):
        o+=P(f"M{cx-70} 520 L{cx+70} 520 L{cx+230} 1100 L{cx-230} 1100Z","#2a2232" if dark else "#c8925a",4)+P(f"M{cx-6} 540 L{cx+6} 540 L{cx+20} 1100 L{cx-20} 1100Z","#000",0,o=.12)
        o+=R(cx-90,430,180,90,"#0c0a14",6,4)+''.join(pin(cx-48+j*32,505,.32,"#9aff8a" if glow else "#f4f4f4") for j in range(4))
        if glow:o+=glow_(cx,480)
    return o
def glow_(x,y): return C(x,y,90,"#9aff8a",o=.12)
def window(x,y,w,h,night=False):
    o=R(x-14,y-14,w+28,h+28,"#6a7280",8,6)+R(x,y,w,h,"url(#sky)" if night else "url(#dusk)",4,4)+R(x,y+h*.62,w,h*.38,"#3a3456",0,0)
    return o
def hill(b=True): return R(-10,-10,1100,1100,"url(#dusk)")+P("M-10 420 Q540 380 1090 700 L1090 1100 L-10 1100Z","url(#snowg)",4)+((R(40,300,260,190,"#2a2440",6,5)+T(170,370,"BOWL",44,"#ff6aa8",sw=0)+R(120,400,100,90,"#ffd25a",4,3)) if b else "")
def card(x,n,t,c): return R(x,330,440,170,c,26,8)+T(x+220,402,n,62,"#fff",sw=9)+T(x+220,474,t,30,"#fff",sw=9)
def van(x,y,s=1): return G(R(-200,-170,400,150,"#e8e0d0",30,6)+R(-180,-150,110,70,"#6ac8e0",10,4)+R(-50,-150,110,70,"#6ac8e0",10,4)+R(80,-150,90,70,"#6ac8e0",10,4)+C(-120,-20,44,"#2a2d3c",6)+C(120,-20,44,"#2a2d3c",6)+C(-120,-20,16,"#c8cdd6",3)+C(120,-20,16,"#c8cdd6",3),x,y,s)
S=[]
# 1 party inside, window shows gray people
b=alley()+window(560,120,480,260)+crowd([(680,370,.3),(780,365,.3),(880,372,.3),(960,366,.3)],seed=2)
b+=''.join(L(px,420,px+10,560,"#fff",2)+EL(px,400,26,32,c,3) for px,c in((90,"#ff6aa8"),(150,"#ffd84a"),(210,"#6ac8e0")))
b+=ball(470,960,44,"#e0483a")+ollie(330,1060,pose="point",mood="shock",look=16)+dad(720,1070,pose="hug",mood="worry",look=10)+T(540,258,"BIRTHDAY PARTIES",56,"#ffd84a",sw=11)
S.append(b)
# 2 ball bounces down the hill, crowd chases
b=hill()+''.join(P(f"M{300+i*120} {470+i*60} q40 -70 80 0",sw=4,s="#fff",o=.6) for i in range(4))+ball(830,760,46,"#3a7ae0")
b+=crowd([(420,700,.5),(540,740,.52),(640,770,.5),(500,640,.46),(700,720,.48)],seed=5)+snow(30,3)+T(540,258,"EVERY ONE RAN AFTER IT",48,"#ffd84a",sw=11)
S.append(b)
# 3 dad chains the doors, priya at shoe counter
b=alley()+R(40,140,420,560,"#6a7280",8,6)+R(60,160,180,520,"url(#dusk)",4,3)+R(260,160,180,520,"url(#dusk)",4,3)+P("M150 420 Q250 470 350 420",sw=14,s="#9aa0aa")+R(220,420,60,60,"#c8902f",8,4)
b+=R(600,520,460,180,"#5a3b2c",10,6)+''.join(R(620+i*110,300,90,60,"#1a1628",6,3)+EL(665+i*110,345,34,14,["#e0483a","#3a7ae0","#3ac06a","#ffd84a"][i],3) for i in range(4))+T(830,600,"SHOES",40,"#ffd84a",sw=0)
b+=dad(300,1060,pose="reach",mood="brave",look=-10,flip=True)+priya(800,1060,pose="point",mood="brave",look=-14,flip=True)+T(540,258,"THEY CHASE WHAT ROLLS",50,"#fff",sw=11)
S.append(b)
# 4 back door ramp, priya rolls a ball, crowd near river
b=R(-10,-10,1100,1100,"url(#sky)")+stars(30,300,6)+R(-10,560,1100,600,"url(#snowg)")+P("M-10 880 Q540 820 1090 900 L1090 1100 L-10 1100Z","#4a78b0",4)+R(-10,300,330,520,"#2a2440",4,5)+R(60,420,170,300,"#ffd25a",4,4,o=.6)
b+=P("M230 720 L700 820 L700 840 L230 760Z","#8a8f9a",4)+ball(600,780,34,"#ffd84a")+crowd([(800,880,.36),(900,890,.36),(980,875,.34),(860,940,.38)],seed=8)
b+=priya(160,800,.8,pose="point",mood="calm",look=14)+T(540,258,"ONE BALL EVERY HOUR",54,"#ffd84a",sw=11)
S.append(b)
# 5 snack counter, nacho machine
b=alley()+R(80,560,920,160,"#e0483a",14,6)+R(120,380,220,200,"#c8cdd6",14,5)+R(150,410,160,90,"#ffb02a",8,3)+T(230,550,"CHEESE",28,K,sw=0)
b+=''.join(P(f"M{460+i*120} 520 q-40 -60 0 -80 q40 20 0 80 M{430+i*120} 480 q60 -20 60 20","none",14,"#c8823a") for i in range(3))
b+=dad(800,1060,pose="hold",mood="happy",look=-10)+ollie(240,1060,pose="ears",mood="happy",look=12)+T(540,258,"PRETZELS AND CHEESE",54,"#ffd84a",sw=11)
S.append(b)
# 6 power out, glow lanes, sleeping on lanes
b=alley(dark=True,glow=True)+''.join(R(x,820,220,70,c,30,4) for x,c in((120,"#4a3a6a"),(440,"#3a4a6a"),(760,"#5a3a4a")))
b+=''.join(C(x,830,30,"#e8b890",3)+P(f"M{x-12} 828 Q{x} 836 {x+12} 828",sw=4) for x in(150,470,790))+T(800,700,"Z z z",44,"#cfeeff",sw=8)+T(540,258,"PINS GLOWING IN THE DARK",46,"#9aff8a",sw=11)
S.append(b)
# 7 skater girl racing down street, crowd behind
b=R(-10,-10,1100,1100,"url(#sky)")+stars(40,320,9)+''.join(R(x,280,200,380,"#2a2a46",4,4)+R(x+60,340,50,60,"#ffd25a",3,0,o=.5) for x in(-20,300,640,900))+R(-10,660,1100,440,"#3a3d4c")+''.join(R(x,860,90,14,"#ffd84a",4) for x in range(40,1080,180))
b+=''.join(L(700+i*20,620+i*40,840+i*20,620+i*40,"#fff",5,o=.6) for i in range(4))+june(600,900,.85,pose="up",mood="shock",look=-10)
b+=crowd([(820,920,.5),(940,930,.5),(1010,900,.46),(880,860,.44)],seed=11)+T(540,258,"WHEELS IN THE DARK",54,"#ffd84a",sw=11)
S.append(b)
# 8 june inside, skates off beside her
b=alley(dark=True)+R(200,820,680,60,"#5a3b2c",10,5)+june(540,1000,.85,skates=False,pose="hug",mood="sad",look=0)
b+=''.join(R(sx-40,950,80,26,"#fff",8,4)+C(sx-24,986,11,"#e0483a",3)+C(sx+24,986,11,"#e0483a",3) for sx in(820,920))+ollie(220,1060,pose="down",mood="worry",look=12)
b+=T(540,258,"SHE TOOK THEM OFF",56,"#ffd84a",sw=11)
S.append(b)
# 9 dad counts balls on rack: 9
b=alley()+R(120,600,600,140,"#6a7280",14,6)+''.join(ball(180+i*62,580-(i%2)*8,30,["#e0483a","#3a7ae0","#3ac06a","#ffd84a","#ff6aa8"][i%5]) for i in range(9))
b+=T(420,500,"9",120,"#fff",sw=12)+window(760,300,260,200,True)+van(890,490,.5)+priya(880,1060,pose="point",mood="brave",look=-14,flip=True)+dad(380,1080,pose="hold",mood="worry",look=10)
b+=T(540,258,"NINE BALLS LEFT",58,"#ffd84a",sw=11)
S.append(b)
# 10 all nine roll, run to van
b=hill()+''.join(ball(560+i*50,620+i*36,24,["#e0483a","#3a7ae0","#3ac06a","#ffd84a","#ff6aa8"][i%5]) for i in range(9))+crowd([(800,880,.42),(920,900,.42),(1000,860,.4)],seed=13)
b+=van(250,800,.7)+ollie(420,960,.6,pose="up",mood="shock",look=-10)+priya(520,970,.72,pose="point",mood="brave",look=-14,flip=True)+june(620,980,.62,skates=False,pose="reach",mood="shock",look=-10,flip=True)
b+=T(540,258,"RUN FOR THE VAN",58,"#ffd84a",sw=11)
S.append(b)
# 11 choice: tires, crowd turns back
b=hill(False)+crowd([(700,640,.4),(800,660,.4),(900,650,.4),(980,670,.38)],seed=17)+van(380,980,1.3)+C(224,954,76,"none",10,"#ffd84a")+C(536,954,76,"none",10,"#ffd84a")
b+=card(70,"1","DRIVE THE VAN","#2f6a9a")+card(570,"2","RUN ON FOOT","#c43c3c")+T(540,258,"WHAT WOULD YOU DO?",52,"#fff",sw=11)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Drive the van or run on foot? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("bowling-alley.json","w"))
