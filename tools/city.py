"""Orrin at night, in layers, for the title screen (same city as the trailer)"""
import numpy as np,cv2
from PIL import Image,ImageDraw
SS=2;LW,LH=2700,1080
def layer(fn,blur=0,w=LW):
    im=Image.new('L',(w*SS,LH*SS),0);m=Image.new('L',(w*SS,LH*SS),0);fn(ImageDraw.Draw(im),ImageDraw.Draw(m),lambda *p:[q*SS for q in p])
    a=np.array(im.resize((w,LH),Image.LANCZOS)).astype(np.float32);b=np.array(m.resize((w,LH),Image.LANCZOS)).astype(np.float32)/255
    if blur:a=cv2.GaussianBlur(a,(0,0),blur);b=cv2.GaussianBlur(b,(0,0),blur)
    return a,b
def city(seed,base,hmin,hmax,wmin,wmax,wall,roof,lit,winv,spec=None):
    r=np.random.default_rng(seed);wins=[]
    def fn(d,m,s):
        def P(v,*p):d.polygon(s(*p),fill=v);m.polygon(s(*p),fill=255)
        def Q(v,x,y,w,h):P(v,x,y,x+w,y,x+w,y+h,x,y+h)
        x=-30
        while x<LW:
            w=int(r.integers(wmin,wmax));h=int(r.integers(hmin,hmax));y=base-h;Q(wall,x,y,w,LH-y);Q(int(wall*1.35)+4,x,y,int(w*.13),LH-y);k=r.integers(0,4)
            if k==0:P(roof,x-8,y,x+w/2,y-w*.42,x+w+8,y)
            elif k==1:P(roof,x-6,y,x+w*.16,y-w*.3,x+w*.84,y-w*.3,x+w+6,y);[Q(wall+10,x+w*f,y-w*.24,w*.12,w*.17) for f in(.28,.6)]
            elif k==2:Q(roof,x-6,y-12,w+12,14);Q(roof,x+w*.6,y-52,w*.12,42)
            else:P(roof,x-8,y,x+w*.5,y-w*.62,x+w+8,y);Q(roof,x+w*.72,y-w*.55,w*.09,w*.5)
            sx=max(26,w/6.2);yy_=y+26
            while yy_<LH-40:
                xx_=x+w*.13+10
                while xx_<x+w-sx*.7:
                    on=r.random()<lit;ww,hh=sx*.42,sx*.66;d.rectangle(s(xx_,yy_,xx_+ww,yy_+hh),fill=winv if on else int(wall*.55))
                    if on:d.rectangle(s(xx_+ww/2-1,yy_,xx_+ww/2+1,yy_+hh),fill=int(wall*.7));wins.append((xx_+ww/2,yy_+hh/2,ww))
                    xx_+=sx
                yy_+=sx*1.35
            x+=w+int(r.integers(-4,10))
        if spec:spec(d,m,s,P,Q)
    return fn,wins
def palace(d,m,s,P,Q):
    x,y=1350,560;Q(74,x-330,y,660,520);Q(96,x-330,y,660,16);P(66,x-360,y,x,y-120,x+360,y);P(92,x-300,y-10,x,y-104,x+300,y-10);Q(60,x-90,y-190,180,80)
    d.pieslice(s(x-90,y-280,x+90,y-100),180,360,fill=82);m.pieslice(s(x-90,y-280,x+90,y-100),180,360,fill=255);Q(50,x-5,y-392,9,120)
    for i in range(9):Q(238,x-292+i*68,y+40,38,250);Q(150,x-292+i*68,y+40,6,250)
def stacks(d,m,s,P,Q):
    for x,h in((330,520),(420,600),(2250,560),(2350,470)):P(46,x-20,h+500,x-13,h-190,x+13,h-190,x+20,h+500);P(66,x-20,h+500,x-13,h-190,x-7,h-190,x-10,h+500)
    P(40,1930,900,1930,330,1965,220,2000,330,2000,900);d.ellipse(s(1945,350,1985,390),fill=230)
f1,_=city(3,700,60,190,70,150,76,64,.13,170,stacks);f2,w2=city(11,860,120,300,130,240,46,33,.36,252,palace);f3,w3=city(29,1010,190,330,260,400,17,11,.2,255)

def folk(d,m,s):
    r=np.random.default_rng(4)
    for i in range(64):
        x=i*42+r.integers(-10,10);y=1080-r.integers(70,135);z=r.uniform(.85,1.25);c=int(r.integers(4,14))
        for D in(d,m):
            q=c if D is d else 255;D.ellipse(s(x-17*z,y-22*z,x+17*z,y+20*z),fill=q);D.rounded_rectangle(s(x-34*z,y+16*z,x+34*z,1100),24,fill=q)
            if i%3==0:D.rectangle(s(x-30*z,y-22*z,x+30*z,y-14*z),fill=q);D.rectangle(s(x-19*z,y-46*z,x+19*z,y-14*z),fill=q)
            if i%9==4:D.line(s(x+30,y+90,x+34,y-120),fill=q,width=12);D.rectangle(s(x-40,y-200,x+112,y-104),fill=q if D is m else 205)
        if i%9==4:d.rectangle(s(x-24,y-180,x+90,y-168),fill=40);d.rectangle(s(x-24,y-152,x+66,y-140),fill=40)

