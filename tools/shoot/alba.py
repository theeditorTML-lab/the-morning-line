"""the documentary before the first story: how a newspaper is made. python3 alba.py out spp shot[:frames] ..."""
import sys,os,time,math,random
import numpy as np
from kit import *;import kit,scenes;from kit import _me;from mathutils import Vector
from reel import pose,lerp,SP,RT
TAU=2*math.pi
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
def frak(t,x,y,z,s,v=16,flat=False):
    o=getattr(kit.text,'f',None);kit.text.f='/home/claude/ml3ds/tools/fnt/frak.ttf';q=kit.text(t,x,y,z,s,v,0,flat);kit.text.f=o or '/home/claude/ml3ds/tools/fnt/league.ttf';return q
def typer(x,y,z=.78,rot=0):
    def f():
        prism([(-.25,0),(.25,0),(.21,.19),(-.21,.19)],-.2,.2,mat(24,.25));o=cyl(-.27,.14,.23,.045,.54,mat(18,.3));o.rotation_euler=(0,math.pi/2,0);box(0,.17,.23,.34,.008,.30,240);[box(0,.165,.48-i*.035,.26,.004,.010,70) for i in range(5)];[cyl(-.18+i*.045+(j%2)*.02,-.09-j*.045,.10-.02*j,.014,.02,215,n=8) for i in range(9) for j in range(3)]
    return grp(f,x,y,z,rot)
def lampdesk(x,y,z=.78,on=True):cyl(x,y,z,.11,.03,60);rod((x,y,z),(x,y,z+.42),.012,140);cyl(x,y,z+.38,.20,.15,40,.07);cyl(x,y,z+.375,.10,.03,mat(255,emit=22 if on else 0))
def notepad(x,y,z,rot=0,tilt=-.9):
    def f():box(0,0,0,.13,.015,.19,240);[box(0,-.009,.15-i*.024,.10,.003,.008,80) for i in range(5)]
    return grp(f,x,y,z,(tilt,0,rot))
# ---- the city, on a winter morning
def city(k,n):
    day(3.0,125,215,.8,(-7,-5,5));ground(178,snow=True);street(11,-34,34,seed=3,fl=(3,4),snow=True,lit=0,shops=.7);t=k/n
    [rod((-40,6.2+q,.02),(40,6.2+q,.02),.03,70) for q in(-.7,.7)];tram(7.4-t*8.6,6.2,0,150);rod((-40,6.2,5.2),(40,6.2,5.2),.012,30);lamp(-5.2,3.6);lamp(4.6,3.6)
    r=random.Random(2)
    for i,(x0,y,d,v) in enumerate(((-6.2,2.0,1,30),(-2.4,2.7,1,60),(4.6,1.5,-1,42),(2.6,3.1,-1,96),(-1.0,3.3,-1,72))):
        p=t*TAU*4+i;x=x0+d*t*4.4;folk(x,y,math.pi/2*d,z=.02*abs(math.sin(p)),coat=v,step=1.1*math.cos(p),arms=('down','pocket'),sex='f' if i in(1,3) else 'm',res=.013,hres=.007,head_=dict(hat=('fedora','cloche','cap','scarf','bowler')[i] if i not in(1,) else None,hatv=40,hair=50))
    smoke(-9,14,9,8,1.2,190,.6,.4,2);cam((-1.2,-6.6,3.4),(.4,6.2,3.1),29)
# ---- the reporter at work, in the market
def notes(k,n):
    day(2.8,130,215,.8,(-5,-6,6));ground(165,cob=True);street(9,-20,20,seed=12,fl=(2,3),lit=0,shops=.8);t=k/n*TAU
    cart(1.7,1.7,.25);[loaf(1.25+(i%4)*.24,1.55+(i//4)*.2,1.02,.3*i) for i in range(8)];crowd([(-3.3,3.6),(-2.3,4.2),(-1.2,4.6),(3.2,4.0),(4.1,3.4),(.2,4.9)],6,0,1.4,res=.016,hres=.0075)
    w=.012*math.sin(t*4);man(-.42,.55,.62,coat=58,arms=(((-.05,-.10,-.25),(.07,-.31,-.20)),((.05,-.12,-.25),(-.06+w,-.32,-.15+.4*w))),hd=dict(hat='fedora',hatv=62,mous=0,skin_=205),nod=.24+.03*math.sin(t),turn=.12)
    c,s=math.cos(.62),math.sin(.62);P=lambda a,b:(-.42+a*c-b*s,.55+a*s+b*c);x,y=P(-.075,-.40);notepad(x,y,1.15,.62,-.75);a=P(.10+w,-.38);b=P(.02+w,-.44);rod((*a,1.34),(*b,1.24),.007,230)
    woman(.62,.45,-.72,coat=120,arms=('fold',((.05,-.16,-.20),(.02,-.36,-.02+.07*math.sin(t)))),apron=225,hd=dict(hat='scarf',scarfv=185,mouth=.3,old=1),nod=.04*math.sin(t*2),turn=.06*math.sin(t));cam((.15,-2.35,1.55),(.12,.7,1.32),40,4.5,(0,.55,1.4))
# ---- the photograph: he was there. who looks at the guns will see where they point
def gun(x,y,z,rot=0,s=1):
    def f():rod((.2,0,1.0),(-2.6,0,1.75),.13,40,14);rod((-2.5,0,1.72),(-2.75,0,1.79),.17,34,14);box(.35,0,.75,.9,.5,.5,48);prism([(-.75,0),(.75,0),(.6,1.3),(-.6,1.3)],-.05,.05,58,rot=math.pi/2,loc=(-.35,0,.55));[wheel(0,q,.62,.62,40) for q in(-.62,.62)];[rod((.3,q*.2,.6),(2.6,q*.7,.05),.07,44) for q in(-1,1)]
    return grp(f,x,y,z,rot,s)
def hollin(k,n):
    scenes.bridge();box(-1.5,-5.6,-1.2,12,3.4,1.15,mat(150,.95,noise=.4,scale=3,bump=.6))
    man(-4.05,-5.5,-.35,z=-.05,coat=66,arms=('hold','fold'),hd=dict(hat='fedora',hatv=48,skin_=206),turn=-.12);notepad(-4.32,-5.78,1.12,-.35,-.5)
    # the far bank, the guns on it, the sign of the town
    prism([(-2,-5),(34,-5),(34,2.6),(20,3.4),(10,2.4),(3,.2)],26,34,mat(96,.95,noise=.2,scale=2));[gun(x,25,z,0,1.25) for x,z in((10.2,2.2),(15.2,2.7),(20.2,3.1))]
    prism([(-46,-5),(-8,-5),(-10,-1),(-22,.6),(-46,1)],30,40,mat(110,.95,noise=.2,scale=2));[box(x,31,-.4,w,3,h,v) for x,w,h,v in((-19,2.6,3.0,150),(-15.8,2.2,2.2,128),(-22.6,3,2.4,138),(-12.6,2.4,1.9,146))];box(-17.4,30.5,0,1.1,1.1,5.4,160);prism([(-.8,0),(.8,0),(0,2.4)],-.6,.6,70,loc=(-17.4,30.5,5.4))
    rod((-2.62,-5.2,-.1),(-2.62,-5.2,1.50),.035,60);prism([(-.85,.17),(-.62,0),(.55,0),(.55,.34),(-.62,.34)],-.02,.02,215,loc=(-2.62,-5.25,1.10));kit.text.f='/home/claude/ml3ds/tools/fnt/league.ttf';text('HOLLIN',-2.65,-5.285,1.17,.27,8);cam((-3.05,-9.8,1.35),(-1.95,0,1.45),30)
# ---- the newsroom, late
def newsroom(k,n):
    night(.10);room(92,60,7.5);t=k/n*TAU;[box(x,7.4,1.7,1.5,.05,2.1,mat(60,.2)) for x in(-4,0,4)]
    D=((-1.35,.6,0),(1.25,.9,0),(-2.3,3.0,1),(.1,3.2,1),(2.5,3.1,1))
    for i,(x,y,b) in enumerate(D):
        table(x,y,1.7,.85,v=70);typer(x-.05,y,.78,.0+.1*math.sin(i));[sheetp(x+.58,y-.1+j*.02,.79+j*.004,.24,.32,232,.3*j,.01,7,0,j) for j in range(3)];lampdesk(x-.62,y+.12)
        hd=(dict(hat=None,hair=40,skin_=206),dict(hat='fedora',hatv=60,mous=1),dict(hat=None,hair=120,glasses=1),dict(hat=None,hair=30),dict(hat='cap',hatv=70))[i];q=.05*math.sin(t*2+i*2);z_=.04*math.sin(t*4+i)
        A=(((-.06,-.14,-.25),(.03,-.40,-.24+z_)),((.06,-.14,-.25),(-.03,-.40,-.24-z_)))
        if i==1:A=(A[0],((.10,-.10,.00),(-.02,-.10,.25)))
        man(x,y+.66,.0+q*.5,z=-.36,coat=(215,72,205,96,60)[i],shirt=225,arms=A,hd=hd,nod=.20+q*.4,fine=i<2);
        if i==1:rod((x+.17,y+.52,1.16),(x+.12,y+.50,1.34),.030,14)
    p=k/n;man(-3.6+p*1.0,5.4,math.pi/2,coat=205,arms=('carry','down'),step=math.cos(t*2),fine=False);[(cyl(x,y,2.95,.34,.16,30,.08),light('POINT',(x,y,2.8),(0,0,0),120,.12)) for x,y in((-1.3,1.2),(1.3,1.4),(0,4.0))];light('AREA',(-2.5,-2.2,2.7),(0,1,1),110,1.2);cam((-.35,-2.5,1.95),(.05,2.0,1.05),31)
# ---- the Ministry's stamp
def visa(k,n):
    night(.10);box(0,0,-.1,6,4,.1,mat(64,.4,noise=.35,scale=3));t=k/(n-1);dn=ease((t-.05)/.22)-ease((t-.36)/.2);hit=t>=.26;aw=ease((t-.52)/.44)
    sheetp(-.24,.0,.002,.50,.68,238,.06,.008,13,0,2,title='') ;H=mat(196,.6,noise=.1);SL=mat(30,.9)
    def mark():
        m=mat(40,.9);pts=48
        for r in(.112,.092):[box(math.cos(a)*r,math.sin(a)*r,.0,.016,.006,.002,m,a+math.pi/2) for a in(i/pts*TAU for i in range(pts))]
        [box(math.cos(i/12*TAU)*.066,math.sin(i/12*TAU)*.066,0,.014,.010,.002,m,i/12*TAU) for i in range(12)];box(0,0,0,.150,.030,.002,m);box(0,.030,0,.10,.010,.002,m);box(0,-.030,0,.10,.010,.002,m)
    if hit:grp(mark,-.17,-.14,.021,-.2)
    z=.03+(1-dn)*.42;x,y=-.17+(1-dn)*.20,-.14+(1-dn)*-.02;cyl(x,y,z,.118,.035,mat(20,.4),n=32);cyl(x,y,z+.035,.05,.05,mat(90,.3,noise=.3),.028);cyl(x,y,z+.085,.028,.11,mat(90,.3,noise=.3),.040)
    C_=lambda p0,p1,r,m=H:(rod(p0,p1,r,m,14),ball(*p1,r,m))
    for i in range(4):C_((x+.06,y-.04+.024*i,z+.17-.018*i),(x-.045,y-.045+.02*i,z+.155-.024*i),.0155)
    C_((x+.07,y-.04,z+.16),(x-.02,y-.055,z+.12),.018);C_((x+.16,y-.02,z+.19),(x+.06,y-.005,z+.155),.045);C_((x+.62,y-.10,z+.34),(x+.20,y-.03,z+.205),.075,SL);rod((x+.24,y-.035,z+.21),(x+.19,y-.028,z+.20),.062,235,18)
    # another page goes away, face down on nobody's desk
    a=aw*1.2;sheetp(.42+a,.14+a*.25,.012+.02*(aw>0),.50,.68,236,-.10-.25*aw,.012+.02*aw,12,0,5,photo=True);x2,y2=.72+a-(1-ease((t-.40)/.14))*-.9,.10+a*.25
    for i in range(4):C_((x2-.02,y2+.02+.026*i,.075),(x2-.13,y2+.03+.027*i,.040),.0155)
    C_((x2+.10,y2+.05,.085),(x2,y2+.06,.075),.042);C_((x2+.60,y2+.12,.16),(x2+.14,y2+.06,.095),.072,SL);rod((x2+.18,y2+.065,.10),(x2+.13,y2+.06,.092),.060,235,18)
    lampdesk(-.95,.62,0);light('AREA',(-1.1,.9,1.5),(0,0,0),34,.5);light('AREA',(1.4,-1.2,1.6),(0,0,0),12,1.);cam((.10,-1.05,1.05),(.08,.02,.05),40,6,(-.1,0,.05))
# ---- the editor, always from behind
def bigchair():
    m=mat(34,.35,noise=.2,scale=4);w=mat(52,.35,noise=.3);box(0,.0,.42,.66,.60,.12,m,bev=.04);box(0,.30,.50,.70,.12,.62,m,bev=.05);box(0,.37,.46,.76,.05,.70,w,bev=.02);[box(q*.36,-.02,.66,.08,.56,.06,w,bev=.02) for q in(-1,1)];[box(q*.36,-.22,.48,.06,.06,.2,w) for q in(-1,1)];[ball(q*.33,.37,1.18,.035,170) for q in(-1,1)];[ball(-.28+i*.08,.398,.60+j*.5,.010,190) for i in range(8) for j in(0,1)];cyl(0,.05,.06,.05,.38,40);[box(0,.05,.03,.64,.07,.05,40,rot=q) for q in(0,math.pi/2)]
def office(light_=1,win=70):
    room(84,56,3.2,True);
    for x in(-1.35,1.35):
        box(x,3.14,1.15,1.25,.06,1.75,mat(win,emit=win/255*1.6 if win>120 else .10));[box(x+q*.42,3.09,1.15,.04,.04,1.75,190) for q in(-.75,.75)];box(x,3.09,1.95,1.25,.04,.05,190);box(x,3.06,1.08,1.45,.16,.07,190);[box(x+q*.78,3.0,.9,.26,.10,2.2,mat(44,.9,noise=.2)) for q in(-1,1)]
    box(0,3.14,1.86,.80,.05,.34,30);box(0,3.12,1.88,.76,.05,.30,226);frak('The Morning Line',0,3.09,1.99,.105,16);table(0,1.0,2.7,1.15,v=66);
def seated(paper=False,arms=None,hat=None,turn=0,nod=0,hair=205,coat=58):
    A=arms or ('fold','fold')
    man(0,.04,0,z=-.40,coat=coat,arms=A,hd=dict(hat=hat,hatv=50,hair=hair,old=1),turn=turn,nod=nod)
    for q in(-1,1):rod((q*.10,-.02,.56),(q*.13,-.50,.56),.085,46,14);ball(q*.13,-.50,.56,.085,46);rod((q*.13,-.50,.56),(q*.13,-.52,.10),.065,46,14);box(q*.13,-.60,0,.11,.28,.09,16,bev=.03)
def strips(sel,lift=0):
    for i in range(3):
        l=lift if i==sel else 0;grp(lambda:[box(0,0,0,.66,.15,.006,240),box(0,.022,.006,.56-.08*(i%2),.036,.002,24),box(-.05,-.030,.006,.42+.06*i,.036,.002,24)],-.28+.02*i,1.02+.20*(i-1)-.0-l*.1,.785+l*.12,(.25*l,0,.03*(i-1)))
def editor(k,n):
    night(.10);office(win=46);t=math.sin(k/n*TAU)*.5+.5;grp(bigchair,0,.0,0,math.pi)if False else None
    def f():bigchair();seated(arms=(((-.08,-.18,-.22),(-.02,-.46,-.10)),((.08,-.18,-.20),(.10-.18*t,-.50,-.06+.05*t))),nod=.22,turn=-.10+.22*t)
    grp(f,0,-.05,0,math.pi);strips(1,.4*t);typer(-.92,1.15,.78,.35);lampdesk(.80,1.25);[sheetp(1.05,.85+.01*j,.79+.005*j,.30,.42,232,.12*j,.01,9,0,j) for j in range(6)];light('POINT',(.80,1.20,1.10),(0,0,0),34,.08);light('AREA',(.2,1.5,2.7),(0,.6,.8),60,.8);light('AREA',(-2.4,-2.0,2.5),(0,.2,1),16,1);cam((-.55,-2.45,1.72),(.05,.7,1.18),36,5,(0,0,1.2))
def turn(k,n):
    night(.10);office(win=46);t=k/(n-1);a=math.pi-ease(t*.95)*.92
    def f():bigchair();seated(arms=('fold','fold'),nod=.10,turn=0)
    grp(f,0,-.05,0,a);strips(1,0);typer(-.92,1.15,.78,.35);lampdesk(.80,1.25);[sheetp(1.05,.85+.01*j,.79+.005*j,.30,.42,232,.12*j,.01,9,0,j) for j in range(6)];light('POINT',(.80,1.20,1.10),(0,0,0),34,.08);light('AREA',(.2,1.5,2.7),(0,.6,.8),60,.8);light('AREA',(-2.4,-2.0,2.5),(0,.2,1),10,1);z=ease(t);cam((-.55+.25*z,-2.45+.45*z,1.72-.15*z),(.05,.7-.3*z,1.18+.02*z),36,5,(0,0,1.2))
# ---- today
def morning_():
    dusk(1.0,.42,(3,5,4));office(win=236);typer(-.92,1.15,.78,.35);lampdesk(.80,1.25,on=False);box(0,1.0,.785,.46,.62,.006,246,.05);cyl(.45,.85,.78,.035,.10,mat(170,.1));[light('AREA',(x,2.9,2.1),(x*.3,-.3,.6),95,1.2) for x in(-1.35,1.35)];light('AREA',(-1.6,-2.6,2.2),(0,0,.9),20,1.4)
def gone(k,n):morning_();grp(bigchair,0,-.05,0,math.pi+.42);cam((-.55,-2.45,1.72),(.05,.7,1.18),36,5,(0,0,1.2))
def front():
    """the paper in front of the face: a front page with nothing yet where the headline goes"""
    w,h=.66,.88;N=16;V=[];F=[]
    for j in range(N+1):
        for i in range(N+1):u=i/N-.5;v=j/N-.5;V.append((u*w,.045*math.cos(u*math.pi*1.0)*-1+.010*math.sin(v*7+u*5),v*h))
    for j in range(N):
        for i in range(N):a=j*(N+1)+i;F.append((a,a+1,a+N+2,a+N+1))
    ob(pyd(V,F,True),m=mat(238,.9,noise=.05,scale=6));Y=lambda x:-.045*math.cos(x/w*math.pi)-.016
    def bar(x,z,l,t,v):
        m=max(1,int(l/.05))
        for i in range(m):
            q=x-l/2+l*(i+.5)/m;s=(.045*math.pi/w)*math.sin(q/w*math.pi);box(q,Y(q),z,l/m*1.04,.003,t,v,rot=math.atan(s))
    T='The Morning Line';S_=.098;frak(T,0,-.062-.010,h*.375,S_,14);[bar(0,h*z,w*.92,.005,30) for z in(.355,.345)];
    # the frame of the headline that is not there
    for z in(.318,.105):bar(0,h*z,w*.86,.004,120)
    for q in(-1,1):
        for i in range(16):bar(q*w*.225,h*.068-i*.026,w*.40-(.06 if i%5==4 else 0),.010,120)
def you(k,n):
    morning_();t=k/(n-1);e=ease(t*1.02);a=math.pi*(1-e)+.0;H=((-.10,-.20,-.16),(-.13,-.44,-.02)),((.10,-.20,-.16),(.13,-.44,-.02))
    def f():
        bigchair();seated(arms=H,hat=None,hair=48,coat=74);grp(front,0,-.49,1.04,(-.05,0,0))
        for q in(-1,1):
            for i in range(4):rod((q*.33,-.485,.93+.024*i),(q*.265,-.545,.935+.024*i),.0125,200,8);ball(q*.265,-.545,.935+.024*i,.0125,200)
            rod((q*.30,-.24,.97),(q*.345,-.45,.96),.045,74,12);ball(q*.345,-.47,.965,.042,200)
    grp(f,0,-.05,0,a+.0);cam((-.55+.50*e,-2.45+.10*e,1.72-.45*e),(.05-.05*e,.7-.7*e,1.18-.14*e),36+2*e,5,(0,-.4,1.1))
# ---- the presses
def press_(k,n):
    scenes.press();ro=k/n*TAU/4
    for y,z,rr,d in((1.75,1.25,.42,1),(2.7,1.25,.42,-1),(2.2,2.15,.48,1),(3.2,2.4,.38,-1)):
        for i in range(8):a=i*TAU/8+ro*d;o=box(0,y+math.cos(a)*rr,z+math.sin(a)*rr-.02,4.3,.03,.05,60 if i%2 else 200)
    q=(k/n)
    for i in range(3):o=box(0,1.31-.32*(i+q),.965-.05*(i+q),3.2,.03,.006,70)
    [box(-1.1+j*1.1,1.2-.32*(i+q),.955-.05*(i+q),.62,.16,.006,110) for j in range(3) for i in range(3)]
# ---- the paper reaches the street
def dawn(k,n):
    sky(110,225,.7);key(3.4,(8,-3.4,2.6),1);ground(172,snow=True);street(13,-30,30,seed=7,fl=(3,4),snow=True,lit=.25,shops=.5);t=k/n
    def ki():
        G=70;box(0,0,0,2.5,1.7,.95,G);box(0,.35,.95,2.5,1.0,1.35,44);box(0,-.12,.98,2.1,.04,1.15,mat(255,emit=1.8));box(0,-.02,2.3,3.0,2.3,.14,G);prism([(-1.55,0),(1.55,0),(0,.62)],-1.15,1.15,238,loc=(0,0,2.42));box(0,-1.18,2.02,2.7,.05,.36,40)
        [box(-.95+i*.38,-.88,.18+j*.36,.30,.03,.32,238) for i in range(6) for j in range(2)];[box(-.95+i*.38,-.90,.40+j*.36,.22,.02,.05,40) for i in range(6) for j in range(2)];box(0,-.80,.93,2.6,.42,.06,110);[box(-.8+i*.4,-.80,.99,.30,.32,.09,236) for i in range(5)];frak('The Morning Line',0,-1.21,2.11,.26,232);man(.35,.25,0,z=.12,coat=70,hd=dict(hat='cap',hatv=50),arms='fold',fine=False)
    grp(ki,1.7,2.4,0,-.18)
    def nb():box(0,0,0,.30,.012,.40,240);box(0,-.008,.33,.26,.004,.04,24);box(0,-.008,.24,.24,.004,.05,24);box(0,-.008,.05,.24,.004,.14,120)
    w=math.sin(t*TAU*4);kid(-1.0,1.0,.25,h=1.35,coat=80,arms=('carry','up'),hd=dict(hat='cap',hatv=60,mouth=.7),turn=.2);grp(nb,-.90+.03*w,.78,1.46,(0,.12*w,.2));[grp(lambda:box(0,0,0,.30,.40,.03,232),-1.18,.80,.72+.03*i,0) for i in range(5)]
    folk(1.0,1.15,math.pi-.25,coat=46,arms=('down','carry'),res=.012,hres=.006,head_=dict(hat='bowler',hatv=30));folk(1.75,1.25,math.pi+.2,coat=110,sex='f',res=.012,hres=.006,head_=dict(hat='scarf',scarfv=170))
    for i,(x0,y,d) in enumerate(((-6.0,3.2,1),(5.6,.5,-1))):p=t*TAU*4+i;folk(x0+d*t*4.4,y,math.pi/2*d,z=.02*abs(math.sin(p)),coat=(40,64)[i],step=1.1*math.cos(p),res=.014,hres=.007,head_=dict(hat='fedora',hatv=40))
    fog(.012,215,60,20) if False else None;cam((-.45,-3.7,1.65),(.35,2.0,1.45),34)
SH=dict(city=(city,36),notes=(notes,8),hollin=(hollin,1),newsroom=(newsroom,8),visa=(visa,28),editor=(editor,12),press=(press_,8),dawn=(dawn,36),turn=(turn,16),gone=(gone,1),you=(you,24))
if __name__=='__main__':
    out,spp=sys.argv[1],int(sys.argv[2]);W,H=int(os.environ.get('W','352')),int(os.environ.get('H','264'));os.makedirs(out,exist_ok=True)
    for a in sys.argv[3:] or list(SH):
        nm,_,fr=a.partition(':');f,n=SH[nm]
        for k in ([int(x) for x in fr.split(',')] if fr else range(n)):
            p=f'{out}/{nm}_{k:02d}.png'
            if os.path.exists(p):continue
            t=time.time()
            try:reset();f(k,n);b=time.time()-t;shoot(p,W,H,spp);print(f'@{nm} {k} build {b:.0f} total {time.time()-t:.0f}',flush=True)
            except Exception as e:import traceback;print('@FAIL',nm,k,repr(e),traceback.extract_tb(e.__traceback__)[-1],flush=True)
