"""the newsreel before the second story. python3 reel.py out spp shot[:frames] ..."""
import sys,os,time,math,random
import numpy as np
from kit import *;import kit;from kit import _me;from mathutils import Vector
TAU=2*math.pi;kcrowd=kit.crowd
def lerp(a,b,t):return a+(b-a)*t
def pose(P,t):# key poses of an arm, joined smoothly
    i=0
    while i<len(P)-2 and t>P[i+1][0]:i+=1
    (t0,a),(t1,b)=P[i],P[i+1];q=max(0,min(1,(t-t0)/(t1-t0)));q=q*q*(3-2*q)
    return tuple(tuple(round(lerp(a[j][k],b[j][k],q),3) for k in range(3)) for j in range(2))+('up point',)
def facade(k=0,n=12,far=0):
    box(0,6,0,30,2,14,mat(195,.9,noise=.05));[box(x,4.95,0,.7,.3,14,215) for x in(-13,-9,-5.6,5.6,9,13)];[box(x,4.93,4.6,1.5,.12,3.4,26) for x in(-11,-7.3,7.3,11)];[box(x,4.93,.6,1.5,.12,2.6,26) for x in(-11,-7.3,-3.6,3.6,7.3,11)]
    box(0,4.9,4.4,3.2,.2,4.2,30);prism([(-2.3,0),(2.3,0),(0,1.1)],-.3,.3,220,loc=(0,4.8,8.7));box(0,4.1,3.9,8,1.9,.4,215);[cyl(-3.7+i*.46,3.3,4.3,.10,.75,225,.07) for i in range(17)];box(0,3.3,5.0,8,.35,.16,225)
    [vflag(q*4.6,4.6,9.5,1.6,5.6,k/n*TAU+q) for q in(-1,1)]
def vflag(x,y,z,w,h,ph,v=42):
    """a banner with the sign of the new state: a V under a star"""
    flag(x,y,z,w,h,v,ph,False);e=min(w,h)*.36;c=z-h*.42
    def pr(P):o=ob(pyd([(x+a*e,y-.16,c+b*e) for a,b in P],[tuple(range(len(P)))]),m=mat(232,.7));return o
    pr([(-1,.75),(-.55,.75),(0,-.45),(.55,.75),(1,.75),(.22,-1),(-.22,-1)]);pr([(math.sin(i*math.pi/5)*(.36 if i%2==0 else .15),.62+math.cos(i*math.pi/5)*(.36 if i%2==0 else .15)) for i in range(10)][::-1])
def step(k,n=12,a=1.13):# where the legs are, and how high the body
    p=k/n*TAU;return round(a*math.cos(p),3),.022*abs(math.sin(p))
def column(k,cols,nrow,x0,dx,y0,dy=1.0,fine=1,n=12,**kw):
    s,b=step(k,n);mv=k/n*dy
    for r in range(nrow):
        for c in range(cols):
            X,Y=x0+c*dx,y0+r*dy-mv
            if Y<y0-.98+.001 and False:continue
            soldier(X,Y,0,z=b,fine=r<fine,step=s,**kw)
def night_fire(k,n):
    night(.16);ground(80,cob=True);street(9,seed=5,fl=(3,4),lit=.03,shops=.1);r=random.Random(3)
    for i in range(26):
        x=-3.6+r.random()*7.2;o=box(x,2.4+r.random()*1.2,r.random()*.9,.5+r.random()*1.3,.12+r.random()*.3,.1+r.random()*.35,r.choice((60,90,130,40)),rot=r.uniform(-1,1));o.rotation_euler=(r.uniform(-.7,.7),r.uniform(-.7,.7),r.uniform(-1,1))
    cart(-1.8,2.6,.4);[fire(x,3.1,.5+.2*i%2,1.0+.25*math.sin(k/n*TAU+i),9,i*7+k,11) for i,x in enumerate((-2.6,.2,2.7))]
    [smoke(x,4.2,1.8,12,1.1,70,.5,.8,i) for i,x in enumerate((-2,2))];[light('AREA',(x,2.2,1.6),(x,-2,1),180+60*math.sin(k/n*TAU*2+i*2),1.2) for i,x in enumerate((-2.6,2.7))]
    q=k/n;[man(x+q*.0,y,ro,coat=c,fine=False,arms=a,step=.9*math.cos(q*TAU+i)) for i,(x,y,ro,c,a) in enumerate(((-3.0,.6,2.6,24,('up','down')),(-.9,1.0,3.3,30,('down','up')),(1.5,.5,3.0,22,('wave','down')),(3.1,1.1,2.2,28,('down','wave'))))]
    cam((.3,-3.6,1.5),(0,3,1.5),30)
def march(k,n):
    day(3.2,120,205,.75,(-7,-5,6));ground(168,cob=True);street(13,-30,30,seed=20,fl=(3,4),lit=0);[vflag(-9+i*3.6,12.4,9,1.6,4.6,k/n*TAU+i*1.7) for i in range(6)]
    column(k,6,9,-3.1,1.0,.9,fine=1);kcrowd(row(11,-10,10,11.2,.2),8,arms=('wave','down','up','down'));cam((-3.9,-2.6,.85),(-.3,4.0,1.45),30,7,(-1.6,1.2,1.4))
def boots(k,n):
    day(3.6,110,190,.6,(-5,-7,4));ground(160,cob=True);s,b=step(k,n)
    for r in range(4):
        for c in range(8):# from the side, they go to the left
            y=.2+r*1.05;x=-4.2+c*1.0-k/n*1.0;folk(x,y,-math.pi/2,z=b,res=.010 if r==0 else .018,hres=.02,coat=88,trous=80,belt=True,lapel=False,step=s,head_=dict(hat='helmet',hatv=76,hair=40),boots=16)
    box(0,9,0,40,.4,5,mat(150,.9,noise=.1));cam((.5,-2.9,.30),(-.1,.8,.36),50,5,(0,.2,.4))
def square(k,n):
    day(3,120,215,.8);ground(170,cob=True);facade(k,n);varga(0,3.95,0,z=4.3,arms=(pose(SP,(k/n)%1),'down'));man(-1.5,4.2,0,z=4.3,coat=30,hd=dict(hat='top',old=1),fine=False);[soldier(q,4.2,0,z=4.3,fine=False) for q in(1.5,2.4,-2.4)]
    P=rows(8,12,-6.6,6.6,-4.6,.95,3);O=kcrowd(P,3,math.pi,arms=('up','wave','down','wave','up'),res=.016,hres=.008,jit=.18);r=random.Random(5)
    for o in O:
        if o is None:continue
        a=r.random()*TAU;o.location.z+=.035*math.sin(k/n*TAU*r.choice((1,2))+a);o.rotation_euler=(o.rotation_euler[0]+.03*math.sin(k/n*TAU+a),.05*math.sin(k/n*TAU+a*2),o.rotation_euler[2])
    cam((-1.7,-9.3,3.0),(0,3.2,3.05),36)
RT=((-.05,-.06,-.26),(.10,-.24,-.20));UPA=((-.20,-.08,.12),(-.15,-.16,.40));UP2=((-.22,-.10,.08),(-.10,-.24,.34));ST=((-.15,-.18,-.04),(-.05,-.46,.06))
SP=[(0,RT),(.18,UPA),(.30,UP2),(.40,UPA),(.52,UP2),(.62,ST),(.74,ST),(1,RT)]
def speech(k,n):
    day(2.6,90,185,.55,(-6,-6,4));box(0,2.2,0,12,.4,9,mat(176,.9,noise=.05));box(0,1.95,0,2.6,.3,5.6,26);[box(q*1.7,1.9,0,.5,.4,9,205) for q in(-1,1)];vflag(0,1.72,4.1,2.1,4.4,k/n*TAU)
    t=k/n;varga(0,.25,.10+.10*math.sin(t*TAU),arms=(pose(SP,t),('hold')),nod=-.06+.10*math.sin(t*TAU*3),turn=.22*math.sin(t*TAU),lean=.05*math.sin(t*TAU*1),hd=dict(mouth=.5))
    [box(.075+(i%3)*.045,.02,1.33-(i//3)*.035,.038,.03,.022,(225,120,200,90)[i%4],-.1) for i in range(6)]
    box(0,-.62,0,3.6,.3,.86,220,bev=.02);[(rod((x,-.60,.86),(x*.92,-.62,1.10),.012,170),cyl(x*.92,-.66,1.08,.042,.10,40)) for x in(-.34,.34)];cam((.5,-3.1,1.02),(-.03,0,1.56),58,4,(0,.2,1.6))
def faces(k,n):
    day(3.0,130,215,.8,(-5,-7,7));ground(165);street(16,-26,26,seed=9,fl=(3,4),lit=0);P=rows(6,9,-3.9,3.9,.2,.85,4);O=kcrowd(P,14,0,arms=('wave','down','wave','up','down'),res=.013,hres=.0055,jit=.15);r=random.Random(8)
    for o in O:
        if o is None:continue
        a=r.random()*TAU;o.location.z+=.03*math.sin(k/n*TAU+a);o.rotation_euler=(o.rotation_euler[0],.045*math.sin(k/n*TAU+a),o.rotation_euler[2])
        for h in o.children:
            if h.type=='MESH' and abs(h.location.z-1.612)<.01:h.rotation_euler=(-.42+.04*math.sin(k/n*TAU+a),h.rotation_euler[1],h.rotation_euler[2]*.4)
    cam((.3,-3.3,3.1),(0,1.9,1.45),40,7,(0,.6,1.6))
def ballot(k,n):
    dusk(.7,.35);box(0,2.4,0,8,.2,5,70);table(0,.1,3,1.4,cloth=196);b=.79;box(0,0,b,.62,.46,.56,mat(74,.6,noise=.1),bev=.012);box(0,0,b+.56,.66,.50,.035,mat(56,.5),bev=.01);box(0,0,b+.596,.30,.030,.004,6)
    o=box(0,-.236,b+.17,.24,.006,.24,mat(226,.7));e=.10;c=(0,-.242,b+.29);ob(pyd([(c[0]+a*e,c[1],c[2]+z*e) for a,z in[(-1,.75),(-.55,.75),(0,-.45),(.55,.75),(1,.75),(.22,-1),(-.22,-1)]],[tuple(range(7))]),m=mat(30,.7))
    t=k/(n-1);q=min(1,t*1.25);q=q*q*(3-2*q);z=b+.98-q*.42;sheetp(0,0,z-.10,.24,.30,240,0,.004,5)if False else box(0,0,max(b+.46,z-.12),.23,.006,.26,mat(240,.8));h=box(0,-.004,z+.06,.12,.0075,.012,60)
    # the hand that lets go
    H=mat(196,.6,noise=.1);up=max(0,(t-.72)/.28)*.25;zz=max(z+.13,b+.72)+up;cap_=lambda p0,p1,r:(rod(p0,p1,r,H,14),ball(*p1,r,H));cap_((.34,-.10,zz+.34),(.12,-.05,zz+.10),.045)
    for i in range(4):cap_((.12-.03*i,-.05-.012,zz+.09),(.075-.036*i,-.022,zz-.035),.0145)
    cap_((.12,-.02,zz+.09),(.03,.028,zz-.02),.017);rod((.62,-.20,zz+.64),(.33,-.10,zz+.33),.075,mat(52,.9),18);rod((.36,-.108,zz+.36),(.325,-.097,zz+.32),.062,230,18)
    light('AREA',(-1.6,-1.8,2.6),(0,0,1.2),95,.7);cam((-.55,-1.75,1.72),(.05,0,1.20),42,4,(0,-.1,1.25))
def paper_(x,y,rot,name='The Morning Line',s=1.):
    def f():
        w,h=.62*s,.86*s;N=14;V=[];F=[];r=random.Random(4)
        for j in range(N+1):
            for i in range(N+1):u=i/N-.5;v=j/N-.5;V.append((u*w,v*h,.012+.005*math.sin(u*9+v*4)+.016*abs(u)*abs(v)*4))
        for j in range(N):
            for i in range(N):a=j*(N+1)+i;F.append((a,a+1,a+N+2,a+N+1))
        ob(pyd(V,F,True),m=mat(214,.9,noise=.12,scale=6));Z=.030
        kit.text.f='/home/claude/ml3ds/tools/fnt/frak.ttf';kit.text(name,0,h*.375,Z+.003,.104*s,8,0,True).data.__setattr__('extrude',.0004);None
        [box(0-.03*i*s,h*.27-i*.055*s,Z-.004,(w*.88-.08*i*s),.032*s,.002,26) for i in range(2)];box(-w*.21,-h*.05,Z-.004,w*.44,h*.30,.002,95)
        [box(w*.24,h*.10-i*.030*s,Z-.004,w*.40,.011*s,.002,90) for i in range(9)];[box(q*w*.24,-h*.25-i*.030*s,Z-.004,w*.40,.011*s,.002,90) for i in range(6) for q in(-1,1)]
    return grp(f,x,y,0,rot)
def stomp(k,n):
    night(.10);ground(96,cob=True);paper_(-.02,.02,.16,s=1.4);t=k/(n-1);q=1-max(0,min(1,(t-.28)/.32));q=q*q;z=.045+q*1.15;y=-.20+q*.5;B=mat(20,.28);T=mat(74,.9,noise=.12,bump=.3)
    if True:
        def f():
            skin(lambda p:np.minimum(su(su(cap(p,(0,.10,.10),(0,-.16,.085),.088,.080),cap(p,(0,.10,.13),(0,.12,.62),.080,.098),.06),cap(p,(0,-.16,.075),(0,-.24,.070),.078,.066),.04),np.maximum(cap(p,(0,.14,.03),(0,-.26,.03),.095,.082),p[...,2]-.035)),(-.2,-.45,-.03),(.2,.32,.72),.009,lambda V:np.where(V[:,2]<.03,12.,26.)) if False else None
        o=ob(_me(('boot',),lambda:skin(lambda p:np.maximum(su(su(cap(p,(0,.10,.10),(0,-.16,.085),.088,.080),cap(p,(0,.10,.13),(0,.12,.62),.080,.098),.06),cap(p,(0,-.16,.075),(0,-.24,.070),.078,.066),.04),-(p[...,2])),(-.2,-.45,-.02),(.2,.32,.74),.008,lambda V:np.where(V[:,2]<.030,150.,np.where(V[:,2]<.05,10.,26.)))),(0,y,z),.12,1.25);o.rotation_euler=(.55*q,0,.12)
        g=ob(_me(('leg',),lambda:skin(lambda p:cap(p,(0,.12,.62),(0,.16,1.7),.115,.15)+.006*np.sin(p[...,2]*40+p[...,0]*9),(-.25,-.1,.5),(.25,.4,1.95),.014,lambda V:np.full(len(V),78.))),(0,y,z),.12,1.25);g.rotation_euler=o.rotation_euler
    spotl((-1.6,-1.8,2.4),(0,0,.1),150,.9);light('AREA',(1.5,1.3,1.5),(0,0,.4),75,.5);cam((-.55,-1.45,1.25),(.0,.06,.16),36,5,(0,0,.1))
def cellar(k,n):
    night(.05);box(0,3.2,0,9,.3,4,mat(62,.95,noise=.3,scale=5,bump=.6));box(-3.2,0,0,.3,8,4,mat(56,.95,noise=.3,scale=5,bump=.6));ground(50);table(.25,1.2,2.2,.95,v=70)
    j=.5+.5*math.sin(k/n*TAU);man(-.35,1.95,.15,coat=20,hd=dict(hat='fedora',hatv=20,skin_=205),arms=(((-.05,-.12,-.27),(.10,-.34,-.40)),((.05,-.14,-.26),(-.04,-.40,-.38))),nod=.30);man(1.15,2.0,-.35,coat=26,hd=dict(hat='cap',hatv=26,skin_=205),arms=(((-.05,-.12,-.27),(.02,-.34,-.36)),'pocket'),nod=.28,fine=False)
    [sheetp(-.2+.32*i,1.05,.80+.004*i,.36,.46,226,.2*i-.2,.01,9,0,i) for i in range(4)];box(1.0,1.35,.78,.5,.45,.42,40);cyl(1.0,1.05,1.2,.09,.5,60).rotation_euler=(0,math.pi/2,0)
    cyl(.12,1.0,.80,.035,.16,235);ball(.12,1.0,1.005,.022,mat(255,emit=40),(1,1,1.8));light('POINT',(.12,.85,1.16),(0,0,0),62+12*j,.05);light('AREA',(-2,-1,2.6),(0,1.4,1),14,1.2);cam((-.8,-1.5,1.30),(.35,1.4,1.12),36,4,(0,1.4,1.3))
def family(k,n):
    day(2.0,130,215,.42,(-7,-3,5));room(120,120,3,True);[box(-1.9,2.86,1.0,1.3,.05,1.5,mat(245,emit=1.6)),box(-1.9,2.82,1.0,.05,.05,1.5,215),box(-1.9,2.82,1.72,1.3,.05,.05,215)]
    table(0,1.0,2.3,1.0,cloth=236);man(-.55,1.75,.22,coat=96,hd=dict(hat=None,hair=36,mouth=.9,skin_=214),arms=('hold','hold'),nod=.16);woman(.45,1.85,-.2,coat=150,hd=dict(hat=None,hair=46,mouth=.9,skin_=224),arms=('down','fold'),apron=236,nod=.05,turn=.35);kid(1.05,1.45,-.45,h=1.18,hd=dict(mouth=.9),arms='fold',turn=.5,z=.06)
    sheetp(-.55,1.36,1.10,.62,.46,240,.12,.03,12,0,2,title=True) if False else None
    def np_():
        box(0,0,0,.66,.012,.50,mat(238,.8));box(0,-.009,.40,.60,.006,.075,60);[box(-.17,-.009,.32-i*.055,.24,.006,.03,40) for i in range(1)];box(-.16,-.009,.08,.26,.006,.18,110);[box(.16,-.009,.33-i*.030,.25,.006,.011,110) for i in range(10)]
    grp(np_,-.52,1.38,.93,.14).__class__;[cyl(x,1.0,.79,.045,.09,245,.052) for x in(-.05,.6)];loaf(.15,1.05,.80,.3,.9);cyl(.9,1.05,.79,.07,.16,200,.05);light('AREA',(1.8,-1.8,2.8),(0,1.4,1.1),70,1.5);cam((.5,-1.75,1.50),(.12,1.6,1.24),44,5,(0,1.6,1.4))
SH=dict(fire=(night_fire,8),march=(march,12),boots=(boots,12),square=(square,12),speech=(speech,24),faces=(faces,12),ballot=(ballot,14),stomp=(stomp,14),cellar=(cellar,6),family=(family,1))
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
