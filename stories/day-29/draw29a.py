import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../artkit']
from artkit import *
from beats29a import BEATS,SERIES,TITLE
import json,random
# cast: Maya (yellow beanie, teal hoodie), Uncle Ray (red cap, purple PARTY apron, black mustache), Mrs. Ortiz (white baker hat, pink coat, gray braids)
def maya(x,y,s=.8,**k): return person(x,y,s,hat="#ffd84a",hatband="#e0a020",coat="#2ab0a8",skin="#c88a5a",**k)
def ray(x,y,s=1.0,**k):
    o=person(0,0,1,hat="#e0383a",cap=True,coat="#7a4fd0",skin="#e8b890",mustache="#2a1c18",**k)+T(0,-120,"PARTY",19,"#ffd84a",sw=0)
    return G(o,x,y,s)
def ortiz(x,y,s=1.0,**k):
    o=person(0,0,1,hat="#f4f4f4",coat="#ff8aa8",skin="#a86a40",braids=True,hair="#c8c8d0",**k)
    return G(o,x,y,s)
BC=["#e0483a","#ffd84a","#3a7ae0","#ff8a2a","#3ac06a","#c86ad0","#ff6aa8"]
def balloon(x,y,r=42,c="#e0483a",string=120,sw=5):
    return L(x,y+r,x+random.Random(int(x+y)).randint(-20,20),y+r+string,"#e8e8e8",3)+EL(x,y,r*.85,r,c,sw)+P(f"M{x-6} {y+r} l6 12 l6 -12Z",c,3)+EL(x-r*.3,y-r*.35,r*.18,r*.28,"#fff",o=.45)
def bunch(x,y,n=6,seed=1,r=40):
    g=random.Random(seed);return ''.join(balloon(x+g.randint(-80,80),y+g.randint(-60,60),r,g.choice(BC),160) for _ in range(n))
def ceiling(): return R(-10,-10,1100,90,"#2c2a3a")+''.join(R(x,30,160,18,"#fff3b0",8,3) for x in(80,460,840))
def floor(y=760): return R(-10,y,1100,1100-y,"#3a2f4a")+''.join(R(x,y+((x//90)%2)*40,90,40,"#4a3d5c",0,0) for x in range(0,1100,90))
def shelf(x,y,w,h=420,seed=1,rows=4):
    r=random.Random(seed);o=R(x,y,w,h,"#c8cdd6",8,6)
    for i in range(rows):
        yy=y+30+i*(h-40)/rows; base=yy+(h-40)/rows-26; o+=R(x+10,base,w-20,14,"#8a8f9a",3,3)
        xx=x+18
        while xx<x+w-50:
            k=r.random();c=r.choice(BC)
            if k<.4: o+=R(xx,base-60,40,60,c,6,3)+R(xx+8,base-48,24,10,"#fff",3,0)
            elif k<.7: o+=P(f"M{xx} {base} L{xx+20} {base-70} L{xx+40} {base}Z",c,3)+C(xx+20,base-72,7,"#fff",2)
            else: o+=R(xx,base-34,46,34,c,4,3)+L(xx+23,base-34,xx+23,base,"#fff",3)
            xx+=50
    return o
def window(x,y,w=520,h=380,shutter=0):
    o=R(x-14,y-14,w+28,h+28,"#7a8290",8,6)+R(x,y,w,h,"#141a30",4,4)+R(x,y,w,h,"#cfeeff",4,0,o=.1)
    if shutter: o+=''.join(R(x,y+i*28,w,26,"#8a8f9a",2,2) for i in range(int(h*shutter/28)))
    return o
def sign(x,y,t,c="#e0383a",w=300): return R(x-w/2,y-40,w,76,c,14,5)+T(x,y+12,t,40,"#fff",sw=0)
def card(x,n,t,c): return R(x,600,440,170,c,26,8)+T(x+220,672,n,62,"#fff",sw=9)+T(x+220,744,t,32,"#fff",sw=9)
def confetti(n=40,seed=3,y0=0,y1=1080):
    g=random.Random(seed);return ''.join(R(g.randint(0,1080),g.randint(y0,y1),14,8,g.choice(BC),2,0) for _ in range(n))
def firework(x,y,r,c):
    return ''.join(L(x,y,x+r*math.cos(a*math.pi/6),y+r*math.sin(a*math.pi/6),c,8) for a in range(12))+C(x,y,14,"#fff")
def store_bg(c="#3a3350"): return R(-10,-10,1100,1100,c)+ceiling()+floor(760)
S=[]
# 1 Maya blows up balloons; one pops; faces at window
b=store_bg()+window(520,240,520,380)+crowd([(640,700,.42),(780,690,.4),(920,705,.42)],seed=4)+sign(780,190,"PARTY TIME","#c86ad0")
b+=bunch(220,360,7,1)+maya(250,1010,.85,pose="hold",mood="shock",look=12)+''.join(L(380+i*20,520,420+i*34,480-i*10,"#ffd84a",6) for i in range(4))+T(400,470,"POP!",64,"#ffd84a",-8,sw=11)
S.append(b)
# 2 shutter down, they press on glass, car alarm away
b=store_bg("#2a2840")+window(200,220,680,420,.55)+crowd([(330,700,.5),(540,690,.48),(750,700,.5)],seed=5)
b+=ray(260,1060,1.0,pose="pull",mood="brave",look=10)+maya(760,1060,.8,pose="hug",mood="worry",look=-10)+T(540,200,"LISTENING",60,"#ff9a7a",sw=11)
S.append(b)
# 3 the rule: shelves of poppers and crackers
b=store_bg()+shelf(-20,260,520,480,2)+shelf(580,260,520,480,3)+R(60,790,560,110,"#e0383a",20,6)+T(340,862,"NOTHING POPS",56,"#fff",sw=9)
b+=ray(850,1070,.85,pose="wave",mood="brave",look=-8)+T(540,200,"THEY CHASE POPS",56,"#ffd84a",sw=11)
S.append(b)
# 4 tiptoe through aisle with blanket box, socks
b=store_bg("#302c48")+shelf(-20,300,300,460,6)+shelf(800,300,300,460,7)+P("M280 300 L800 300 L700 760 L380 760Z","#4a4460")+bunch(540,300,5,9,34)
b+=maya(430,1040,.8,pose="hold",mood="worry",look=10)+R(500,860,150,90,"#a07a4a",8,5)+R(490,840,170,40,"#5a7ad0",10,4)+EL(380,1050,26,12,"#ff8aa8",3)+EL(470,1050,26,12,"#ff8aa8",3)
b+=R(760,940,90,50,"#f4f4f4",14,4)+R(860,940,90,50,"#f4f4f4",14,4)+T(540,200,"LIKE MICE",60,"#ffd84a",sw=11)
S.append(b)
# 5 clock cake, cheese puffs
b=store_bg("#3a2c40")+R(140,680,800,60,"#8a6a4a",10,6)+C(540,560,150,"#ffe0ea",6)+C(540,560,118,"#fff",4)+''.join(L(540+100*math.cos(a*math.pi/6),560+100*math.sin(a*math.pi/6),540+112*math.cos(a*math.pi/6),560+112*math.sin(a*math.pi/6),K,6) for a in range(12))
b+=L(540,560,540,470,K,10)+L(540,560,540,480,K,6)+R(220,580,110,100,"#ff8a2a",10,5)+T(275,640,"PUFFS",22,"#fff",sw=0)+R(760,600,110,80,"#3ac06a",10,5)
b+=ray(300,1060,.9,pose="hold",mood="happy",look=8)+maya(800,1060,.78,pose="hold",mood="happy",look=-8)+T(540,200,"CUT AT TWELVE",56,"#ffd84a",sw=11)
S.append(b)
# 6 the net of gold balloons on the ceiling
b=R(-10,-10,1100,1100,"#241f36")+''.join(balloon(60+i*82+(j%2)*40,90+j*70,36,"#f3cf6b",0,4) for j in range(4) for i in range(13))
b+=''.join(L(x,40,x+40,360,"#e8e8e8",3,o=.6) for x in range(0,1100,80))+P("M0 360 Q540 420 1080 360",sw=8,s="#e8e8e8")+L(960,360,960,900,"#c8a070",12)
b+=floor(820)+maya(820,1060,.8,pose="up",mood="shock",look=0)+T(400,560,"ONE ROPE HOLDS THEM ALL",44,"#ffd84a",sw=11)
S.append(b)
# 7 back door knock, Mrs. Ortiz with flashlight and bread
b=R(-10,-10,1100,1100,"#1e1c2c")+R(-10,760,1100,400,"#3a3a46")+R(380,240,320,520,"#6a4a3a",10,8)+C(650,520,14,"#ffd84a",3)+P("M540 400 L1000 220 L1000 640Z","url(#beam)",o=.6)
b+=ortiz(540,1000,1.0,pose="hold",mood="worry",look=-10)+EL(470,840,60,36,"#d8a050",4)+L(440,830,500,830,"#8a5a2a",4)+ray(160,1060,.95,pose="down",mood="shock",look=12)+maya(900,1060,.78,pose="down",mood="shock",look=-12)
b+=T(540,180,"THREE SOFT TAPS",56,"#ffd84a",sw=11)
S.append(b)
# 8 Mrs. Ortiz explains fireworks on a timer (flyer)
b=store_bg("#2e2a44")+R(560,220,440,440,"#f4f4f4",14,6)+T(780,300,"NEW YEAR'S",40,"#1d2440",sw=0)+T(780,350,"FIREWORKS",40,"#e0383a",sw=0)+firework(700,470,70,"#ff6aa8")+firework(870,460,60,"#3a7ae0")+T(780,620,"12:00 AM",44,K,sw=0)
b+=ortiz(330,1060,1.0,pose="point",mood="worry",look=14)+maya(170,1060,.74,pose="ears",mood="shock",look=12)+T(540,180,"ON A TIMER",60,"#ff9a7a",sw=11)
S.append(b)
# 9 streets packed, all facing the park
b=R(-10,-10,1100,620,"url(#sky)")+stars(40,400,7)+R(-10,560,1100,560,"#2c2c3c")+''.join(R(x,320,140,240,"#3a3456",4,4)+R(x+30,360,30,40,"#ffd25a",3,0,o=.7) for x in(0,700,880))+L(400,360,400,560,"#5a5f6a",12)+C(400,350,30,"#fff3b0",4)
b+=T(820,300,"PARK",36,"#3ac06a",sw=8)+crowd([(150,900,.42),(300,880,.4),(450,920,.44),(600,870,.4),(760,900,.42),(910,880,.4),(230,1040,.5),(520,1050,.5),(820,1040,.5)],seed=12)+T(540,180,"WAITING FOR THE SHOW",50,"#ffd84a",sw=11)
S.append(b)
# 10 Ray looks up at the net, plan
b=R(-10,-10,1100,1100,"#241f36")+''.join(balloon(80+i*90+(j%2)*45,100+j*72,38,"#f3cf6b",0,4) for j in range(3) for i in range(12))+P("M0 300 Q540 360 1080 300",sw=8,s="#e8e8e8")
b+=floor(800)+ray(360,1070,1.05,pose="up",mood="brave",look=0)+maya(700,1070,.8,pose="hug",mood="worry",look=-12)+T(540,520,"POP THEM ALL AT ONCE?",48,"#ffd84a",sw=11)
S.append(b)
# 11 choice: 11:59, Maya holds the rope
b=R(-10,-10,1100,1100,"#1c1a2c")+''.join(balloon(60+i*82,90+(i%2)*40,34,"#f3cf6b",0,4) for i in range(13))+L(540,140,540,600,"#c8a070",12)+R(380,200,320,110,"#141428",14,6)+T(540,282,"11:59",80,"#ff5a5a",sw=0)
b+=card(70,"1","POP AND PULL","#c43c3c")+card(570,"2","STAY QUIET","#2f6a9a")+maya(540,1070,.82,pose="up",mood="brave",look=0)+ortiz(220,1070,.9,pose="down",mood="worry",look=12)+ray(860,1070,.95,pose="down",mood="brave",look=-12)
S.append(b)
S=[wrap(x) for x in S]
if __name__=="__main__":
    assert len(S)==len(BEATS)
    sheet(S,"sheetA.png",4,360)
    json.dump({"theme":"scary","tag":"ZOMBIE OUTBREAK","series":SERIES,"title":TITLE,"outro":"Pop the balloons or stay quiet? Comment 1 or 2","text":" ".join(t for _,t in BEATS),"beats":[{"label":l,"text":t,"svg":s} for (l,t),s in zip(BEATS,S)],"audio":sys.argv[1] if len(sys.argv)>1 else None},open("party-store.json","w"))
