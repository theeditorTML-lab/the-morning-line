from kit import *
SC={}
def S(f):SC[f.__name__.rstrip('_')]=f;return f
def city(y=9,seed=3,snow=True,g=175,**k):ground(g,snow=snow);street(y,seed=seed,snow=snow,**k)
R=random.Random
@S
def wheat():
    day(4,120,215,.8,(6,3,3));ground(120);r=R(1);V=[];F=[]
    for i in range(9000):
        y=1+r.random()**1.6*28;x=r.uniform(-1.1,1.1)*(y*.75+3);h=r.uniform(.85,1.15);t=r.uniform(-.08,.16);k=len(V);V+=[(x-.012,y,0),(x+.012,y,0),(x+t+.03,y,h),(x+t-.03,y,h),(x+t,y,h+.16)];F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    ob(pyd(V,F),m=mat(205,.8));box(-5,24,0,6,5,4,70);prism([(-3.6,0),(3.6,0),(0,2.6)],-3,3,40,loc=(-5,24,4));[cyl(4+i*3,30,0,1.4,8,150) for i in range(3)];quad([(-2,-3,.05),(4,-3,.05),(4,1.3,.05),(-2,1.3,.05)],110);man(1.0,.4,-.5,coat=70,arms=('carry','hold'),hd=dict(hat='cap',mous=1,old=1));rod((.55,.1,.2),(1.5,.0,1.9),.02,150);cam((0,-3.2,1.6),(0,8,1.6),35,5,(.9,.4,1.4))
@S
def queue():
    day(2.4);city(6,5,shops=1);lamp(3.4,3.2);[(woman if i%2==0 else man)(-3.6+i*.78,2.6-i*.30,-1.25 if i>1 else -1.1,coat=(52,100,36,84,120,60,44,90)[i],arms='pocket' if i%3 else 'fold',fine=True,seed=i%3,hd=dict(hat=('scarf' if i!=4 else 'bowler')if i%2==0 else 'cap',mouth=-.6)) for i in range(8)];crowd(row(9,-9,-4,3.6,.2),4,-1.3);snowfall(260);cam((1.2,-4.6,1.65),(-.6,2.6,1.1),36,4,(.8,1.2,1.4))
@S
def bridge():
    day(2.8,120,220,.8,(6,-2,3));quad([(-60,-20,-5),(60,-20,-5),(60,60,-5),(-60,60,-5)],mat(60,.05,bump=.4,scale=.6))
    for i in(-2,-1,1,2):
        P=[(-6,0)]+[(-5+j*10/16,-.4-3.6*math.sin(0) -4.2*(1-((j-8)/8)**2)**.5*-1-4.4) for j in range(17)]+[(6,0)]
    for x in(-15,-5,5,15):box(x,12,-5,1.8,4,5.2,130,bev=.1)
    for x in(-20,-10,0,10,20):
        if x==0:continue
        pts=[(-4.2+j*8.4/18,-4+3.4*math.sin(math.pi*j/18)) for j in range(19)];prism([(-5,.6),(5,.6),(5,-4.2),(4.2,-4)]+[(a,b) for a,b in pts[::-1]]+[(-5,-4.2)],-1.8,1.8,150,loc=(x,12,0))
    for q in(-1,1):box(q*14.7,10.4,.6,19,.25,.9,165)
    r=R(4);[box(r.uniform(-4.5,4.5),12+r.uniform(-3,3),-5+r.uniform(-.3,.4),r.uniform(.6,1.8),r.uniform(.6,1.4),r.uniform(.5,1.3),140,r.uniform(0,3)) for _ in range(26)];prism([(-4,-.2),(-1.6,-.9),(-1.9,-1.5),(-4.2,-2)],-1.6,1.6,150,loc=(0,12,.6))
    [ball(-30+i*7,48,-5,5+i%3*2,70,(1.6,1,.8)) for i in range(10)];smoke(3,13,0,9,.8,120,.5,.35);cam((-7,-9,1.5),(1,12,-1.2),30)
@S
def factory():
    day(2,95,190,.7,(-6,3,4));ground(105);[box(-14+i*9.2,14,0,9,12,8,mat(95,.95,noise=.15,bump=.3)) for i in range(4)]
    for i in range(12):prism([(-1.5,0),(1.5,0),(1.5,1.7)],-6,6,55,loc=(-17+i*3,14,8))
    for i in range(17):[window_(-17.5+i*2.1,8,1+f*2.5,1.2,1.6,lit=(i*3+f)%4!=0,frame=70) for f in range(3)]
    for x in(-10,-2,6):cyl(x,20,0,1.2,21,85,.85);cyl(x,20,20.4,1.0,.6,60);smoke(x,20,21.2,13,1.6,70,1.0,.9,x)
    crowd(rows(3,14,-8,8,2,1.3),2,2.9);box(-6,4.6,0,.5,.5,3.4,60);box(6,4.6,0,.5,.5,3.4,60);box(0,4.6,3.2,12.4,.3,.9,40);text('RUSK MILLS',0,4.4,3.36,.72,230);cam((0,-9,3.2),(0,12,6.6),27)
@S
def podium():
    dusk(.8,.4);room(90,60,5);[flag(q*2.4,4.6,5.4,1.7,4.6,40,q) for q in(-1,0,1)];box(0,-.55,0,1.25,.6,1.12,58,bev=.04);cyl(0,-.88,.55,.26,.02,215).rotation_euler=(math.pi/2,0,0);rod((-.2,-.6,1.1),(-.2,-.75,1.38),.012,180);cyl(-.2,-.78,1.36,.05,.1,190);rod((.2,-.6,1.1),(.2,-.75,1.38),.012,180);cyl(.2,-.78,1.36,.05,.1,190);chan(0,.1,0,arms=('up','fold'));spotl((-3,-4,5),(0,0,1.4),1100);light('AREA',(3,-1,3),(0,0,1.4),60,1);cam((.9,-3.6,1.25),(0,0,1.52),44,3,(0,0,1.6))
@S
def general():
    dusk(1,.45);room(100,55,3);flag(-1.6,2.7,3.6,1.6,3.6,44,2);flag(1.7,2.7,3.6,1.6,3.6,44,4);[box(.075+(i%3)*.045,-.185,1.33-(i//3)*.035,.038,.03,.022,(225,120,200,90)[i%4],-.25) for i in range(6)];varga(0,0,.12,arms=('down','fold'));spotl((-2.6,-3.4,3.4),(0,0,1.5),650);light('AREA',(2,.8,2),(0,0,1.5),45,.6);cam((.25,-2.35,1.55),(0,0,1.48),50,2.8,(0,-.1,1.6))
@S
def scales():
    day(2);room(140,80,3);table(0,0,3,1.2);rod((0,0,.78),(0,0,1.75),.03,170);cyl(0,0,.78,.22,.05,150)
    def bm():rod((-.62,0,0),(.62,0,0),.022,190)
    grp(bm,0,0,1.72,(0,.17,0))
    for q,z in((-1,1.36),(1,1.14)):cyl(q*.61,0,z-.22,.10,.05,180,.25);[rod((q*.61,0,z+.48 if q<0 else z+.46),(q*.61+.23*math.cos(a),.23*math.sin(a),z-.17),.004,190,4) for a in(0,2.1,4.2)]
    loaf(-.61,0,1.17,.3,.8);[cyl(.61+.07*math.cos(i*2.1),.07*math.sin(i*2.1),.96+i*.018,.055,.016,205) for i in range(9)];man(-.2,1.0,.1,coat=190,arms='fold',apron=225,hd=dict(hat=None,mous=1,fat=.6));cam((0,-2.5,1.45),(0,0,1.25),44,4,(0,0,1.3))
@S
def tram():
    day(2.6);city(9,6);tram_=tram;grp(lambda:globals()['tram'] and None);__import__('kit').tram(.4,3.6,-.22);[box(x,1.9+q-(x*.21),.0,1.9,.06,.03,60,-.22) for x in range(-14,14,2) for q in(1,2.6)];man(-3.2,.6,.8,step=1,arms='wave',coat=50);woman(3.4,.3,-.5,coat=110);crowd(row(5,-9,-4.2,4.4),2,1.2);rod((-20,3.6,5.3),(20,3.6,5.3),.02,20,4);lamp(5.2,.9);cam((-1,-6,1.7),(0,3,1.7),32,6)
@S
def fire():
    night(.12);ground(60);box(0,14,0,24,10,10,mat(52,.95,bump=.4,noise=.2))
    for i in range(11):
        for f in range(3):
            X=-11+i*2.2;hot=(i*5+f*3)%7<5;box(X,8.95,1.1+f*2.9,1.25,.15,1.9,mat(255,emit=7) if hot else 14)
            if hot and (i+f)%2==0:globals()['fire_'](X,8.8,1.6+f*2.9,1.4,7,i*3+f)
    [globals()['fire_'](-9+i*3.0,12,9.8,2.6,8,i) for i in range(7)];smoke(-5,12,12,14,2.4,60,1.1,.8,2);smoke(5,12,12,14,2.4,60,1.1,.8,5);light('POINT',(0,7,3),e=1800,size=3);light('POINT',(0,11,14),e=2500,size=3)
    crowd(rows(2,13,-7,7,1.5,1.0),5,math.pi,arms=('down','up','down'));cam((0,-5,1.9),(0,9,4.3),27)
fire_=__import__('kit').fire
@S
def border():
    day(2,110,205,.7);ground(170,snow=True);barbed(-16,16,5,2,14);box(-3.4,3,0,2,2,2.6,110);prism([(-1.4,0),(1.4,0),(0,1)],-1.3,1.3,60,loc=(-3.4,3,2.6));window_(-3.4,2,1,.9,1,frame=150)
    def g():rod((0,0,0),(6.4,0,0),.08,225,12);[cyl(.8+i*1.5,0,0,.086,.7,30).__setattr__('rotation_euler',(0,math.pi/2,0)) for i in range(4)]
    grp(g,-1.6,2.6,1.1);cyl(-1.6,2.6,0,.12,1.3,50);soldier(.4,1.2,.25);soldier(2.6,2.0,-.3);r=R(2);[(cyl(x:=r.uniform(-25,25),r.uniform(18,30),0,.2,r.uniform(3,6),30),0) for _ in range(5)]
    for i in range(42):X=r.uniform(-30,30);Y=r.uniform(17,34);[cyl(X,Y,.6+k*1.3,1.6-k*.42,1.9,46,.1,n=9) for k in range(3)]
    box(4.4,4,1.4,1.7,.06,.7,215);rod((4.4,4.05,0),(4.4,4.05,2),.05,50);text('HALT',4.4,3.95,1.52,.5,30);cam((.2,-4,1.6),(.2,3,1.35),34,5,(.4,1.2,1.4))
@S
def banquet():
    night(.35);room(110,50,5);table(0,.6,6.5,1.3,cloth=228);[flag(q*2.6,4.8,5.2,1.6,3.6,44,q,q==0) for q in(-1,0,1)]
    for i in range(7):
        x=-2.7+i*.9;(chan if i==3 else varga if i==1 else man)(x,1.7,0,arms=('fold','up') if i==4 else 'fold',**({} if i in(1,3) else dict(coat=26,shirt=235,hd=dict(hat=None,hair=(40,160,90)[i%3],mous=i%2,fat=.7,old=1))));cyl(x,.35,.79,.13,.02,245);cyl(x+.2,.5,.79,.012,.12,230);cyl(x+.2,.5,.91,.02,.09,mat(235,.05),.04)
    for x in(-1.8,0,1.8):cyl(x,.6,.79,.04,.38,200);[cyl(x+q*.13,.6,1.12,.012,.16,250) or cyl(x+q*.13,.6,1.28,.014,.05,mat(255,emit=30),.002) for q in(-1,0,1)]
    ball(.9,.55,.92,.18,mat(130,.3),(1.3,.9,.7));light('AREA',(0,-2,4.2),(0,1,1),190,3);cam((-1.3,-3.0,1.85),(0,1.1,1.15),32,5,(0,1.4,1.5))
@S
def river():
    day(1.8,100,190,.7,(5,3,3));quad([(-60,-3,-.4),(60,-3,-.4),(60,16,-.4),(-60,16,-.4)],mat(70,.04,bump=.35,scale=.9));ground(120).location=(0,-123,.0);box(0,17,-1,80,2,2.4,110);street(19,seed=8,fl=(2,3),lit=.2);cyl(-2.6,-.2,-.2,.28,2.2,40).rotation_euler=(-.9,0,0);r=R(3)
    [woman(-1.6+i*1.4,-3.5+.2*(i%2),math.pi+.4-i*.4,coat=(60,110,85)[i],arms='carry') for i in range(3)];[cyl(-1.5+i*1.4,-3.2,.55,.12,.26,120,.16) for i in range(3)];[box(r.uniform(-8,8),r.uniform(3,14),-.42,r.uniform(.2,.9),.12,.07,60,r.uniform(0,3)) for _ in range(20)];cam((1.6,-8.2,2.2),(-.2,4,.6),34,6,(0,-3.4,1))
@S
def loaves():
    day(1.8);city(3.2,9,shops=0,fl=(1,2));box(0,3.0,0,5.6,.3,3.6,60);box(0,2.86,.75,4.9,.1,1.9,mat(210,.4,emit=.7));[box(0,2.55-.35*k,.75+k*-.0+.25*(2-k)*0,4.8,.35,.06,120) for k in range(1)]
    for j in range(3):box(0,2.6,.85+j*.6,4.8,.55,.05,140);[loaf(-2.1+i*.46,2.5,.9+j*.6,.1*(i%3),1.05,195) for i in range(10)]
    box(0,2.75,2.75,5.2,.4,.6,40);text('MODEL BAKERY',0,2.53,2.88,.42,235);kid(-.7,1.7,math.pi-.1,coat=70,hd=dict(hat='cap'),arms=('up','down'));kid(.1,1.65,math.pi+.15,sex='f',coat=130,h=1.1);woman(1.3,1.4,math.pi+.4,coat=60);light('AREA',(0,1.2,3.2),(0,2.6,1.2),35,2);cam((-.8,-2.6,1.45),(0,2.6,1.35),34,5,(0,2.4,1.3))
@S
def funeral():
    day(1.3,105,185,.7);city(9,12);[coffin_(x,2.2,1.38,.0) for x in(-3.2,.6)]
    for x in(-3.2,.6):[man(x+dx,2.2+dy,-math.pi/2,step=.8,coat=34,arms=('down','up') if dy<0 else ('up','down'),hd=dict(hat=None,hair=70)) for dx in(-.7,.7) for dy in(-.42,.42)]
    crowd(row(9,3,11,2.3,.35),3,-1.57,step=.8);crowd(row(16,-9,9,4.9,.2),6,0);snowfall(300);cam((-1.4,-4,1.6),(-.6,2.4,1.35),32,5,(-.4,2,1.5))
def coffin_(x,y,z,rot,v=75):
    def f():P=[(-1,-.22),(-.45,-.33),(1,-.2),(1,.2),(-.45,.33),(-1,.22)];V=[(a,b,0) for a,b in P]+[(a,b,.42) for a,b in P];n=6;ob(pyd(V,[tuple(range(n))[::-1],tuple(range(n,12))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]),m=mat(v,.35,noise=.3));cyl(-.2,0,.43,.2,.05,220);[ball(-.2+.17*math.cos(k),.17*math.sin(k),.48,.06,235) for k in range(7)]
    return grp(f,x,y,z,rot)
@S
def radio():
    night(.12);room(105,60,2.4);table(0,.4,2.6,1);prism([(-.42,0),(.42,0),(.42,.55)]+[(.42*math.cos(a),.55+.42*math.sin(a)) for a in [k*math.pi/10 for k in range(1,10)]]+[(-.42,.55)],-.2,.2,mat(80,.3,noise=.35,scale=4),loc=(0,.45,.78));cyl(0,.24,1.35,.27,.02,150).rotation_euler=(math.pi/2,0,0);[box(-.21+i*.07,.215,1.12,.018,.02,.46,60) for i in range(7)];box(0,.235,.93,.4,.02,.11,mat(250,emit=5));[cyl(q,.24,.87,.045,.05,40).__setattr__('rotation_euler',(math.pi/2,0,0)) for q in(-.3,.3)];kid(-1.0,.0,1.2,sex='f',coat=140);kid(1.05,.1,-1.1,coat=80);woman(-.9,1.3,.4,coat=110,hd=dict(hat=None,hair=60));man(.95,1.4,-.5,coat=60,hd=dict(hat=None,mous=1));light('AREA',(-1.5,-1.6,2.6),(0,.4,1.2),45,.6);cam((.2,-2.4,1.4),(0,.6,1.18),38,4,(0,.3,1.2))
@S
def door():
    dusk(.8,.3);ground(80);box(0,1.4,0,14,1,6,mat(75,.95,noise=.3,scale=3,bump=.8));[box(q*.98,.85,0,2-.1,.14,3.2,mat(95,.5,noise=.35,scale=5,bump=.3)) for q in(-1,1)];[box(q*.98,.76,.5+k*1.1,1.85,.06,.16,45) for q in(-1,1) for k in range(3)]
    for a in(-.5,.5):
        for i in range(11):t=(i-5)/5;o=ball(t*.95,.70,1.55+a*t*.9,1,mat(150,.3,1),(.085,.03,.05));o.rotation_euler=(0,-a*.8,0)
    box(0,.62,1.36,.30,.13,.32,mat(160,.25,1),bev=.03);bpy.ops.mesh.primitive_torus_add(major_radius=.11,minor_radius=.025,location=(0,.62,1.70),rotation=(math.pi/2,0,0));C.object.data.materials.append(mat(170,.25,1));[box(-1.4+i*.35+.1,.77,2.2+(i%3)*.1,.25,.01,.9,mat(20)) for i in range(8)];spotl((-2.6,-3.4,3.2),(0,.7,1.5),420);cam((.35,-2.0,1.6),(0,.7,1.6),40,3.5)
@S
def leaflets():
    day(2,120,210,.8);city(8,14,fl=(3,4));r=R(8);[sheetp(r.uniform(-4,4),r.uniform(-1,6),r.uniform(.9,6),.30,.42,240,r.uniform(0,6),.05,4,r.uniform(-1.6,1.6),i) for i in range(46)];[sheetp(r.uniform(-4,4),r.uniform(-1.6,4),.02,.30,.42,238,r.uniform(0,6),.02,4,0,i) for i in range(26)];kid(.7,1.0,-.4,arms='up',hd=dict(hat='cap'));woman(-1.4,1.6,.4,coat=60,arms=('up','down'));man(2.6,2.4,-.8,coat=44);crowd(row(6,-6,6,5),4);cam((0,-3.4,1.2),(0,2.5,2.0),28,6,(0,1.2,1.5))
@S
def stretcher():
    dusk(1.4,.4,(-4,-5,4));city(8,16,lit=.4);[rod((-1.3,q*.3,.86),(1.35,q*.3,.86),.025,120) for q in(-1,1)];box(0,0,.84,1.9,.58,.03,190);ball(.62,0,.98,.13,200,(1,.8,.8));ball(-.15,0,.92,1,225,(.85,.27,.16));[man(q*1.55,0,-math.pi/2,arms='down',step=.7,coat=200,trous=190,hd=dict(hat='cap',hatv=210)) for q in(-1,1)];crowd(row(12,-6,6,3,.25),7);[man(-2.8,1.3,.3,coat=46),woman(2.9,1.4,-.3,coat=70,arms='fold')];cam((.8,-3.6,1.5),(0,.2,1.05),36,4,(0,0,1))
@S
def arrest():
    dusk(1.6,.5,(-5,-5,4));city(7,18,lit=.3,snow=False,g=90);car(2.8,3.3,.15);man(0,0,.15,coat=80,arms='carry',hd=dict(hat=None,hair=50,mouth=-1));[man(q*.62,.18,q*-.2,coat=34,arms='fold',h=1.85,hd=dict(hat='fedora',hatv=34)) for q in(-1,1)];soldier(-2.4,1.6,.5);woman(-1.9,3.6,.2,coat=130,arms='up');spotl((-3,-4,3.5),(0,0,1.3),500);cam((.5,-3.2,1.5),(0,.2,1.3),38,4,(0,0,1.5))
@S
def parade():
    day(3);city(11,20,fl=(3,4));[flag(-7+i*3.5,10.6,8.5,1.5,4,40,i) for i in range(5)]
    for k in range(5):
        for i in range(6):soldier(-3.4+i*1.0-k*.0,1.4+k*1.25,-.55,fine=k==0,step=1)
    crowd(row(12,-9,9,9,.2),8);cam((-3.6,-3.2,1.35),(0,3.4,1.5),30,6,(-1.4,1.4,1.4))
@S
def veteran():
    dusk(.6,.3);room(75,50,2.5,False);folk(0,0,.25,res=.009,hres=.0032,coat=84,arms='fold',head_=dict(ROTH,mouth=-.5));spotl((-2,-2.2,2.6),(0,0,1.55),330,.6);light('AREA',(1.6,.7,1.8),(0,0,1.6),30,.4);cam((.1,-1.65,1.6),(0,0,1.5),52,2.2,(0,-.1,1.62))
@S
def medicine():
    night(.15);room(90,60,2);table(0,.3,3,1.2);[cyl(-.55+i*.27,.25+(i%2)*.18,.78,.075,.24+.05*(i%3),mat((60,150,40,110,75)[i],.08)) and cyl(-.55+i*.27,.25+(i%2)*.18,1.02+.05*(i%3),.032,.08,mat(120,.1)) and cyl(-.55+i*.27,.25+(i%2)*.18,1.10+.05*(i%3),.038,.05,150) and box(-.55+i*.27,.17+(i%2)*.18,.84,.10,.006,.12,235) for i in range(5)];o=cyl(.75,.0,.80,.02,.24,200);o.rotation_euler=(0,1.5,.4);box(-.85,.05,.79,.36,.26,.2,60,.2,bev=.02);cyl(1.0,.3,.78,.03,.30,190);light('AREA',(-1.4,-1,2),(0,.2,.9),35,.4);light('AREA',(1.8,1.2,1.4),(0,.2,.9),18,.3);cam((0,-1.35,1.22),(0,.25,.95),46,3.2,(0,.2,.95))
@S
def ship():
    day(2,110,205,.7);quad([(-70,-2,-1.2),(70,-2,-1.2),(70,70,-1.2),(-70,70,-1.2)],mat(75,.05,bump=.3,scale=.6));ground(115).location=(0,-122,0)
    def f():
        P=[(-13,0),(12,0),(14.5,4.4),(9,3.4),(-9,3.4),(-14,4)];prism(P,-2.2,2.2,mat(48,.6,noise=.2));prism([(-13.05,0),(12.1,0),(12.6,.9),(-13.2,.9)],-2.24,2.24,95);box(-5,0,3.4,7,3.6,2.2,205);box(-4,0,5.6,4,3.4,1.6,215);[box(-7.6+i*1.1,-1.82,4.3,.5,.05,.5,30) for i in range(6)];cyl(-6,0,5.6,.95,4.6,60);cyl(-6,0,9.0,.97,.6,210);[rod((x,0,3.4),(x,0,11),.12,120) for x in(4,9)];rod((4,0,10),(8,0,6),.07,120);rod((9,0,10),(5,0,6),.07,120)
    grp(f,1,9,-.4,.10);smoke(-5,9,10.4,11,1.5,85,1.1,.8);[cyl(-7+i*2.4,-2.6,0,.2,.6,40) for i in range(7)]
    r=R(5);[box(3.6+r.uniform(-1.6,1.6),-4.2+r.uniform(-.7,.7),k*.42,1.0,.55,.42,190,r.uniform(-.2,.2),bev=.12) for k in range(3) for _ in range(5-k)];man(1.2,-4.2,-1.4,arms='carry',coat=70);man(-2.4,-4.4,.6,coat=52);cam((-1.0,-13.5,2.4),(.4,5,3.6),27,8)
@S
def rider():
    day(3,115,215,.8,(-5,-5,3));ground(150);[ball(-34+i*6,40,0,4+i%3,70,(1.4,1,1.1)) for i in range(13)];ob(beast('horse',v=60),(0,0,0),-1.05,1.0)
    chan(.03,.0,-1.05,z=.80,arms='fold');[barbed(-12,12,6,1,9)];cam((-1.3,-5.2,1.15),(-.1,0,1.45),38,4)
@S
def school():
    day(1.6);room(150,95,3.2);box(0,3.0,1.2,4.6,.08,1.6,42);text('I  LOVE  THE  NATION',0,2.94,2.1,.36,225);text('I  LOVE  THE  NATION',0,2.94,1.6,.36,215);flag(3.3,3.0,3.3,1.2,2,44,0)
    for j in range(3):
        for i in range(5):
            x=-2.5+i*1.25;y=-1.0+j*1.1;box(x,y+.32,.62,.95,.42,.05,95);[box(x+q*.42,y+.32,0,.05,.36,.62,60) for q in(-1,1)];kid(x,y-.1,math.pi,h=1.15+.05*((i+j)%3),sex='f' if (i+j)%2 else 'm',coat=(120,70,160,90)[(i*3+j)%4],arms=('down','salute') if (i,j)!=(3,0) else 'down',hd=dict(hair=(40,90,150)[(i+j)%3]))
    woman(-1.9,2.5,.2,coat=50,hd=dict(hat=None,hair=80),arms='fold');light('AREA',(5,-1,3.5),(0,1,1),180,3);cam((.6,-3.9,1.75),(-.1,2,1.35),30,8)
@S
def meeting():
    night(.10);room(70,45,5,False);spotl((0,1,4.6),(0,.2,0),520,1.3,.2);cyl(0,1,3.0,.35,.2,40,.08);cyl(0,1,2.92,.08,.12,mat(255,emit=30));box(0,1.4,0,1.6,1.1,.5,80);woman(0,1.3,0,z=.5,arms=('up','fold'),coat=95,hd=dict(hat=None,hair=40));crowd(rows(3,9,-3.6,3.6,-1.9,.85,3),5,math.pi,arms=('down','up','fold','down'),res=.016,hres=.007);cam((-.4,-4.0,1.7),(0,1,1.55),32,4,(0,.8,1.7))
@S
def tank_():
    day(2.6,120,210,.8);ground(140,snow=True);tk=__import__('kit').tank;tk(0,0,-1.1);tk(5.4,5.2,-1.1);soldier(-2.4,-.4,.2);[ball(-30+i*6,36,0,4,60,(1.4,1,.9)) for i in range(11)];smoke(3,3,.6,6,.7,140,.6,.4);cam((-2.9,-5.0,1.25),(.3,0,1.2),32,6)
@S
def pipe():
    day(1.5,100,190,.6);ground(110);box(0,3,0,20,1.2,4,mat(100,.95,noise=.25,bump=.6));o=cyl(0,2.6,1.1,.55,1.4,60);o.rotation_euler=(math.pi/2,0,0);bpy.ops.mesh.primitive_torus_add(major_radius=.55,minor_radius=.09,location=(0,1.2,1.1),rotation=(math.pi/2,0,0));C.object.data.materials.append(M(80))
    P=[(-.42,1.1),(.42,1.1)];V=[];F=[]
    for i in range(12):
        t=i/11;V+=[(-.40-.1*t,1.25-1.0*t,1.0-1.0*t*t),(.40+.1*t,1.25-1.0*t,1.0-1.0*t*t)]
        if i:k=2*i;F.append((k-2,k-1,k+1,k))
    ob(pyd(V,F,True),m=mat(45,.05));quad([(-8,-3,.03),(8,-3,.03),(7,.7,.03),(-7,.7,.03)],mat(50,.04,bump=.3,scale=2));cyl(1.5,.3,.03,.22,.42,150,.28);woman(2.0,.9,-.7,coat=80,arms='carry');box(-2.4,2.36,1.4,1.7,.05,.9,225);text('SAFE',-2.4,2.32,1.86,.4,30);text('WHEN BOILED',-2.4,2.32,1.56,.24,30);cam((-.3,-3.8,1.5),(.1,1.6,1.1),34,5)
@S
def spy():
    night(.22);ground(60);city(7,22,snow=False,g=60,lit=.12);__import__('kit').lamp(-1.7,1.2,True);man(.1,.6,.35,coat=40,arms='pocket',h=1.83,hd=dict(hat='fedora',hatv=30));light('POINT',(-1.7,1.2,3.7),e=700,size=.1);light('AREA',(-3,-3,3),(0,.6,1.4),60,.6);fog(.010);cam((.6,-3.4,1.05),(-.3,.9,1.75),34,4,(.1,.6,1.5))
@S
def papers():
    night(.2);table(0,0,4,2.6);r=R(3);[sheetp(r.uniform(-.7,.7),r.uniform(-.4,.45),.79+i*.004,.52,.70,232-(i%3)*10,r.uniform(-.7,.7),.012,12,0,i) for i in range(9)];sheetp(.02,-.10,.835,.55,.74,244,.10,.015,13,0,3,title='SECRET');cyl(.19,-.33,.86,.055,.012,60);o=rod((.42,-.4,.87),(.62,.05,.90),.012,30);cyl(-.62,.38,.80,.10,.02,150);light('AREA',(-1.3,1.2,1.9),(0,0,.8),40,.3);light('AREA',(1.6,-1,2.2),(0,0,.8),10,.5);cam((.25,-1.25,1.85),(0,-.03,.8),46,3.5,(0,-.1,.83))
@S
def strike():
    day(1.7,95,180,.7);ground(140,snow=True);box(0,12,0,30,6,9,mat(85,.95,noise=.15));[window_(-13+i*2.2,9,1.4+f*3,1.3,1.8,frame=70) for i in range(13) for f in range(2)];cyl(7,16,0,1.1,19,80,.8);barbed(-9,-2,6,2.4,5);barbed(2,9,6,2.4,5);P=row(9,-3.9,3.9,1.2,.12,2)
    for i,(x,y) in enumerate(P):(woman if i%3==1 else man)(x,y,(-.1+.05*i)%.3-.1,coat=(50,95,70,36,110)[i%5],arms='fold' if i%2 else 'pocket',seed=i%3,hd=dict(hat='scarf' if i%3==1 else 'cap',mouth=-.7,frown=.5,mous=i%4==0))
    [sign(x,2.0,0,R(i),0) for i,x in enumerate((-2.9,-.4,2.3))];crowd(rows(2,12,-6,6,2.6,1),3,signs=.2);snowfall(260);cam((-.7,-3.6,1.35),(0,1.6,1.62),30,5,(0,1.2,1.5))
@S
def crowd_():
    day(1.7,110,195,.7);city(13,24,fl=(3,4));cr=__import__('kit').crowd;cr(rows(2,8,-3.4,3.4,.6,.9,1),1,signs=.35,res=.014,hres=.006,arms=('up','down','fold','wave'));cr(rows(7,13,-7.5,7.5,2.5,1.05,5),2,signs=.13);cam((-.5,-3.6,2.35),(0,5,1.75),30,7,(0,1.5,1.6))
@S
def ration():
    night(.2);table(0,0,3.4,2.2,v=120);sheetp(-.18,0,.79,.62,.84,225,.12,.01,0,0,1,title='RATION BOOK')
    def g():
        for j in range(4):
            for i in range(5):box(-.22+i*.11,-.30+j*.115,.018,.094,.098,.002,(150,180)[(i+j)%2]);text(str(j*5+i+1),-.22+i*.11,-.335+j*.115,.022,.055,40,flat=True)
    grp(g,-.18,0,.79,.12);loaf(.52,.12,.79,.5,1.0);box(.5,-.33,.79,.13,.13,.09,235,.3);text('1',0,0,0,.001);o=box(.17,-.36,.80,.42,.03,.012,mat(180,.2,1),.6);light('AREA',(-1.2,1.1,1.7),(0,0,.8),30,.3);cam((.12,-1.15,1.75),(.05,-.02,.8),44,4,(0,0,.82))
@S
def bars():
    night(.04);room(80,45,3,False);box(-3.4,0,0,.3,8,6,75);
    for i in range(9):rod((-1.6+i*.4,-.6,0),(-1.6+i*.4,-.6,4),.035,mat(70,.35,.8),12)
    [box(0,-.6,z,4,.08,.09,60) for z in(.5,2.5)];box(-.9,2.4,.4,2.1,.8,.1,120);box(0,2.92,2.2,1.0,.1,.8,mat(250,emit=5));[rod((-.3+i*.3,2.84,2.2),(-.3+i*.3,2.84,3.0),.025,20) for i in range(3)];light('SPOT',(.0,2.7,3.6),(.2,-1.2,0),900,.05,spot=1.0,blend=.2);chair(.8,1.6,.5);box(-.9,2.2,.52,.5,.5,.12,200);o=ball(.9,1.5,.52,.17,60,(1.2,.9,.4));cam((.35,-3.6,1.5),(0,1.4,1.35),36,5,(0,1,1.2))
@S
def police():
    dusk(2.4,.7,(-6,-4,4));ground(150,snow=True);box(0,14,0,30,4,8,60)
    for i in range(3):x=-2.6+i*2.5;ob(beast('horse',v=(44,60,36)[i]),(x,3.4-.5*(i%2),0),-.45+.15*i,1);man(x,3.4-.5*(i%2),-.45+.15*i,z=.80,coat=34,belt=True,lapel=False,arms=('up','fold') if i!=1 else 'fold',hd=dict(hat='officer',hatv=28));
    [rod((-2.75+i*5.0,3.1,2.75),(-2.95+i*5.0,2.9,3.4),.02,150) for i in range(2)];cr=__import__('kit').crowd;[lean(o,.28) for o in cr(row(7,-3.6,3.6,.3,.3,3),5,.2,step=1,res=.014,hres=.006,arms=('up','wave','down'))];smoke(4,7,.2,8,1.1,150,.6,.5);smoke(-4,8,.2,8,1.1,150,.6,.5);cam((.4,-3.8,1.2),(0,2.6,1.75),29,6,(0,.6,1.4))
def lean(o,a):o.rotation_euler=(a,0,o.rotation_euler[2])
@S
def balcony():
    day(3,120,215,.8);box(0,6,0,22,2,14,mat(195,.9,noise=.05));[box(x,4.95,0,.7,.3,14,215) for x in(-9,-5.6,5.6,9)];box(0,4.9,4.4,3.2,.2,4.2,30);prism([(-2.3,0),(2.3,0),(0,1.1)],-.3,.3,220,loc=(0,4.8,8.7));box(0,4.1,3.9,8,1.9,.4,215);[cyl(-3.7+i*.46,3.3,4.3,.10,.75,225,.07) for i in range(17)];box(0,3.3,5.0,8,.35,.16,225);[flag(q*4.6,4.6,9.5,1.6,6,42,q) for q in(-1,1)];chan(0,4.0,0,z=4.3,arms=('down','wave'));varga(1.4,4.1,0,z=4.3,arms='down');man(-1.4,4.1,0,z=4.3,coat=30,hd=dict(hat='top',old=1));cr=__import__('kit').crowd;cr(rows(2,13,-5,5,-1.2,1.0),3,math.pi,arms=('up','wave','up','down'));cam((-1.4,-4.6,1.9),(0,4,4.6),30)
@S
def flags_():
    night(.35);room(130,60,4);table(0,.4,4.6,1.5,cloth=60);fl=flag;fl(-1.7,3.6,4.2,1.7,3.8,42,1);fl(1.7,3.6,4.2,1.7,3.8,190,3,False);varga(-1.0,1.7,.2,arms='fold');man(1.0,1.7,-.2,coat=36,arms='fold',hd=dict(hat=None,hair=190,old=1,beard=1));[man(q*1.9,1.8,-q*.2,coat=44,hd=dict(hat=None,hair=70,mous=1),fine=False) for q in(-1,1)];[sheetp(q*.9,.25,.80,.4,.55,240,q*.1,.01,10,0,3) for q in(-1,1)];cyl(0,.5,.79,.1,.25,180,.13);light('AREA',(0,-2.6,3.6),(0,1.4,1.2),150,2);cam((0,-2.6,1.7),(0,1.5,1.35),33,5,(0,1.5,1.5))
@S
def coins():
    night(.2);table(0,0,3,2);r=R(4)
    for i in range(6):
        for k in range(3+i*3):cyl(-.55+i*.21,.0,.785+k*.022,.082,.018,mat(190-(k%2)*18,.3,.8),n=28)
    [cyl(r.uniform(-.7,.7),-.28+r.uniform(-.12,.12),.785,.082,.018,mat(195,.3,.8),n=28) for _ in range(8)];sheetp(.25,.42,.95,1.0,.7,232,-.06,.02,0,1.1,2,title='VICTORY BOND');light('AREA',(-1.4,-.8,2),(0,0,.9),30,.35);cam((-.1,-1.35,1.28),(0,.05,.95),44,3.2,(0,0,.9))
@S
def podium2():
    day(2.2,110,200,.7);city(12,26,fl=(3,4));car(0,1.6,-.12);[None];chan(-.3,1.7,.0,z=.62,arms=('down','wave'));cr=__import__('kit').crowd;cr(row(10,-6,6,-1.4,.2),6,math.pi,arms=('up','wave','down'));cr(row(13,-8,8,5,.2),7,0,arms=('up','down'));[soldier(q*3.4,.6,0,fine=False) for q in(-1,1)];cam((-.9,-4.2,1.8),(-.1,1.6,1.5),32,5,(0,1.6,1.8))
@S
def barricade():
    dusk(2.4,.6,(5,-6,4));city(12,28,lit=.2,snow=False,g=100);r=R(7)
    for i in range(46):x=r.uniform(-5,5);z=max(0,r.uniform(0,2.0)*(1-abs(x)/7));o=box(x,4+r.uniform(-.8,.8),z,r.uniform(.4,1.5),r.uniform(.2,.6),r.uniform(.2,.8),r.choice((60,90,120,45)));o.rotation_euler=(r.uniform(-.5,.5),r.uniform(-.6,.6),r.uniform(0,3))
    [chair(r.uniform(-4,4),3.6,r.uniform(0,6)).__setattr__('location',(r.uniform(-4,4),3.6,r.uniform(.6,1.6))) for _ in range(5)];cart(-2.6,3.6,.3).rotation_euler=(.5,.6,.4);wheel(2.6,2.8,.6,.6);[man(x,4.8,0,z=1.1,coat=c,arms=a,fine=True) for x,c,a in((-1.3,44,'fold'),(.3,80,('up','down')),(1.8,60,'pocket'))];rod((.0,4.6,1.6),(-.1,4.4,4.6),.03,110);flag(.55,4.4,4.5,1.2,1.0,45,2,False);smoke(5,9,0,10,1.4,90,.6,.7);man(-3.2,1.4,2.6,coat=50,step=.8);cam((.8,-3.6,1.3),(-.1,4,1.9),30,6)
@S
def candles():
    night(.06);city(13,30,snow=False,g=50,lit=.10);r=R(5)
    for i,(x,y) in enumerate(rows(5,9,-4.6,4.6,.5,1.15,3)):
        (woman if i%2 else kid if i%7==0 else man)(x,y,r.uniform(-.2,.2),arms='hold',coat=r.choice((40,60,90)),**(dict(fine=y<2) if i%7 or i%2 else {}),seed=i%3);k=.86 if i%7==0 and i%2==0 else 1.22;cyl(x+.0,y-.34,k,.022,.16,240);ball(x,y-.34,k+.2,.030,mat(255,emit=60),(.8,.8,1.7))
        if y<4:light('POINT',(x,y-.42,k+.25),e=4.5,size=.03)
    light('AREA',(0,6,7),(0,2,0),25,4);cam((.3,-3.0,1.55),(0,2.6,1.3),32,3.5,(0,.7,1.4))
@S
def fence():
    day(1.4,110,190,.7);city(9,32);barbed(-9,9,2.6,2.2,10);box(0,2.45,1.0,1.9,.05,1.0,225);text('FEVER',0,2.41,1.52,.46,25);text('NO ENTRY',0,2.41,1.14,.30,25);cr=__import__('kit').crowd;cr(rows(2,8,-4.4,4.4,3.5,.9,2),9,arms=('down','up','fold'));woman(-1.9,1.2,math.pi+.2,coat=70,arms=('up','up'));woman(-1.85,3.2,.1,coat=130,arms='fold');soldier(2.6,1.3,.1);cam((.5,-3.2,1.55),(0,2.6,1.35),32,5,(0,2.4,1.4))
@S
def well():
    day(2,115,205,.7);ground(150,snow=True);cyl(0,0,0,.95,.85,mat(140,.95,noise=.3,bump=1),n=28);cyl(0,0,.80,.75,.06,10,n=28);[rod((q*.95,0,0),(q*.95,0,2.3),.07,70) for q in(-1,1)];prism([(-1.4,0),(1.4,0),(0,.75)],-.9,.9,55,loc=(0,0,2.25));rod((-1,0,1.75),(1,0,1.75),.08,90);rod((.1,0,1.75),(.1,0,1.25),.012,40);cyl(.1,0,.95,.15,.3,95,.19);box(0,-1.02,.9,.9,.03,.55,225);[rod((q*.3,-1.06,1.0),(-q*.3,-1.06,1.4),.03,25) for q in(-1,1)];soldier(1.9,.5,-.4);woman(-2.0,.4,.6,coat=60,arms='carry');[ball(-30+i*6,34,0,4,60,(1.4,1,.9)) for i in range(11)];house(-9,14,8,6,1,150,60,seed=3,snow=True);cam((.3,-4.4,1.6),(0,0,1.3),36,5)
@S
def desk():
    night(.06);room(60,45,3,False);table(0,0,2.6,1.3);prism([(-.32,0),(.32,0),(.27,.24),(-.27,.24)],-.24,.24,mat(26,.25),loc=(0,.08,.78));o=cyl(-.33,.2,1.05,.055,.66,mat(18,.3));o.rotation_euler=(0,math.pi/2,0);[cyl(-.22+i*.055+(j%2)*.02,-.10-j*.055,.88-.028*j,.018,.02,220,n=10) for i in range(9) for j in range(4)];box(0,.24,1.05,.42,.01,.42,240);[box(0,.232,1.36-i*.04,.32,.004,.012,60) for i in range(6)];cyl(.9,.15,.78,.13,.04,120);rod((.9,.15,.8),(.75,.2,1.45),.015,150);cyl(.68,.2,1.34,.20,.15,60,.06);cyl(.68,.2,1.33,.05,.05,mat(255,emit=40));light('SPOT',(.68,.2,1.33),(.35,.0,.78),60,.05,spot=2);[sheetp(-.85+i*.04,-.1+i*.03,.79+i*.005,.36,.5,232,.2*i,.01,9,0,i) for i in range(4)];man(-.05,.95,0,z=-.42,coat=120,arms='fold',shirt=230,hd=dict(hat='cap',mous=1,old=1,hair=190));light('AREA',(-2,-1.2,2.4),(0,.4,1.1),18,.6);cam((.45,-1.9,1.5),(.0,.35,1.12),42,3.2,(0,.7,1.25))
@S
def rusk():
    dusk(.7,.35);room(110,60,3);box(1.1,2.9,1.2,1.3,.08,1.5,150);box(1.1,2.85,1.3,1.1,.05,1.3,60);folk(0,0,.15,sex='f',h=1.7,res=.009,hres=.0034,coat=40,arms=('fold','fold'),lapel=True,shirt=225,head_=RUSK);[ball(-.09+i*.022,-.135-.012*math.sin(i*.4),1.445-.045*math.sin(i*math.pi/8),.011,240) for i in range(9)];spotl((-2.2,-2.8,2.9),(0,0,1.5),420);light('AREA',(1.8,.8,1.9),(0,0,1.5),35,.5);cam((.12,-1.85,1.56),(0,0,1.44),50,2.6,(0,-.1,1.55))
@S
def soldiers():
    day(1.7,110,200,.7);city(10,34);box(-2.6,2.2,0,2.4,.5,.45,150,bev=.1);[box(-2.6+(i%4)*.6-.9+(j%2)*.25,2.2,.0+j*.24,.6,.45,.24,mat(165,.95),bev=.09) for j in range(4) for i in range(5)];soldier(.0,.4,.15);soldier(-1.5,1.2,.3);soldier(2.2,1.6,-.3);man(.95,-.1,-1.9,coat=60,arms='hold',hd=dict(hat='cap'));car(4.6,4.4,.2);barbed(-9,-4,3,1.3,4);cam((.5,-3.1,1.5),(0,.8,1.3),36,4,(0,.4,1.5))
@S
def mine():
    dusk(1.2,.6,(5,-3,3));ground(60);box(0,9,0,14,5,5,mat(60,.95,noise=.3,bump=1));box(0,6.45,0,3.2,.3,2.8,8);[box(q*1.7,6.3,0,.35,.35,3,90) for q in(-1,1)];box(0,6.3,2.9,3.9,.4,.4,90);rod((-6,12,0),(-3.5,12,11),.18,70);rod((-1,12,0),(-3.5,12,11),.18,70);wheel(-3.5,11.8,10.6,1.3,60);[rod((q*.5,-6,.05),(q*.5,9,.05),.04,130) for q in(-1,1)];[box(0,-5+i*.7,0,1.6,.18,.05,50) for i in range(18)];box(.0,3.6,.35,1.2,1.6,.9,70);r=R(3);[box(r.uniform(-.5,.5),3.6+r.uniform(-.7,.7),1.1+r.uniform(0,.35),.3,.3,.25,18,r.uniform(0,3)) for _ in range(26)];[man(x,y,ro,coat=48,arms='pocket',hd=dict(hat='cap',hatv=40,skin_=150,mouth=-.6)) for x,y,ro in((-1.5,1.0,.2),(-.4,.6,.0),(1.0,.9,-.2),(2.0,1.6,-.3))];[ball(x,y,z,.045,mat(255,emit=30)) for x,y,z in((-1.5,.80,1.86),(-.4,.40,1.86),(1.0,.70,1.86))];spotl((-3,-4,3.6),(0,1,1.2),480);cam((.3,-3.3,1.5),(0,2,1.55),31,5,(0,.8,1.5))
@S
def list_():
    night(.2);box(0,1.0,0,8,.2,4,mat(110,.95,noise=.25,scale=4,bump=.6));r=R(6)
    def g():
        box(0,0,0,1.0,.012,1.35,236);text('INFORMERS',0,-.012,1.17,.17,25)
        for i in range(17):
            for q in(-1,1):box(q*.24-.02*(i%3),-.010,1.08-i*.06,.34-.05*((i*7+q)%4),.005,.022,55)
        for k in(5,11):box(-.24,-.014,1.09-k*.06,.40,.004,.010,20)
    grp(g,0,.88,.95,(0,.02,0));[grp(lambda:box(0,0,0,.5,.01,.7,205),x,.885,z,(0,t,0)) for x,z,t in((-.95,1.0,.1),(.95,1.15,-.06),(1.0,.5,.05),(-1.05,1.8,-.1))];man(-.75,.15,math.pi-.35,coat=44,hd=dict(hat='fedora',hatv=40));light('AREA',(1.8,-1.6,2.6),(0,.9,1.6),55,.4);cam((.35,-1.75,1.6),(.0,.9,1.58),40,3.5)
@S
def night_():
    sky(70,150,.55);key(1.0,(5,-5,6),2);ground(70);street(9,-34,34,seed=36,fl=(3,5),lit=.0);[ball(-3.2+i*1.4,1.4+(i%2),1.26,.03,mat(255,emit=60),(.8,.8,1.6)) or light('POINT',(-3.2+i*1.4,1.2+(i%2),1.4),e=9,size=.03) or man(-3.2+i*1.4,1.75+(i%2),.1,arms='hold',coat=50) for i in range(5)];light('SPOT',(-14,22,1),(6,30,40),90000,.2,spot=.10);light('SPOT',(12,22,1),(-4,30,40),90000,.2,spot=.10);cam((.3,-4,1.4),(0,6,3.4),26)
@S
def flags2():
    day(2.6);city(9,38);box(0,6.2,0,8,1.4,5,120);box(0,5.46,0,2.6,.1,3.2,12);[box(q*.98-(0 if q<0 else 0),4.9,0,.1,1.1,3.1,50) for q in(-1.35,1.35)];flag(-2.8,5.3,4.9,1.3,2.8,44,1);flag(2.8,5.3,4.9,1.3,2.8,44,2);cr=__import__('kit').crowd;man(-.35,1.8,.2,coat=130,arms=('up','up'),hd=dict(hat=None,hair=60,beard=1,mouth=1));woman(-1.35,1.2,1.2,coat=70,arms=('up','fold'));man(.8,2.6,-.1,coat=140,step=.6,hd=dict(hat=None,hair=110));kid(-2.0,1.0,1.3);cr(row(5,-1.6,1.6,4.4),2,step=.5);cr(row(6,2,6,2.4,.3),3,-1.1);cam((.4,-3.6,1.5),(0,3,1.5),32,5,(-.3,1.8,1.5))
@S
def bomb():
    dusk(1.1,.35,(-6,-4,4));city(9,40,snow=False,g=100);c=car(0,2,.3);c.rotation_euler=(.10,-.16,.35);r=R(9)
    for _ in range(70):o=box(r.uniform(-4,4),r.uniform(-1,5),0,r.uniform(.1,.5),r.uniform(.1,.4),r.uniform(.05,.25),r.choice((30,60,110,150)),r.uniform(0,3))
    wheel(-2.2,.2,.06,.42,20).rotation_euler=(0,0,0);smoke(.8,2.2,1.1,13,1.1,60,.45,1.1);fire_(.9,1.9,.9,1.1,9,3);light('POINT',(.9,1.5,1.4),e=160,size=.3);cyl(-.9,0,0,.17,.24,24);[man(2.9,.8,-.9,coat=50,arms='hold'),soldier(-3.1,2.0,.6)];cam((-.3,-3.9,1.35),(.1,1.9,1.15),33,6)
@S
def arrest2():
    dusk(.9,.25,(-5,-4,4));ground(80);box(0,5,0,24,.6,7,mat(100,.95,noise=.25,scale=3,bump=1.0));[man(-2.7+i*1.35,4.0,math.pi+(.1*(i%2)),coat=(60,110,80,44,95)[i],arms='up',hd=dict(hat=None,hair=(40,120,70,190,50)[i])) for i in range(5)];[soldier(q,1.4,math.pi+q*-.1,fine=True) for q in(-1.9,1.7)];spotl((0,-5,5),(0,4.6,1.6),1500,.9);cam((.5,-2.6,1.6),(0,4,1.6),30,6)
@S
def train_():
    day(1.8,105,195,.7);ground(150,snow=True);__import__('kit').train(3.6,3.2,-.10,3);smoke(6.2,2.9,3.7,13,1.2,150,-1.1,.7);r=R(3);[box(-6+r.uniform(-2.2,2.2),.4+r.uniform(-.6,.6),k*.38,.9,.5,.38,185,r.uniform(-.3,.3),bev=.11) for k in range(3) for _ in range(6-k)];[man(-2.4,.2,.9,arms='carry',coat=60),man(-3.6,-.1,-1,arms='carry',coat=90)];soldier(.4,.2,.1);snowfall(260);cam((-1.4,-6.2,1.7),(.8,3,1.75),30,6)
@S
def wagonfire():
    night(.12);ground(80,snow=True);
    for i,x in enumerate((-4.2,0,4.2)):cart(x,5+i*.4,.1*i,lambda:[box(-.9+k*.6,0,.95,.55,1.2,.5,170,bev=.12) for k in range(4)]);fire_(x,4.7+i*.4,1.3,2.4,12,i);light('POINT',(x,3.6,2.4),e=420,size=.8);smoke(x,5.2,3.4,9,1.4,60,.5,.8,i)
    cr=__import__('kit').crowd;cr(row(9,-4.6,4.6,.8,.3),5,math.pi,arms=('up','wave','down','up'),res=.015,hres=.007);cam((-.6,-3.4,1.6),(0,4.4,1.9),29,6)
@S
def widow():
    dusk(.5,.3);room(70,50,2.6,False);folk(0,0,-.2,sex='f',h=1.66,res=.009,hres=.0034,coat=26,arms=('fold','fold'),lapel=False,head_=dict(hat='scarf',scarfv=26,skin_=214,mouth=-1,frown=-.4,old=1));box(.03,-.28,1.05,.24,.03,.32,200);box(.03,-.30,1.08,.19,.02,.26,70);ball(.03,-.312,1.22,.045,200,(1,.3,1.2));spotl((2,-2.3,2.7),(0,0,1.5),330,.6);light('AREA',(-1.7,.6,1.8),(0,0,1.5),26,.4);cam((-.05,-1.75,1.5),(0,0,1.36),48,2.6,(0,-.1,1.5))
@S
def funeral2():
    day(1.6,105,190,.7);city(12,42,fl=(3,4));[flag(-7+i*3.5,11.6,8.6,1.4,4.6,38,i) for i in range(5)];cart(0,3,0);coffin_(0,3,1.35,0,40);[flag(0,2.15,1.95,2.2,.9,44,3,True)];[ob(beast('horse',v=28),(3.3,3+q*.5,0),math.pi/2,1) for q in(-1,1)];[soldier(-3.6+i*1.5,.9,0,fine=True) for i in range(6)];chan(-2.9,3,math.pi/2);varga(-3.8,2.6,math.pi/2);cr=__import__('kit').crowd;cr(row(14,-9,9,6.4,.2),6);snowfall(260);cam((-.8,-3.7,2.0),(0,3,1.5),30,7)
@S
def crate():
    night(.06);room(70,60,3,False);r=R(4)
    def cr_(x,y,z,s=1,rot=0,t='6'):
        def f():box(0,0,0,1.2,.8,.7,mat(115,.8,noise=.25,scale=6));[box(0,q*.41,k,1.24,.03,.10,140) for q in(-1,1) for k in(.02,.3,.58)];[box(k,-.425,0,.10,.03,.7,140) for k in(-.55,.55)];text('ARMY  '+t,0,-.445,.36,.17,25)
        grp(f,x,y,z,rot,s)
    [cr_(-1.3,1.6,0),cr_(0,1.7,0,1,.05),cr_(1.35,1.6,0,1,-.04),cr_(-.6,1.6,.7,1,.08),cr_(.8,1.7,.7),cr_(.1,.3,0,1.05,.12)];lid=box(.75,-.25,.02,1.25,.06,.8,130);lid.rotation_euler=(-.35,.06,.2);[cyl(-.2+i*.13,.28,.74,.045,.34,mat(70,.3,.7)).__setattr__('rotation_euler',(math.pi/2-.2,0,.1)) for i in range(5)];soldier(-2.4,.9,.5);spotl((1.6,-1.8,3.4),(0,.7,.7),340,.8);cam((.1,-2.8,1.55),(0,.9,.85),36,4,(0,.3,.7))
@S
def court():
    night(.2);room(85,50,4.4);box(0,2.6,0,6,1.0,1.75,60);box(0,2.0,1.72,6.3,.5,.1,85);[man(x,3.2,0,z=.75,coat=18,shirt=245,arms='fold',hd=dict(hat=None,hair=215,old=1,mouth=-.8,frown=.6,mous=i==1)) for i,x in enumerate((-1.7,0,1.7))];flag(0,4.2,5.4,1.8,2.4,44,2);box(0,.1,0,2.7,.1,1.0,75);[man(-.75+i*.75,.55,math.pi+.1*(i-1),coat=(110,80,130)[i],arms='carry',hd=dict(hat=None,hair=(50,120,40)[i])) for i in range(3)];[soldier(q*1.75,.6,math.pi) for q in(-1,1)];light('AREA',(-3.4,-1,4.2),(0,2.4,1.6),170,1.4);cam((.5,-3.3,2.0),(0,2,1.75),31,6,(0,2.8,2.1))
@S
def bank():
    day(1.8);city(9,44);box(0,6.6,0,9,3,7.4,mat(185,.9,noise=.06));[cyl(-3.4+i*1.7+(.0),4.7,.5,.36,4.6,215,.31) for i in(0,1,3,4)];box(0,4.7,5.1,8.4,1.2,.75,205);text('BANK OF VELDMARK',0,4.05,5.25,.5,40);prism([(-4.4,0),(4.4,0),(0,1.4)],-.7,.7,200,loc=(0,4.7,5.85));box(0,5.0,.5,1.9,.2,3.2,30);box(0,4.2,0,8.6,2.2,.5,190);box(0,4.86,1.7,1.5,.05,.55,232);text('CLOSED',0,4.82,1.82,.36,25);cr=__import__('kit').crowd;cr(rows(3,9,-3.8,3.8,.2,.95,4),4,math.pi,arms=('up','down','wave'),res=.015,hres=.007);cam((-.8,-4.2,2.3),(0,4,2.5),28,7)
@S
def candle():
    night(.05);room(40,30,3,False);table(0,0,2,1);cyl(-.35,.0,.78,.12,.03,150);cyl(-.35,0,.81,.045,.26,235);cyl(-.35,0,1.07,.005,.03,20);ball(-.35,0,1.13,.022,mat(255,emit=90),(.8,.8,2.0));light('POINT',(-.35,-.05,1.16),e=9,size=.02);chair(.55,.95,0);box(.30,-.12,.78,.62,.42,.02,225,.15);box(.02,.3,.80,.05,.05,.04,70);cyl(.72,.2,.78,.05,.10,40);rod((.72,.2,.85),(.80,.1,1.12),.008,220);def_=ball(.2,.25,.78,.0001,10);cam((.15,-1.5,1.2),(.05,.15,1.0),44,2.8,(-.2,0,1))
@S
def meeting2():
    night(.25);room(70,45,3.6);table(0,.7,3.4,1.2);varga(-.85,1.65,.25,arms='fold');folk(.75,1.65,-.25,sex='f',h=1.7,res=.010,hres=.0038,coat=36,arms='fold',shirt=225,head_=RUSK);[cyl(x,.6,.79,.05,.13,mat(200,.05),.045) for x in(-.4,.35)];cyl(0,.75,.79,.07,.34,mat(60,.08),.05);[sheetp(.0+.1*i,.45,.795+i*.003,.4,.55,238,.2*i,.01,9,0,i) for i in range(3)];light('SPOT',(0,.7,3.4),(0,1.2,1.0),900,.15,spot=2.2);cyl(0,.7,2.9,.4,.22,30,.08);light('AREA',(-2.0,-1.6,2.4),(0,1.5,1.4),95,.6);cam((.1,-2.0,1.5),(0,1.4,1.3),38,4,(0,1.5,1.5))
@S
def veteran2():
    dusk(.6,.3);room(85,55,2.5,False);folk(0,0,-.15,res=.009,hres=.0034,coat=70,belt=True,lapel=False,arms='hold',head_=dict(hat=None,hair=165,mous=1,old=1,mouth=-.8,skin_=186));sheetp(.02,-.40,1.32,.24,.32,238,0,.01,9,1.2,2);spotl((-2,-2.4,2.6),(0,0,1.5),360,.6);light('AREA',(1.6,.7,1.8),(0,0,1.6),30,.4);cam((.1,-1.75,1.58),(0,0,1.45),50,2.4,(0,-.1,1.6))
@S
def tank2():
    dusk(2.2,.6,(-6,-4,4));city(11,46,lit=.2);tk=__import__('kit').tank;tk(-.6,3.0,-1.25);tk(4.8,8.2,-1.3);tk(-5.8,8.6,-1.2);woman(1.9,-.3,math.pi+.4,coat=120,arms='down');__import__('kit').lamp(-3.9,1.6);[rod((-20,3+q,.03),(20,3+q,.03),.03,90) for q in(-.8,.8)];snowfall(280);cam((1.6,-4.4,1.35),(-.2,2.6,1.45),31,6)
@S
def students():
    day(1.8);city(14,48,fl=(3,4));box(0,10,0,16,2,7,170);[cyl(-6+i*2.4,8.6,0,.4,6,200,.34) for i in range(6)];[box(0,7.6-i*.5,0,16,1,.9-.3*i,190) for i in range(3)];r=R(8)
    for i,(x,y) in enumerate(rows(3,7,-3.4,3.4,.6,1.2,7)):(woman if i%3==0 else man)(x,y,r.uniform(-.2,.2),coat=r.choice((60,100,130,44)),arms=('up','down') if i%2 else 'wave',fine=y<2.2,step=.8,seed=i%3,hd=dict(hat=None if i%3==0 else r.choice((None,'cap')),hair=r.choice((35,70,120)),mouth=.4))
    [sign(-2.0+i*2.1,1.5,0,R(i+3),0) for i in range(3)];cam((.4,-3.4,1.3),(0,2.4,1.75),30,5,(0,.7,1.5))
@S
def ship2():ship();[soldier(-1.0+i*1.1,-3.4,0,fine=True) for i in range(1)];box(-5,-3.6,0,.2,.2,1.2,60)
@S
def gramophone():
    night(.10);room(70,45,2.4);table(0,.3,2.4,1.1);box(0,.35,.78,.62,.62,.28,mat(75,.3,noise=.3,scale=4),bev=.02);cyl(0,.30,1.06,.27,.03,mat(14,.25),n=40);cyl(0,.30,1.092,.09,.002,200)
    V=[];F=[];n=28;m=14
    for j in range(m+1):
        t=j/m;c=(.24-.32*t+.05*math.sin(t*3),.52-.30*t*t*1.4,1.10+.62*t-.02*t*t);rad=.022+.36*t**2.6
        ax=Vector((-.45*t,-1.0*t-.1,.9*(1-t)+.25)).normalized();u=ax.cross(Vector((0,0,1))).normalized();w=ax.cross(u)
        for i in range(n):a=i*2*math.pi/n;q=Vector(c)+(u*math.cos(a)+w*math.sin(a))*rad*(1+.05*t*math.cos(a*8));V.append(tuple(q))
    for j in range(m):
        for i in range(n):F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    ob(pyd(V,F,True),m=mat(165,.25,.8));rod((.30,.42,1.12),(.10,.22,1.11),.012,190);box(-.85,.1,.78,.36,.36,.02,215,.3);light('AREA',(-1.6,-1.6,2.2),(0,.3,1.3),42,.5);light('AREA',(1.6,1,2),(0,.3,1.3),16,.4);cam((.15,-2.15,1.6),(0,.2,1.36),38,3,(0,.2,1.3))
@S
def nurse():
    day(1.2);room(185,120,3,False);folk(0,0,.1,sex='f',h=1.68,res=.009,hres=.0034,coat=205,arms='hold',lapel=False,apron=240,head_=dict(hat='scarf',scarfv=244,hair=60,skin_=212,mouth=-.4));box(.02,-.32,1.18,.30,.05,.02,150);cyl(.05,-.34,1.2,.03,.12,mat(120,.1));[box(1.9+i*1.7,1.9,.35,.95,2,.2,232) or [rod((1.45+i*1.7+q,.9,0),(1.45+i*1.7+q,.9,1.05),.03,215) for q in(0,.9)] for i in(-3,-2,0,1)];light('AREA',(-3,-1.6,3),(0,0,1.4),110,1);cam((.15,-1.9,1.55),(0,0,1.4),46,2.6,(0,-.1,1.55))
@S
def hospital():
    day(1.0);room(180,120,7,False)
    for i in range(5):
        for q in(-1,1):
            x=q*2.1;y=-.6+i*1.55;box(x,y,.38,1.9,.86,.2,235,bev=.05);box(x+q*.62,y,.58,.42,.62,.13,245,bev=.05);[rod((x+q*.98,y+k*.42,0),(x+q*.98,y+k*.42,1.05),.028,200) for k in(-1,1)];rod((x+q*.98,y-.42,1.02),(x+q*.98,y+.42,1.02),.028,200);ball(x+q*.60,y,.78,.115,(205,190)[i%2],(1,.8,.95));ball(x-q*.15,y,.62,1,205,(.72,.33,.16))
    [folk(x,y,r_,sex='f',h=1.68,res=.012,hres=.005,coat=205,arms='carry',lapel=False,apron=240,head_=dict(hat='scarf',scarfv=244,hair=60,skin_=212)) for x,y,r_ in((-.45,1.2,-.4),(.5,4.0,.5))];[box(-4+i*2.7,6.9,1.6,1.3,.1,2.6,mat(250,emit=2.2)) for i in range(4)];light('AREA',(0,-1,4.6),(0,2,.5),200,3);cam((.1,-3.6,1.65),(0,2.6,.95),28,6,(-.4,1.2,1.4))
@S
def prison():
    sky(70,150,.55);key(1.0,(5,-5,6),2);ground(60);box(0,10,0,30,1,6.5,mat(80,.95,noise=.2,bump=.8));box(6.4,9.6,0,3,3,10,95);box(6.4,9.6,10,3.6,3.6,.5,60);barbed(-15,4,9.4,1.2,10).__class__;light('SPOT',(6.4,8,10.4),(-1.2,2.5,0),26000,.15,spot=.34,blend=.25);[man(x,y,ro,coat=130,step=1,arms='down',hd=dict(hat=None,hair=60)) for x,y,ro in((-1.9,3.0,-1.4),(-.7,2.2,-1.3),(.6,2.8,-1.5))];ball(6.4,8,10.4,.4,mat(255,emit=40));cam((-1.2,-4.4,1.5),(.6,6,2.9),28)
@S
def barricade2():
    barricade();cr=__import__('kit').crowd;cr(row(7,-4,4,6,.3),4,z=.9,signs=.3);fire_(3.6,2.4,.0,1.3,9,2);light('POINT',(3.6,2.0,1.0),e=120,size=.3)
@S
def car_():
    day(1.8,100,195,.7,(5,-4,3));ground(160,snow=True);[ball(-34+i*6,38,0,4+i%3,60,(1.4,1,1)) for i in range(13)];__import__('kit').car(0,.6,-.35);r=R(2);[box(-.75+(i%3)*.62-.2,.75-.1*(i%2),1.78+(i//3)*.30,.58,.7,.30,(75,120,50,95,140)[i%5],-.35,bev=.03) for i in range(8)];smoke(-2.4,1.6,.3,8,.7,170,-.6,.5);soldier(3.4,1.9,.4);box(4.9,2.6,1.3,1.4,.06,.6,220);rod((4.9,2.66,0),(4.9,2.66,1.9),.05,50);text('TARN',4.9,2.55,1.42,.42,25);cam((.6,-4.6,1.3),(.3,.8,1.15),35,5)
@S
def clock():
    night(.18);box(0,2,0,5.2,3,14,mat(125,.95,noise=.2,scale=2,bump=.5));cyl(0,.46,7,1.75,.12,mat(235,.4,emit=1.6),n=60).rotation_euler=(math.pi/2,0,0);bpy.ops.mesh.primitive_torus_add(major_radius=1.8,minor_radius=.12,location=(0,.36,7),rotation=(math.pi/2,0,0),major_segments=64);C.object.data.materials.append(M(60))
    for i in range(12):a=i*math.pi/6;o=box(1.5*math.sin(a),.32,7+1.5*math.cos(a)-.14,.08 if i%3 else .13,.03,.28,20);
    rod((0,.28,7),(-.95,.28,7.55),.055,16);rod((0,.25,7),(.0,.25,8.3),.04,16);cyl(0,.36,7,.1,.14,20).rotation_euler=(math.pi/2,0,0);[box(q*2.2,.4,4.6,.5,.3,5,100) for q in(-1,1)];box(0,.4,9.3,5.6,.6,.5,100);snowfall(160,((-3,3),(-2,0),(4.6,9.6)),.022);light('AREA',(-4,-5,10),(0,.5,7),220,1);cam((.6,-6.4,5.2),(0,.4,7),46)
@S
def square():
    day(1.8,120,210,.8);city(20,50,fl=(3,4));palace(0,26,.8);r=R(4)
    pg=lambda x,y,ro,v:grp(lambda:[ball(0,0,.13,1,v,(.07,.14,.075)),ball(0,-.13,.22,.05,v-20),rod((0,.12,.13),(0,.26,.10),.03,v-20),rod((0,-.17,.215),(0,-.21,.205),.012,30)],x,y,0,ro,1.25)
    [pg(r.uniform(-1,1)*(1.4+y*.55),y,r.uniform(0,6),r.choice((90,120,150,70))) for y in [r.random()**1.5*11-1.6 for _ in range(70)]];__import__('kit').lamp(-3.4,5);__import__('kit').lamp(4.2,8);man(2.6,7,2.8,coat=40,fine=False);cam((0,-4.4,.95),(0,6,1.6),30,5,(0,.5,.3))
@S
def soldiers2():
    day(1.5,105,195,.7,(4,5,3));ground(165,snow=True);[soldier(-1.8+i*.95+(i%2)*.3,1.2+i*1.15,math.pi+.15*(i%3-1),gun=False,step=.9,fine=i<3) for i in range(8)];r=R(3)
    for i in range(6):rod((-2.8+i*.24,.1,.02),(-2.2+i*.10,.35,1.25),.02,30);
    for i in range(5):o=soldier(0,0,0,gun=False) if False else ob(head(res=.0075,hat='helmet',hair=None,hatv=78,skin_=20) if False else _me('hel',lambda:skin(lambda p:np.maximum(el(p,(0,.010,.048),(.112,.128,.108)),-el(p,(0,.01,.03),(.10,.116,.10))),(-.2,-.2,-.06),(.2,.2,.18),.007,lambda V:np.full(len(V),76.))),(-1.4+i*.52+r.uniform(-.1,.1),-.15+r.uniform(-.25,.25),.05),r.uniform(0,6),1.25)
    [ball(-34+i*6,40,0,4+i%3,60,(1.4,1,1)) for i in range(13)];house(8,26,8,6,2,120,60,seed=4,snow=True);snowfall(200);cam((-.8,-3.0,1.25),(.3,3.6,1.05),32,6,(0,1.2,1.2))
from kit import _me
@S
def general2():
    dusk(1,.4);room(100,55,4);[flag(q*2.0,3.7,5.0,1.8,4.4,42,q) for q in(-1,1)];box(0,-.55,0,1.3,.55,1.12,50,bev=.04);[rod((x,-.6,1.1),(x*.9,-.72,1.36),.012,180) or cyl(x*.9,-.74,1.33,.055,.12,190) for x in(-.36,-.12,.12,.36)];varga(0,.05,0,arms=('up','fold'),hd=dict(mouth=-1,frown=1));[soldier(q*1.5,1.0,0) for q in(-1,1)];spotl((-2.8,-4,4.4),(0,0,1.5),1100);light('AREA',(2.6,-.6,2),(0,0,1.5),50,.8);cam((-.5,-3.1,1.2),(0,0,1.58),42,3.2,(0,0,1.6))
@S
def list2():
    night(.2);table(0,0,4,2.6);box(0,0,.785,1.5,1.05,.05,60,.05);box(-.36,0,.835,.70,.98,.03,235,.05);box(.36,.03,.835,.70,.98,.03,238,.05);[box(q*.36+.05*.0-.03*(i%3==2),.38-i*.048,.866,.56-.12*((i*5+q)%3),.012,.002,50,.05) for i in range(17) for q in(-1,1)];rod((.30,-.38,.88),(.68,-.10,.95),.014,20);cyl(.95,.35,.79,.07,.10,30);o=ball(-.85,-.5,.9,.0001);light('AREA',(-1.4,1.0,1.9),(0,0,.8),36,.3);cam((.3,-1.35,1.85),(.0,-.02,.85),42,3.4,(0,-.1,.86))
@S
def train2():
    sky(70,150,.55);key(1.0,(5,-5,6),2);ground(120,snow=True);box(0,-2.2,0,40,4.4,.9,130);[cyl(-6+i*4,-.6,.9,.12,3.2,50) for i in range(4)];box(0,-1.2,4.1,40,4.4,.2,45);[cyl(-6+i*4+2,-1.2,3.7,.24,.18,30,.05) or ball(-4+i*4,-1.2,3.68,.09,mat(255,emit=60)) or light('POINT',(-4+i*4,-1.3,3.5),e=420,size=.1) for i in range(4)];__import__('kit').train(5.2,2.4,0,3);smoke(8,2.4,3.8,12,1.2,150,-1.0,.6);smoke(1.0,1.6,.6,7,.7,190,-.4,.4);man(.4,-1.2,math.pi-.4,z=.9,coat=44,arms=('up','down'),hd=dict(hat='fedora'));woman(-.6,-1.0,math.pi+.3,z=.9,coat=110,arms='down');kid(-1.3,-1.1,math.pi,z=.9);[box(-1.9+i*.5,-1.7,.9,.42,.2,.32,(60,95)[i%2],bev=.03) for i in range(2)];box(-3.2,-.9,3.0,1.6,.08,.45,225);text('21:40',-3.2,-.96,3.08,.34,25);cam((-1.4,-5.6,2.3),(.4,1.0,1.95),31,5,(0,-1,2))
@S
def kitchen():
    dusk(.9,.3,(-5,-4,3));city(8,52,lit=.35);cyl(0,1.2,.35,.62,.75,mat(35,.4,.5));[rod((.45*math.cos(a),1.2+.45*math.sin(a),0),(.45*math.cos(a),1.2+.45*math.sin(a),.4),.04,40) for a in(0,2.1,4.2)];cyl(0,1.2,1.04,.56,.03,150);fire_(0,1.0,.02,.5,8,2);light('POINT',(0,.5,.3),e=40,size=.15);smoke(0,1.2,1.2,8,.5,200,.25,.5);woman(.75,1.8,-.35,coat=100,apron=230,arms=('carry','hold'),hd=dict(hat='scarf',scarfv=210));rod((.4,1.4,1.05),(.55,1.5,1.7),.02,120);[(woman if i%2 else man)(-1.1-i*.72,1.0+.12*i,1.4,coat=(60,90,44,110,70)[i],arms='carry',seed=i%3) for i in range(5)];[cyl(-1.42+.05*0-i*.72+.68*0+.0,.98+.12*i-.0,1.05,.07,.07,215,.10) for i in range(0)];kid(-.75,.35,1.0,arms='carry',hd=dict(hat='cap'));light('AREA',(2.4,-2.6,3),(0,1,1.2),55,1);cam((.7,-3.0,1.5),(-.4,1.2,1.15),33,4.5,(0,1.2,1.3))
@S
def lakehouse():
    day(1.8,120,215,.8,(6,-3,3));ground(190,snow=True);quad([(-60,-.2,.02),(60,-.2,.02),(60,-14,.02),(-60,-14,.02)],mat(105,.04,bump=.12,scale=.8));house(0,7,8,6,2,170,60,seed=5,snow=True,lit=.4);smoke(2,9.4,9.8,8,.6,190,.5,.4);barbed(-9,-4.6,4,1.2,4);barbed(4.6,9,4,1.2,4);soldier(3.4,3.2,-.2);r=R(6);[[cyl(X,Y,.6+k*1.3,1.7-k*.42,1.9,42,.1,n=9) for k in range(4)] for X,Y in [(r.uniform(-24,-7) if i%2 else r.uniform(7,24),r.uniform(9,20)) for i in range(26)]];[prism([(-34+i*17,0),(-10+i*17,0),(-22+i*17,13+i%2*5)],0,.2,185,loc=(0,60,0)) for i in range(4)];kid(-1.6,2.4,.2,coat=60);woman(-2.4,2.6,.1,coat=110);box(-5.8,.6,.15,4,1.0,.12,90);cam((-.8,-9.6,2.0),(0,6,2.9),31)
@S
def archive():
    night(.05);[box(q*1.9,1.6+k*2.0,0,.9,1.7,3.6,70) for q in(-1,1) for k in range(4)];r=R(2);quad([(-9,-5,0),(9,-5,0),(9,12,0),(-9,12,0)],mat(50,.6));box(0,10,0,12,.2,5,50)
    for q in(-1,1):
        for k in range(4):
            for z in range(5):
                box(q*1.44,1.6+k*2,.08+z*.7,.06,1.66,.04,110)
                for j in range(7):h=r.uniform(.34,.56);box(q*1.50,.92+k*2+j*.225,.12+z*.7,.35,.19,h,r.choice((150,190,120,215,95)))
    folk(.05,2.2,.1,res=.010,hres=.004,coat=90,arms='hold',head_=ROTH);cyl(.05,1.85,1.22,.07,.18,mat(200,.1));ball(.05,1.85,1.31,.045,mat(255,emit=60));light('POINT',(.05,1.72,1.45),e=26,size=.06);light('AREA',(0,-1.8,3.3),(0,2,1.4),16,1);cam((.1,-1.5,1.55),(0,2.6,1.45),34,3.2,(0,2.1,1.5))
@S
def handshake():
    day(1.0);room(120,70,3);man(-.57,0,1.45,coat=36,arms=('point','fold'),hd=dict(hat=None,hair=180,old=1,mous=1,fat=.6));man(.57,-.02,-1.45,coat=95,arms=('fold','point'),hd=dict(hat='cap'));[man(x,1.4,0,coat=c,fine=False) for x,c in((-1.7,60),(-.4,40),(.7,80),(1.8,50))];light('AREA',(-1.5,-3,3),(0,0,1.3),110,1.2);cam((.1,-2.9,1.5),(0,0,1.36),40,3.6,(0,0,1.4))
@S
def podium3():
    dusk(1.4,.5,(-6,-3,5));city(12,72,fl=(3,4));[flag(q*2.6,3.2,6.2,1.7,5.2,42,q) for q in(-1,0,1)];box(0,2.2,0,6,1.6,1.3,70);box(0,1.75,1.3,1.2,.45,1.0,45);varga(0,2.25,0,z=1.3,arms=('point','up'),hd=dict(mouth=-1,frown=1));[soldier(q*1.9,2.2,0,z=1.3) for q in(-1,1)];cr=__import__('kit').crowd;cr(rows(2,10,-4,4,-.9,.9),8,math.pi,arms=('up','down','fold','down'),res=.015,hres=.007);cam((.5,-3.9,1.9),(0,2,2.35),31,6,(0,1.8,2.2))
@S
def coffin():
    night(.10);room(80,45,4.4);coffin_(0,1.2,1.0,0,45);box(0,1.2,.0,2.5,1.1,.98,36);flag(0,.62,1.02,2.3,.9,44,1,True);[cyl(x,2.0,0,.05,1.3,170) and cyl(x,2.0,1.3,.04,.3,240) and ball(x,2.0,1.66,.03,mat(255,emit=60),(.8,.8,1.8)) and light('POINT',(x,1.8,1.7),e=22,size=.03) for x in(-1.35,-.95,.95,1.35)];[soldier(q*1.95,1.7,-q*.3) for q in(-1,1)];varga(0,2.4,0,arms='fold');light('AREA',(0,-2,4.4),(0,1.4,1),170,1.6);cam((-.4,-3.0,1.7),(0,1.3,1.2),33,5,(0,1.2,1.2))
@S
def court2():
    day(1.0,120,200,.4);room(130,70,4.4);table(0,1.9,5,1.2,.95,cloth=50);[man(x,2.8,0,z=.25,coat=30,shirt=245,arms='fold',hd=dict(hat=None,hair=(200,150,215)[i],old=1,beard=i==0,mous=i==2)) for i,x in enumerate((-1.5,0,1.5))]
    def sc_():rod((0,0,0),(0,0,.95),.02,180);rod((-.4,0,.9),(.4,0,.9),.015,180);[cyl(q*.4,0,.45,.05,.03,190,.15) or [rod((q*.4,0,.9),(q*.4+.13*math.cos(a),.13*math.sin(a),.48),.004,190,4) for a in(0,2.1,4.2)] for q in(-1,1)];cyl(0,0,0,.14,.04,160)
    grp(sc_,-.75,1.7,.96);r=R(3);[box(.85+r.uniform(-.04,.04),1.7,.96+i*.035,.42,.55,.03,225-(i%3)*15,r.uniform(-.15,.15)) for i in range(14)];folk(.5,.2,math.pi+.5,res=.010,hres=.004,coat=84,arms='point',head_=ROTH);cr=__import__('kit').crowd;cr(row(6,-4.4,-1.2,.6,.2),4,2.6);light('AREA',(-3.4,-1.6,3.8),(0,2,1.4),170,1.4);cam((-.2,-2.6,1.75),(.1,2,1.4),33,5,(0,2,1.4))
@S
def crowd2():
    day(1.8,115,205,.75);ground(165,snow=True);palace(0,17,1);cr=__import__('kit').crowd;cr(rows(2,9,-4,4,.2,1.0,1),11,math.pi,arms=('up','wave','up'),signs=.25,res=.015,hres=.008);cr(rows(9,17,-11,11,2.4,1.15,5),12,math.pi,signs=.12);cam((0,-3.6,2.6),(0,12,4.0),26)
@S
def ballot():
    day(.9);room(125,75,3.2);table(0,.4,2.6,1);box(0,.35,.78,.75,.55,.75,mat(95,.5,noise=.25,scale=5),bev=.02);box(0,.35,1.53,.26,.05,.012,10);text('VOTE',0,.06,1.02,.26,235);box(0,.062,.98,.6,.01,.36,60);woman(-.85,.9,.9,coat=80,arms=('point','fold'),hd=dict(hat='scarf',old=1));grp(lambda:box(0,0,0,.18,.01,.26,245),-.05,.35,1.48,(0,.12,0));[(woman if i%2 else man)(1.0+i*.7,1.1+.2*i,-.9,coat=(60,110,44,90)[i],seed=i%3) for i in range(4)];light('AREA',(-2,-2,3.4),(0,.5,1.2),110,1.2);cam((.2,-2.3,1.6),(0,.5,1.25),40,3.6,(0,.4,1.3))
@S
def general3():
    dusk(1.6,.7,(5,-5,5));box(0,6,0,22,2,14,mat(105,.9,noise=.05));box(0,4.9,4.4,3.2,.2,4.2,24);box(0,4.1,3.9,8,1.9,.4,190);[cyl(-3.7+i*.46,3.3,4.3,.10,.75,200,.07) for i in range(17)];box(0,3.3,5.0,8,.35,.16,205);[flag(q*2.9,3.1,5.0,1.9,4.2,34,q) for q in(-1,1)];varga(0,3.9,0,z=4.35,arms=('salute','down'),hd=dict(mouth=-1,frown=1));[soldier(q*1.6,4.1,0,z=4.35) for q in(-1,1)];tk=__import__('kit').tank;tk(-3.6,.4,-1.3);tk(4.2,.8,-1.75);cam((.8,-6.2,1.7),(0,3.4,4.0),30)
@S
def press():
    night(.12);room(70,55,5,False);box(0,2.4,0,5.4,2.0,.7,46);[box(q*2.4,2.4,.7,.35,2.0,2.4,52) for q in(-1,1)]
    for y,z,rr in((1.75,1.25,.42),(2.7,1.25,.42),(2.2,2.15,.48),(3.2,2.4,.38)):o=cyl(-2.3,y,z,rr,4.6,mat(120,.25,.8),n=40);o.rotation_euler=(0,math.pi/2,0)
    [wheel(2.75,y,z,r_,95,8,math.pi/2,.06) for y,z,r_ in((1.7,1.2,.6),(2.7,2.1,.7))]
    V=[];F=[];pa=[(1.31,.95),(1.2,1.3),(1.28,1.6),(1.7,1.72),(1.9,1.9),(1.7,2.3),(2.1,2.68),(2.6,2.6),(3.2,2.82),(4.0,2.9)]
    for y,z in pa:V+=[(-1.7,y,z),(1.7,y,z)]
    ob(pyd(V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pa)-1)],True),m=235);pp=[(1.31,.95),(.5,.78)];quad([(-1.7,1.31,.95),(1.7,1.31,.95),(1.7,.35,.80),(-1.7,.35,.80)],236);[box(q,.85,.90,.7,.55,.004,130).__setattr__('rotation_euler',(.15,0,0)) for q in(-1.1,0,1.1)];[box(-.9+k*.9,-.25,i*.05,.62,.48,.045,225-(i%2)*20,.02*(i%5)) for k in range(3) for i in range(9)];man(1.9,.3,.6,coat=95,arms='hold',hd=dict(hat='cap',mous=1,old=1,hair=190));spotl((-2.6,-3,4.2),(0,1.8,1.3),900,.8);light('AREA',(3,0,3.6),(0,2,1.4),50,.8);cam((-.6,-2.9,1.8),(.1,1.7,1.3),30,5)
@S
def tailor():
    night(.12);room(105,65,2.6);cyl(0,.3,0,.05,1.0,50);ob(person(coat=50,arms='down',res=.012,hand=50,trous=70,boots=70),(0,.3,.1),.1);cyl(0,.29,1.53,.055,.10,150);ball(0,.29,1.66,.05,150);[rod((-.27,.12,1.45),(.25,.10,1.40),.012,235),rod((.25,.10,1.40),(.30,.05,.85),.012,235)];table(-1.6,.5,1.2,.9);[box(-1.6,.5,.78+i*.09,.9,.5,.085,(120,60,180,90)[i],bev=.03) for i in range(4)];o=box(1.3,.1,0,.45,.45,.45,70);chair(1.3,.1,-.5);[rod((1.1,2.4,1.9),(2.6,2.4,1.9),.02,150)]+[box(1.3+i*.25,2.4,1.0,.18,.35,.85,(40,90,60,120,50)[i]) for i in range(5)];light('AREA',(-1.8,-1.8,2.8),(0,.3,1.2),60,.6);cam((.2,-2.3,1.45),(0,.4,1.15),38,3.6,(0,.2,1.3))
@S
def piano():
    dusk(.7,.3);ground(110,snow=True);city(5,54,lit=.3)
    def f():
        box(0,0,0,1.5,.62,1.25,mat(30,.2));box(0,-.42,.68,1.45,.32,.08,30);[box(-.68+i*.0482,-.45,.76,.042,.22,.015,240) for i in range(29)];[box(-.655+i*.0482,-.40,.775,.022,.13,.02,12) for i in range(28) if i%7 not in(2,6)]
    g=grp(f,0,1,0,.15);g.rotation_euler=(.22,.10,.2);g.location=(0,1,.1);r=R(3);[box(r.uniform(-1.6,1.6),r.uniform(-1,.6),.01,.05,.24,.02,r.choice((240,235,20)),r.uniform(0,3)) for _ in range(16)];[sheetp(r.uniform(-2,2),r.uniform(-1.2,.8),.02,.24,.32,235,r.uniform(0,3),.02,5,0,i) for i in range(7)];ob(head(res=.006,hat='fedora',hair=None,hatv=50,skin_=50) if False else _me('fed',lambda:skin(lambda p:np.minimum(np.maximum(np.sqrt((p[...,0]/.88)**2+p[...,1]**2)-.10,np.abs(p[...,2]-.05)-.05),np.maximum(np.sqrt((p[...,0]/.88)**2+p[...,1]**2)-.16,np.abs(p[...,2]-.004)-.005)),(-.2,-.2,-.03),(.2,.2,.13),.007,lambda V:np.full(len(V),52.))),(1.15,-.7,.03),1,1.2);spotl((-3,-3.6,3.8),(0,.6,.6),1500);cam((-.2,-3.0,1.35),(0,.6,.62),38,4,(0,.4,.7))
@S
def riverhat():
    day(1.2,95,180,.6,(5,3,3));ground(150,snow=True).location=(0,-121.2,0);quad([(-60,-1.2,-.35),(60,-1.2,-.35),(60,50,-.35),(-60,50,-.35)],mat(60,.03,bump=.35,scale=1.1));sh=lambda x:grp(lambda:[ball(0,0,.07,1,30,(.06,.15,.065)),cyl(0,.08,.06,.062,.30,30,.07),box(0,-.02,0,.12,.32,.03,18)],x,-1.75,0,math.pi+.05,1.25);sh(-.14);sh(.12);[rod((-.14,-1.62,.12),(0,-1.60,.02),.008,200),rod((.12,-1.62,.12),(0,-1.60,.02),.008,200)];ob(_me('cap_',lambda:skin(lambda p:su(np.maximum(el(p,(0,.012,.02),(.112,.128,.040)),-p[...,2]),np.maximum(el(p,(0,-.10,.006),(.075,.062,.010)),p[...,1]+.03),.008),(-.16,-.2,-.03),(.16,.17,.08),.006,lambda V:np.full(len(V),70.))),(.62,-1.8,.02),.6,1.35);[rod((x,-1.0,-.4),(x+.04,-1.0,h),.01,90,5) for x,h in [(-1.9+i*.11+(i%3)*.04,.4+(i*7%5)*.12) for i in range(12)]+[(1.2+i*.12,.35+(i*3%5)*.12) for i in range(10)]];[ball(-30+i*6,46,0,4+i%3,55,(1.5,1,1)) for i in range(11)];bpy.context.scene;cam((.12,-3.3,.85),(.05,-1,.18),40,3.2,(0,-1.75,.15))
@S
def envelope():
    night(.2);table(0,0,3,2);box(-.05,0,.785,.86,.56,.02,222,.12);prism([(-.43,0),(.43,0),(0,.33)],-.004,.004,205,loc=(-.08,.27,.808)).rotation_euler=(-math.pi/2,0,.12);r=R(3);[box(.12+i*.05,.20-i*.03,.812+i*.004,.5,.24,.004,(195,180,205)[i%3],.5+.12*i) for i in range(6)];[ [box(.12+i*.05,.20-i*.03,.817+i*.004,.36,.13,.001,120,.5+.12*i)] for i in(5,)];sheetp(-.50,-.36,.79,.34,.22,238,-.25,.01,4,0,2);cyl(.56,-.36,.785,.08,.018,190);cyl(.62,-.32,.80,.08,.018,185);light('AREA',(-1.2,1,1.7),(0,0,.8),28,.3);cam((.1,-1.15,1.6),(0,-.02,.8),46,3.4,(0,0,.82))
@S
def handpress():
    night(.12);room(100,65,2.6);table(0,.4,1.8,1.0);box(0,.4,.78,.9,.7,.12,40);[box(q*.38,.45,.9,.10,.16,.95,46) for q in(-1,1)];box(0,.45,1.82,.95,.2,.14,46);cyl(0,.45,1.25,.05,.6,120);box(0,.42,1.18,.62,.5,.08,60);rod((0,.40,1.62),(.75,-.15,1.68),.022,150);ball(.76,-.16,1.68,.045,60);box(0,.33,.905,.55,.45,.01,238);[sheetp(-.75,.2,.79+i*.006,.36,.5,235,.05*i,.004,8,0,i) for i in range(8)];man(1.05,.35,-1.1,coat=130,arms=('up','fold'),hd=dict(hat=None,hair=40));woman(-1.1,.9,.6,coat=90,arms='hold',hd=dict(hat=None,hair=90));kid(-.2,1.5,0,h=1.55,coat=60,hd=dict(hat='cap'));light('AREA',(-1.6,-1.9,2.8),(0,.4,1.3),60,.6);cam((.05,-2.3,1.55),(0,.5,1.28),38,3.6,(0,.4,1.3))
@S
def empty():
    dusk(.8,.35,(5,2,4));room(120,70,3);box(1.6,2.94,1.2,1.4,.06,1.7,mat(250,emit=2.4));[box(1.6,2.88,1.2+k,1.4,.05,.05,150) for k in(0,.85,1.7)];box(1.6,2.88,1.2,.05,.05,1.7,150);table(-.2,.9,2.4,1.1);chair(-.2,1.9,0,50);box(-1.9,2.95,1.5,.9,.04,1.15,75);box(-1.9,2.92,1.56,.78,.03,1.03,190);cyl(.6,.8,.78,.12,.02,110);cyl(-.6,.7,.78,.035,.10,mat(180,.1));light('AREA',(1.6,2.7,2.2),(-.2,.6,.5),70,1.2);cam((.2,-2.6,1.6),(-.1,1.5,1.15),34,6)
# ---- light news
@S
def football():
    day(2.6,120,215,.8);ground(130);[rod((q*3.6,7,0),(q*3.6,7,2.5),.06,235) for q in(-1,1)];rod((-3.6,7,2.5),(3.6,7,2.5),.06,235);[rod((-3.6+i*.45,7.05,0),(-3.6+i*.45,7.7,2.5),.008,170,4) for i in range(17)];[rod((-3.6,7.7-.65*(1-k/6),k*.42),(3.6,7.7-.65*(1-k/6),k*.42),.008,170,4) for k in range(7)];o=man(.9,5.4,.2,coat=60,arms='up',shirt=60,lapel=False,open_=False,hd=dict(hat='cap'));man(-1.1,1.6,2.9,coat=205,trous=230,step=1,lapel=False,open_=False,arms=('wave','down'),hd=dict(hat=None));man(-2.8,3,2.2,coat=205,trous=230,step=1,lapel=False,open_=False,hd=dict(hat=None));man(2.7,2.6,2.6,coat=50,trous=230,step=1,lapel=False,open_=False,hd=dict(hat=None));ball(-1.6,4.2,2.0,.17,190);cr=__import__('kit').crowd;cr(rows(2,18,-10,10,10,.9),4,arms=('up','down','wave'));cam((-.6,-3.0,1.3),(0,5,1.5),32,6)
def pet(k,v,s,L):
    room(140,90,2,False);ob(beast(k,v=v),(0,0,0),.18,s);light('AREA',(-1.4,-1.6,1.8),(0,0,.3),35,.6);light('AREA',(1.5,.6,1),(0,0,.3),12,.4)
@S
def cat():day(.6);pet('cat',95,1.5,0);box(0,.95,0,1.6,.1,1.0,90);[box(-.6+i*.4,.88,.1+k*.3,.36,.05,.26,130) for i in range(4) for k in range(3)];cyl(0,-.02,.415,.082,.07,50);box(0,-.03,.39,.0,.0,.0,30);[ball(q*.045,-.172,.628,.024,mat(225,.1),(1,.6,1)) and ball(q*.045,-.186,.628,.010,6,(.6,.6,1.5)) for q in(-1,1)] if False else None;cam((-.5,-1.35,.82),(.02,0,.50),50,3,(0,-.1,.6))
@S
def dog():day(.6);pet('dog',150,1.15,0);box(0,1,.45,2.4,.5,.08,75);box(0,1.25,.5,2.4,.08,.8,75);[box(-1+i*1.0,1.6,1.2,.8,.05,1.0,mat(240,emit=1.6)) for i in range(3)];cam((-.55,-1.5,.92),(0,0,.58),48,3,(0,-.2,.7))
@S
def rain():
    day(.6,80,150,.7);ground(90);street(9,seed=60,lit=.4);quad([(-9,-3,.02),(9,-3,.02),(9,8,.02),(-9,8,.02)],mat(60,.05,bump=.1,scale=3))
    def um(x,y,v):
        V=[(0,0,.42)];F=[];n=16
        for j in range(1,5):
            for i in range(n):a=i*2*math.pi/n;r_=.62*j/4*(1-.03*(i%2));V.append((r_*math.cos(a),r_*math.sin(a),.42*(1-(j/4)**2)))
        for i in range(n):F.append((0,1+i,1+(i+1)%n));[F.append((1+j*n+i,1+(j+1)*n+i,1+(j+1)*n+(i+1)%n,1+j*n+(i+1)%n)) for j in range(3)]
        ob(pyd(V,F,True),(x,y-.26,1.95),0,1,mat(v,.4));rod((x,y-.30,1.2),(x,y-.26,2.4),.012,140)
    [((woman if i%2 else man)(x,y,ro,coat=c,arms='hold',step=.7),um(x,y,v)) for i,(x,y,ro,c,v) in enumerate(((-1.3,.8,.2,50,24),(.3,1.6,-.1,110,60),(1.9,.7,-.4,44,34),(-3,3,.3,80,40),(3.4,4,.1,60,28)))];r=R(3);V=[];F=[]
    for i in range(700):x,y,z=r.uniform(-6,6),r.uniform(-2,8),r.uniform(0,5);k=len(V);V+=[(x,y,z),(x+.006,y,z),(x+.046,y,z+.34),(x+.040,y,z+.34)];F.append((k,k+1,k+2,k+3))
    ob(pyd(V,F),m=mat(235,emit=.5));cam((.2,-4,1.5),(0,1.6,1.35),35,5,(0,1,1.5))
def stage():
    night(.04);quad([(-9,-5,0),(9,-5,0),(9,5,0),(-9,5,0)],mat(70,.3,noise=.2));[cyl(-6+i*.42,3.4+.12*math.sin(i*1.3),0,.24,6,40,n=12) for i in range(30)]
@S
def singer():stage();folk(0,0,.05,sex='f',h=1.7,res=.010,hres=.004,coat=205,lapel=False,open_=False,arms=('wave','fold'),head_=dict(hair=30,skin_=218,mouth=1));cyl(0,0,.02,.36,.95,205,.17);spotl((-2.5,-4,5),(0,0,1.2),1300,.35);spotl((3,-3,5),(0,0,1.2),500,.35);cam((.3,-3.4,1.0),(0,0,1.25),42,3.4)
def bike(x,y,rot,v=30):
    def f():wheel(-.52,0,.34,.34,v,14,0,.018);wheel(.52,0,.34,.34,v,14,0,.018);[rod(a,b,.016,v) for a,b in(((-.52,0,.34),(-.05,0,.30)),((-.05,0,.30),(.38,0,.78)),((-.05,0,.30),(-.18,0,.85)),((-.18,0,.78),(.38,0,.80)),((-.52,0,.34),(-.18,0,.75)),((.38,0,.86),(.52,0,.34)),((.36,-.24,.94),(.36,.24,.94)))];box(-.2,0,.86,.24,.14,.05,20)
    return grp(f,x,y,0,rot)
@S
def bicycle():day(2.6);city(9,62);bike(0,0,-.35);o=man(-.02,.05,1.2,z=.28,coat=205,trous=50,arms=('carry','carry'),lapel=False,open_=False,step=.7,hd=dict(hat='cap',hatv=190,mouth=1));o.rotation_euler=(.18,0,1.2);cr=__import__('kit').crowd;cr(row(11,-6,6,3.6,.2),4,arms=('up','wave','down'));cam((.8,-3.2,1.1),(0,0,1.05),38,4)
@S
def chess():
    night(.15);room(90,55,2.4);table(0,0,1.5,1.0);[box(-.35+i*.1,-.35+j*.1+.0,.78,.1,.1,.02,(225,40)[(i+j)%2]) for i in range(8) for j in range(8)];r=R(5)
    for _ in range(17):i,j=r.randrange(8),r.randrange(8);v=r.choice((235,24));x,y=-.35+i*.1,-.35+j*.1;h=r.choice((.08,.10,.15));cyl(x,y,.80,.032,.02,v);cyl(x,y,.82,.026,h,v,.012);ball(x,y,.83+h,.022,v)
    kid(-.95,.1,1.35,h=1.32,arms=('point','fold'),coat=120);man(1.0,.15,-1.3,z=-.25,coat=36,arms='hold',hd=dict(hat=None,beard=1,old=1,hair=210));light('SPOT',(0,-.6,3.2),(0,0,.8),190,.2,spot=1.4);light('AREA',(-1.4,-2,2),(0,0,1.2),24,.6);cam((-.1,-2.6,1.6),(0,0,1.04),38,3.6,(0,0,1))
@S
def snowfall_():
    day(1,130,205,.8);city(8,64,lit=.3);__import__('kit').lamp(-2.2,2.2);sf=__import__('kit').snowfall;sf(900,((-7,7),(-3,9),(0,7)),.03);kid(.6,1.0,.2,arms='up',hd=dict(hat='cap'));kid(1.5,1.4,-.4,sex='f',coat=140,arms='wave');[ball(-.7,1.3,z,r_,235) for z,r_ in((.40,.42),(1.05,.30),(1.50,.20))];rod((-.7,1.1,1.5),(-.7,.86,1.48),.025,120);[ball(-.7+q*.07,1.12,1.56,.022,15) for q in(-1,1)];cyl(-.7,1.3,1.66,.17,.02,30);cyl(-.7,1.3,1.68,.12,.2,30);cam((.2,-3.2,1.3),(.1,1.6,1.25),35,4.5,(0,1.1,1.1))
@S
def pumpkin():
    day(2);ground(110);barbed(-6,6,3,1.1,8);house(-5,9,6,5,1,150,60,seed=2);n=48;m=20;V=[];F=[]
    for j in range(m+1):
        p=math.pi*j/m
        for i in range(n):a=i*2*math.pi/n;r_=(.80+.07*abs(math.cos(a*6)))*math.sin(p)**.8;V.append((r_*math.cos(a),r_*math.sin(a),.60+.58*math.cos(p)-.12*math.exp(-(math.sin(p)/.25)**2)*math.copysign(1,math.cos(p))))
    [F.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n)) for j in range(m) for i in range(n)];ob(pyd(V,F,True),(0,0,0),0,1,mat(165,.4,noise=.12));rod((0,0,1.02),(.08,-.03,1.28),.05,70);man(1.25,.35,.5,coat=70,arms=('fold','down'),hd=dict(hat='fedora',hatv=110,mous=1,old=1,fat=.5,mouth=1));cam((-.1,-3.1,1.35),(.25,0,.95),40,3.8)
@S
def boxer():
    stage();[rod((-5,1.4,z),(5,1.4,z),.03,225) for z in(.7,1.1,1.5)];[box(q*3.4,1.4,0,.16,.16,1.8,60) for q in(-1,1)];o=man(0,0,.35,coat=196,trous=24,arms='hold',lapel=False,open_=False,shirt=196,h=1.82,hd=dict(hat=None,hair=36,frown=1,mouth=-.6));[ball(x,y,z,.105,34) for x,y,z in((-.14,-.40,1.43),(.24,-.33,1.40))];cr=__import__('kit').crowd;cr(rows(2,12,-5,5,3,.7),5);spotl((-2,-3.4,4.4),(0,0,1.3),900,.5);spotl((2.4,2.4,4),(0,0,1.4),500,.5);cam((.2,-2.0,1.45),(0,0,1.4),44,2.8,(0,-.2,1.5))
@S
def cinema():
    night(.06);ground(60);city(9,66,lit=.1,snow=False,g=70);box(0,6,0,9,5,8,95);box(0,3.0,3.0,7,1.6,.9,60);[ball(-3.3+i*.33,2.18,3.0,.055,mat(255,emit=22)) for i in range(21)];[ball(-3.3+i*.33,2.18,3.9,.055,mat(255,emit=22)) for i in range(21)];box(0,2.19,3.12,6.4,.02,.66,235);text('THE BAKER',0,2.16,3.22,.62,25);box(0,3.45,0,4.4,.1,2.8,mat(235,emit=1.2));[box(-1.8+i*1.2,3.36,0,.10,.1,2.8,40) for i in range(4)];light('AREA',(0,2.2,2.9),(0,1.4,0),130,3);cr=__import__('kit').crowd;cr(rows(2,8,-3,3,1.0,.9),5,math.pi);box(0,6,4.4,2.4,5.2,5.2,85);cam((-.7,-4.6,1.6),(0,3,2.3),30,6)
@S
def sun():
    day(4.5,150,235,1.1,(5,8,4));city(12,68);[ball(8.2,70,24,5,mat(255,emit=6))];woman(-.9,.8,.1,coat=130,arms=('salute','down'));kid(.1,.9,-.1,coat=70,arms='up');box(1.9,1.3,.42,1.6,.4,.06,90);[box(1.9+q*.7,1.3,0,.06,.36,.42,50) for q in(-1,1)];r=R(3);[grp(lambda:[rod((0,0,0),(0,0,2.2),.12,45),*[rod((0,0,1.4+.2*k),(math.cos(k*1.7)*1.1,math.sin(k*1.7)*.8,2.6+.25*k),.04,45) for k in range(8)]],x,y,0) for x,y in((-3.4,4),(3.6,5))];cam((-.1,-3.6,1.2),(0,2,1.6),34,5,(-.5,.8,1.4))
@S
def wedding():
    day(1.8);ground(150,snow=True);box(0,8,0,10,2,9,160);prism([(-1.3,0),(1.3,0),(1.3,2.4),(.8,3.3),(0,3.8),(-.8,3.3),(-1.3,2.4)],-.1,.1,25,loc=(0,6.9,0));man(-.34,.6,.1,coat=24,shirt=240,arms='fold',hd=dict(hat='top',old=1,mous=1,hair=220,mouth=1));folk(.38,.6,-.1,sex='f',h=1.6,res=.010,hres=.004,coat=238,lapel=False,open_=False,arms='hold',head_=dict(hat='scarf',scarfv=245,skin_=214,old=1,mouth=1));cyl(.38,.62,0,.40,.95,238,.17);[ball(.38+.09*math.cos(k*1.3),.22+.05*math.sin(k*2),1.18+.06*math.sin(k*1.9),.055,(240,190,130)[k%3]) for k in range(9)];cr=__import__('kit').crowd;cr(row(4,-3.6,-1.2,1.8,.2),3,.6,arms=('up','down'));cr(row(4,1.3,3.6,1.8,.2),4,-.6,arms=('up','down'));snowfall_n=__import__('kit').snowfall(180,((-3,3),(-1,3),(.4,3.4)),.03);cam((0,-2.8,1.45),(0,.8,1.25),38,3.6,(0,.5,1.5))
@S
def elephant():
    day(2,115,205,.8);ground(140,snow=True);barbed(-9,9,4.4,2,9);ob(beast('eleph',v=105),(.5,1.6,0),.55,.92);[ball(.5+q*.44-.62,-.12+q*.26,2.42,.045,10) for q in(-1,1)];kid(-1.7,-.9,1.4,arms=('point','fold'),hd=dict(hat='cap'));woman(-2.4,-.4,1.2,coat=60);r=R(3);[rod((-.9+r.uniform(-.5,.5),-1.0+r.uniform(-.3,.3),.03),(-.9+r.uniform(-.5,.5),-1.0+r.uniform(-.3,.3),.12),.012,200,5) for _ in range(60)];cam((-.8,-5.6,1.55),(0,.6,1.5),36,5)
@S
def concert():
    stage()
    def f():
        P=[(-.75,0),(.75,0),(.80,.5),(.5,1.3),(.1,1.6),(-.4,1.7),(-.75,1.5)];V=[(x,y,z) for z in(.72,1.0) for x,y in P];n=7;ob(pyd(V,[tuple(range(n))[::-1],tuple(range(n,14))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]),m=mat(16,.12));[rod((x,y,0),(x,y,.72),.05,16) for x,y in((-.6,.2),(.6,.2),(0,1.4))];box(0,-.10,.74,1.4,.22,.05,16);[box(-.66+i*.0468,-.12,.79,.041,.17,.012,240) for i in range(29)];V=[(x*1.0,y,1.0+.0*(x)) for x,y in P];lid=ob(pyd([(x+.75,y,0) for x,y in P],[tuple(range(n))]),(-.75,0,1.02),(0,-.75,0),1,mat(20,.12));rod((.45,.6,1.0),(.10,.6,1.78),.015,60)
    grp(f,.4,.6,0,.9);woman(-.55,.1,-1.0,z=-.32,coat=60,arms=('carry','carry'),hd=dict(hat=None,hair=40));box(-.7,.05,.0,.5,.4,.46,40);spotl((-2.4,-3.4,4.6),(0,.5,1),1000,.55);spotl((2.6,2,4.4),(0,.6,1),420,.6);cam((-.5,-3.3,1.45),(.1,.5,.95),38,4)
@S
def fish():
    day(2.8,120,215,.9,(-3,-7,6));quad([(-60,1.5,-.6),(60,1.5,-.6),(60,70,-.6),(-60,70,-.6)],mat(85,.04,bump=.3,scale=.8));box(0,0,-.2,16,3.4,.2,mat(110,.8,noise=.3,scale=3));[box(-7.5+i*.42,0,.0,.02,3.4,.004,40) for i in range(36)];man(-.35,.3,.05,coat=66,arms='hold',hd=dict(hat='cap',beard=1,hair=110,mouth=1));f_=ob(beast('fish'),(-.36,-.12,.86),(math.pi/2,0,math.pi/2),1.0);f_.rotation_euler=(0,.1,math.pi/2);f_.location=(-.30,-.22,1.02);kid(.75,.35,-.1,h=1.3,coat=130,hd=dict(hat='cap',mouth=1));cyl(1.5,.2,0,.24,.5,120,.28);cam((.1,-2.9,1.3),(.1,.2,.98),42,3.6,(0,.1,1.1))
@S
def clocktower():
    day(2.2);clock();key(2.4,(-5,-7,6));sky(130,205,.8);cam((1.2,-9.5,1.6),(0,1,6.2),36)

# ---- pictures for the three roads
@S
def book():
    night(.2);room(95,55,3);table(0,.2,3,1.3,cloth=44);box(0,.05,.80,1.1,.72,.06,60);[box(q*.26,.05,.86,.50,.66,.03,238) for q in(-1,1)];[box(q*.26-.03*(i%2),.30-i*.06,.891,.36,.010,.002,60) for i in range(9) for q in(-1,1)];woman(.0,.98,0,coat=80,arms=('fold','carry'),hd=dict(hat='scarf',mouth=-.6));rod((.12,.42,.92),(.2,.6,1.15),.012,30);soldier(1.25,1.3,-.2);[(man if i%2 else woman)(-.85-i*.6,1.2+.15*i,1.2,coat=(50,100,70,40)[i],seed=i%3) for i in range(4)];light('AREA',(-1.6,-1.8,3.2),(0,.6,1.1),85,.8);cam((.2,-2.1,1.7),(-.1,.6,1.12),36,4,(0,.5,1.1))
@S
def medal():
    night(.12);box(0,0,0,4,3,.05,mat(34,.95,bump=.4,scale=40));r=R(2)
    def md(x,y,s,rot):
        def f():
            [box(-.09+k*.045,.22,.0,.045,.30,.02,(60,215,60,215,60)[k]) for k in range(5)];cyl(0,-.03,.0,.15,.035,mat(190,.25,.9),n=40);cyl(0,-.03,.03,.118,.012,mat(120,.3,.9),n=40);cyl(0,-.03,.04,.03,.02,mat(215,.2,.9));[prism([(-.02,0),(.02,0),(0,.085)],-.012,.012,mat(215,.2,.9)).__setattr__('rotation_euler',(-math.pi/2,0,a*math.pi/4)) for a in range(0)]
            for a in range(8):o=box(.066*math.cos(a*math.pi/4),-.03+.066*math.sin(a*math.pi/4),.042,.07,.014,.012,mat(215,.2,.9),a*math.pi/4)
        grp(f,x,y,.05,rot,s)
    for j in range(4):[md(-1.05+i*.52+(j%2)*.1,-.55+j*.62,1.05,r.uniform(-.12,.12)) for i in range(5)]
    light('AREA',(-1.4,1.2,1.6),(0,.2,0),34,.4);light('AREA',(1.6,-1,1.2),(0,0,0),10,.3);cam((.15,-1.25,1.15),(.03,.10,.05),46,3.2,(0,-.05,.08))
@S
def expelled():
    day(1.2,105,185,.7);ground(150,snow=True);box(0,8,0,22,2,8,150);[cyl(-7+i*2.8,6.6,0,.45,6.6,185,.38) for i in range(6)];[box(0,6-i*.5,0,18,1.1,1.0-.3*i,175) for i in range(3)];[((woman if i%2 else man)(x,y,ro,coat=c,step=.9,arms=('down','carry') if i%2 else 'down',hd=dict(hat=None if i%2 else 'cap',hair=(40,90)[i%2],mouth=-.7)),box(x+.34,y-.02,.22,.42,.16,.32,(90,60)[i%2],ro,bev=.02)) for i,(x,y,ro,c) in enumerate(((-1.2,.6,.15,60),(.1,1.2,-.05,110),(1.4,.5,-.2,44),(-2.4,2.2,.1,80),(2.6,2.4,-.1,120),(.8,2.9,0,60)))];[soldier(q*3.6,3.6,-q*.3) for q in(-1,1)];snowfall(260);cam((.2,-3.4,1.35),(0,3,1.7),32,5,(0,.9,1.4))
def lorry(x,y,rot=0,v=70):
    def f():
        box(0,0,.75,4.6,1.9,.12,40);box(1.75,0,.85,1.1,1.8,1.35,v,bev=.05);box(2.55,0,.85,.7,1.3,.75,v-10,bev=.05);box(1.80,0,1.55,.9,1.84,.5,mat(20,.1));prism([(-2.3,.87),(1.1,.87),(1.1,2.2),(.9,2.55),(-2.1,2.55),(-2.3,2.2)],-.95,.95,v+18);box(-2.32,0,.95,.03,1.6,1.3,8)
        for X in(-1.5,2.1):
            for q in(-.95,.85):o=cyl(X,q+.12,.46,.46,.22,18);o.rotation_euler=(math.pi/2,0,0)
        for q in(-.45,.45):ball(2.93,q,1.15,.14,mat(255,emit=25))
    return grp(f,x,y,0,rot)
@S
def trucks():
    night(.35);city(9,74,lit=.12,snow=False,g=80);lorry(1.6,4.4,-2.35);lorry(-4.6,6.4,-1.0);light('SPOT',(-.6,2.8,1.3),(-1.4,-1,.6),900,.1,spot=1.0);light('POINT',(-1.5,5.4,2.4),e=120,size=.2);man(-1.3,1.5,.2,coat=190,arms='carry',hd=dict(hat=None,hair=40,mouth=-.8));soldier(-2.1,1.9,-.4);soldier(-.5,2.0,.3);woman(.9,1.4,-.7,coat=150,arms=('up','fold'),hd=dict(hat=None,hair=60));kid(1.5,1.6,-.9,coat=130);box(-1.3,7.6,0,1.1,.2,2.3,mat(240,emit=2.4));spotl((-4,-4,4),(-.4,1.6,1.2),700,.7);cam((.3,-3.0,1.5),(-.2,2.4,1.45),31,5,(-.6,1.6,1.4))
@S
def garden():
    day(2.2,125,210,.8);ground(130);r=R(3);box(0,7,0,18,.4,3.2,150)
    for i in range(26):
        x,y=r.uniform(-4.4,4.4),r.uniform(2.2,5.4)
        if abs(x)<.9 and y<3.6:continue
        ball(x,y,.45,.55,55,(1,1,.95));[ball(x+.5*math.cos(a),y-.42+.1*math.sin(a),.5+.38*math.sin(a*2),.075,235) for a in [r.uniform(0,6) for _ in range(6)]]
    varga(0,1.4,.1,arms=('carry','hold'),hd=dict(mouth=-.8));[rod((-.05,1.08,1.3),(-.12,1.0,1.62),.008,60),ball(-.13,.99,1.65,.06,240)];cyl(.55,1.0,0,.17,.32,150);[soldier(x,y,ro) for x,y,ro in((-1.7,2.2,.4),(1.8,2.3,-.4),(3.0,4,-.3),(-3.0,4,.3))];cam((.2,-2.9,1.5),(0,2,1.35),36,4,(0,1.4,1.5))
@S
def looms(sold=True):
    day(.8,120,200,.35);room(95,75,10,False);[box(-7+i*3.4,9.9,2.6,1.9,.1,2.6,mat(245,emit=2.0)) for i in range(5)]
    for k in range(4):
        for q in(-1,1):
            x=q*2.3;y=.6+k*2.3;[box(x+a*.95,y+b*.45,0,.12,.12,1.7,60) for a in(-1,1) for b in(-1,1)];box(x,y+.45,1.6,2.0,.12,.14,60);box(x,y-.45,1.0,2.0,.12,.14,60);cyl(x-.95,y-.45,1.0,.10,1.9,150).rotation_euler=(0,math.pi/2,0);[rod((x-.8+j*.1,y-.42,1.1),(x-.8+j*.1,y+.42,1.66),.006,235,4) for j in range(17)];box(x,y-.5,.55,1.6,.04,.5,225)
            (woman if (k+q)%2 else man)(x-q*1.35,y-.1,-q*1.57,coat=(110,70,130,90)[k],arms='carry',fine=k<2,seed=k%3)
            if q>0 or k%2:soldier(x-q*1.35+(0),y+.95,-q*1.2 if q>0 else 1.2,fine=k<2)
    light('AREA',(0,-1,5),(0,3,1),260,3);cam((.1,-3.6,1.9),(0,3,1.35),29,6,(0,1,1.4))
@S
def boy():
    dusk(.7,.4);room(100,60,2.6);[flag(q*1.35,2.3,3.4,1.2,3.0,42,q) for q in(-1,1)];kid(0,.35,0,h=1.38,coat=226,arms='down',belt=True,lapel=False,hd=dict(hat=None,hair=80,mouth=-.4,skin_=224));o=box(.0,.8,0,.9,.7,1.35,70);man(-.75,1.0,.2,coat=26,arms='fold',hd=dict(hat='top',old=1,mous=1));soldier(.85,1.1,-.2);box(.52,-.1,.0,.45,.4,.55,60);grp(lambda:[box(0,0,.05,.26,.10,.09,30),cyl(.08,0,.12,.03,.06,30)]+[cyl(k,-.05,.03,.035,.02,120).__setattr__('rotation_euler',(math.pi/2,0,0)) for k in(-.08,0,.08)],.52,-.12,.55,.3);spotl((-2.4,-3,3.2),(0,.3,1.1),480,.7);light('AREA',(1.8,-.6,1.8),(0,.3,1.1),30,.6);cam((.1,-2.3,1.25),(0,.5,1.12),42,3.2,(0,.2,1.2))
@S
def statue():
    day(2.6,120,215,.8);ground(175,snow=True);city(16,76,fl=(3,4));box(0,7,0,4.2,4.2,2.2,165,bev=.06);box(0,7,2.2,3.4,3.4,.3,180);o=ob(person(coat=74,trous=74,boots=74,hand=74,shirt=74,lapel=False,open_=False,arms=('up','fold'),res=.012),(0,7,2.5),0,3.4);q=ob(head(res=.005,hat='top',hatv=74,skin_=78,hair=74,mous=1),(0,-.016,1.612),0,1.1);q.parent=o;r=R(3);[ball(x,y,z,.10,120,(.7,1.3,.8)) for x,y,z in((-.5,6.6,7.35),(.3,7,8.62),(-1.9,5.2,2.3),(1.6,5.1,2.3),(.9,5.0,2.3))];cr=__import__('kit').crowd;cr(rows(2,9,-5,5,.8,1.0),6,math.pi,arms=('down','fold','pocket'));cam((-1.6,-5.0,1.5),(0,6,4.4),30)
@S
def bank2():
    bank_=SC['bank'];day(1.8);city(9,44);box(0,6.6,0,9,3,7.4,mat(185,.9,noise=.06));[cyl(-3.4+i*1.7,4.7,.5,.36,4.6,215,.31) for i in(0,1,3,4)];box(0,4.7,5.1,8.4,1.2,.75,205);text('BANK OF VELDMARK',0,4.05,5.25,.5,40);prism([(-4.4,0),(4.4,0),(0,1.4)],-.7,.7,200,loc=(0,4.7,5.85));box(0,5.0,.5,1.9,.2,3.2,20);box(0,4.2,0,8.6,2.2,.5,190);[soldier(x,3.0,0) for x in(-3,-1,1,3)];__import__('kit').tank(5.4,2.2,-1.9);flag(0,3.98,5.0,1.6,2.4,44,1);cr=__import__('kit').crowd;cr(row(8,-4,2.6,-.4,.25),4,math.pi,arms=('down','fold'),res=.015,hres=.007);cam((-.8,-4.0,2.0),(0,4,2.5),28,7)
@S
def drill():
    day(1.8,115,200,.8);ground(165,snow=True);box(0,10,0,24,2,6,140);[window_(-8+i*2.4,9,1.2+f*2.6,1.1,1.6,frame=200) for i in range(7) for f in range(2)]
    for k in range(3):
        for i in range(6):x=-2.7+i*1.05;y=.6+k*1.25;kid(x,y,.15,h=1.22+.05*((i+k)%3),coat=(90,120,70)[(i+k)%3],step=.8,arms=('down','fold'),hd=dict(hat='cap' if (i*k)%2 else None,hair=(50,110,80)[i%3],mouth=-.3));grp(lambda:[prism([(-.05,0),(.05,0),(.03,.35),(-.03,.35)],-.02,.02,190),rod((0,0,.3),(0,0,1.0),.018,190,6)],x+.16,y+.02,.62,(.1,.25,.15))
    varga(3.3,1.6,-.7,arms=('point','fold'));cam((-1.0,-3.0,1.2),(.2,2,1.05),32,5,(0,.8,1.0))
@S
def cleared():
    dusk(1.8,.5,(-5,-5,4));city(10,78,lit=.12,snow=False,g=110);r=R(4);__import__('kit').tank(1.6,4.6,-2.0)
    for i in range(60):o=box(r.uniform(-5,5),r.uniform(.4,7),0,r.uniform(.2,1.2),r.uniform(.1,.4),r.uniform(.05,.3),r.choice((60,90,120,45)),r.uniform(0,3))
    def pn():box(0,0,0,1.5,.62,1.25,mat(30,.2));[box(-.68+i*.0482,-.40,.76,.042,.24,.03,240) for i in range(29)]
    g=grp(pn,-1.7,1.6,.1,.5);g.rotation_euler=(.1,.62,.5);smoke(-3.6,6,.2,10,1.2,130,.5,.8);soldier(-.1,2.6,.2);soldier(3.2,2.2,-.3);cam((-.2,-3.2,1.35),(-.1,2.6,1.05),32,5,(-1,1.6,.8))
@S
def seized():
    dusk(2.0,.5,(5,-6,4));ground(160,snow=True);palace(0,17,.9);tk=__import__('kit').tank;tk(-3.6,5.4,-1.2);tk(3.9,6.4,-1.75);tk(-9,9,-1.2);varga(.5,1.6,.1,arms=('fold','down'));man(-1.7,.2,2.6,coat=60,arms='hold',hd=dict(hat='fedora'));[rod((-1.55,-.05,0),(-1.35,.15,1.1),.02,40)];box(-1.45,.05,1.15,.3,.25,.25,20);[soldier(x,3.2,0) for x in(-1.0,1.9)];smoke(5,12,3,9,1.2,110,.5,.6);cam((.0,-4.2,1.6),(0,8,3.2),29,7,(.5,1.6,1.5))
@S
def stable():
    day(.9,130,205,.35);room(150,95,7);[cyl(q*3.0,1+k*2.6,0,.24,5,200) for q in(-1,1) for k in range(3)];cyl(0,3.4,3.7,.10,1.4,150);[ball(.55*math.cos(a),3.4+.55*math.sin(a),3.75,.10,mat(255,emit=10)) for a in [i*.785 for i in range(8)]];[ob(beast('horse',v=v),(x,y,0),ro,1) for x,y,ro,v in((-1.3,1.2,.7,60),(1.4,1.8,-.6,120),(-.2,3.9,.15,44),(2.0,4.8,-.3,80),(-2.1,4.4,.5,100))];r=R(4);[rod((x:=r.uniform(-3,3),y:=r.uniform(-1,5),.02),(x+r.uniform(-.3,.3),y+r.uniform(-.3,.3),.04),.010,205,4) for _ in range(260)];[chair(x,-.3+.1*i,2+i) for i,x in enumerate((-2.3,2.5))];soldier(.35,.5,.2);[box(-3+i*3,6.9,2.6,1.7,.1,3,mat(250,emit=2)) for i in range(3)];light('AREA',(-2,-2.4,4.4),(0,1.6,1),190,2);cam((.1,-3.7,1.7),(0,2,1.5),30,6,(0,1,1.4))
@S
def flowers():
    day(2.6,120,210,.8);city(13,80);__import__('kit').tank(.4,3.0,-1.15);[ball(-1.2+i*.34,1.75-.1*i,1.72,.09,(240,200,150)[i%3]) for i in range(7)];rod((-2.8,1.0,2.35),(1.4,2.4,2.55),.012,200);[box(-2.1+i*.8,1.25+i*.27,2.02-.0*i,.42,.03,.42,(235,190,225,170)[i],.3) for i in range(4)];soldier(-.6,1.0,.4,gun=False,arms='hold',hd=dict(mouth=1));cyl(-.62,.62,1.24,.08,.08,225,.11);woman(-1.5,.7,.7,coat=100,apron=230,arms=('carry','hold'),hd=dict(mouth=.8));kid(.5,.8,-.2,arms=('up','down'),hd=dict(mouth=1));ob(beast('dog',v=150),(1.3,.6,0),.2,1);cr=__import__('kit').crowd;cr(row(9,-6,6,5.8,.3),4,arms=('up','down','wave'));cam((.1,-3.0,1.4),(0,2,1.35),33,5,(-.4,.9,1.3))
@S
def mic():
    night(.10);room(70,45,3);box(0,2.9,.9,5,.1,2.6,mat(60,.9));[box(-2.2+i*.55,2.82,1.0,.05,.06,2.4,80) for i in range(9)];table(0,.6,2.6,1);cyl(0,.2,.78,.12,.04,120);rod((0,.2,.8),(0,.2,1.22),.018,170);o=cyl(0,.26,1.36,.13,.12,mat(180,.3,.8),n=32);o.rotation_euler=(math.pi/2,0,0);[rod((-.10+j*.04,.135,1.26),(-.10+j*.04,.135,1.46),.004,30,4) for j in range(6)];box(0,2.80,2.75,1.1,.05,.32,mat(250,emit=4));text('ON AIR',0,2.76,2.80,.26,20);woman(0,1.15,0,coat=100,arms='hold',hd=dict(hat=None,hair=36));sheetp(.12,.80,1.32,.26,.34,240,0,.01,8,1.1,1);[man(q*1.05,1.5,-q*.3,coat=60,arms='fold',hd=dict(hat='cap')) for q in(-1,1)];light('AREA',(-1.6,-1.6,2.6),(0,.8,1.4),60,.5);light('AREA',(2.2,1,2.6),(0,1,1.4),26,.4);cam((.2,-1.7,1.5),(0,.9,1.42),38,3.2,(0,.9,1.5))
@S
def opendoor():
    day(1.8,115,200,.7);ground(120);box(-3.4,6,0,8,.6,8,mat(95,.95,noise=.2,bump=.6));box(4.6,6,0,5.6,.6,8,mat(95,.95,noise=.2,bump=.6));box(1.2,6,3.2,1.6,.6,4.8,mat(95,.95,noise=.2,bump=.6));box(1.2,7.4,0,1.5,.1,3.2,mat(250,emit=2.4))
    def dr():box(0,0,0,1.5,3.1,.14,mat(190,.5,noise=.35,scale=5,bump=.3));[box(0,-1.1+k*1.1,.14,1.5,.16,.05,50) for k in range(3)];box(.5,.2,.14,.16,.24,.10,mat(170,.25,1))
    grp(dr,-.2,.8,.02,1.25);bpy.ops.mesh.primitive_torus_add(major_radius=.09,minor_radius=.02,location=(.6,-.5,.03));C.object.data.materials.append(mat(170,.25,1));cr=__import__('kit').crowd;[(woman if i%2==0 else man)(x,y,ro,coat=c,arms=a,seed=i%3) for i,(x,y,ro,c,a) in enumerate(((-2.0,2.4,-.4,60,'fold'),(-1.0,3.0,-.1,110,'pocket'),(.2,2.9,.1,80,'down'),(1.3,2.5,.3,130,'fold'),(2.3,2.0,.6,50,'pocket')))];cam((.1,-3.0,1.9),(0,2.4,1.0),32,5,(0,1.6,.8))
@S
def phone():
    night(.10);room(75,45,3);table(0,.1,2.6,1.2);box(0,.05,.78,.34,.30,.10,mat(16,.15),bev=.03);prism([(-.13,0),(.13,0),(.08,.12),(-.08,.12)],-.08,.10,mat(16,.15),loc=(0,.05,.88));o=cyl(0,-.115,.90,.075,.02,190);o.rotation_euler=(math.pi/2-.5,0,0)
    rod((.42,-.18,.82),(.70,.0,.82),.022,mat(16,.15),14);[ball(x,y,.82,.05,mat(16,.15),(1,1,.7)) for x,y in((.40,-.19),(.72,.01))];[rod((.12+j*.025,.08-.0*j-.02*math.sin(j),.80),(.145+j*.025,.08-.02*math.sin(j+1),.80),.008,20,6) for j in range(18)];varga(-.35,1.3,.2,arms=('fold','fold'),hd=dict(mouth=-1,frown=1,look=1));flag(1.3,2.7,3.4,1.3,3,42,1);sheetp(-.6,-.1,.79,.4,.55,236,.2,.01,11,0,1);cyl(-.95,.35,.78,.03,.12,mat(150,.05));light('AREA',(-1.5,-1.4,2.3),(0,.4,1.1),48,.4);cam((.35,-1.7,1.35),(-.05,.5,1.08),40,3,(.2,0,.9))
@S
def kettle():
    day(.7,130,205,.3);room(150,95,5);box(.0,3.5,0,2.0,1.4,2.2,180);box(0,2.82,.1,1.1,.12,1.2,14);fire_(0,2.8,.1,.35,5,3,4);[flag(q*2.6,4.8,4.6,1.2,3.4,42,q) for q in(-1,1)];table(0,.2,2.2,1.0);ball(0,.1,.93,.17,mat(150,.2,.9),(1,1,.85));cyl(0,.1,1.05,.07,.03,mat(150,.2,.9));ball(0,.1,1.11,.025,40);rod((.12,.1,.92),(.30,.1,1.08),.026,mat(150,.2,.9));bpy.ops.mesh.primitive_torus_add(major_radius=.13,minor_radius=.013,location=(0,.1,1.12),rotation=(math.pi/2,0,0));C.object.data.materials.append(M(40));smoke(.34,.1,1.12,6,.10,235,.4,.5);[cyl(-.55+i*.24,-.1,.78,.045,.075,240,.06) for i in range(2)];chair(-.9,.7,-.8);chair(.95,.75,.8);[(woman if i%2 else man)(x,2.2+.2*(i%2),ro,coat=c,arms='down',seed=i%3,hd=dict(hat=None if i%2==0 else 'scarf',hair=50)) for i,(x,ro,c) in enumerate(((-1.8,.4,60),(-1.0,.2,110),(1.1,-.2,80),(1.9,-.4,50)))];light('AREA',(-2.6,-1.4,3.4),(0,.6,1.0),130,1.2);cam((.15,-1.9,1.35),(0,.8,1.12),38,3.4,(0,.1,.98))
@S
def postcard():
    night(.2);table(0,0,3,2);r=R(2)
    def pc():
        box(0,0,0,1.0,.68,.012,240);box(0,.0,.012,.92,.60,.002,150);box(0,-.20,.013,.92,.20,.002,95);prism([(-.10,0),(.10,0),(.065,.30),(-.065,.30)],-.002,.002,235,loc=(.12,-.12,.017)).rotation_euler=(-math.pi/2,0,0);[box(.12,-.12+k,.021,.19-.09*k,.045,.002,50) for k in(.05,.15,.25)];box(.12,.205,.017,.12,.045,.003,40);prism([(-.07,0),(.07,0),(0,.05)],-.002,.002,40,loc=(.12,.228,.018)).rotation_euler=(-math.pi/2,0,0);[prism([(0,-.004),(.42,.05),(.42,.13)],-.001,.001,225,loc=(.19*q+.12-(.14 if q>0 else -.14)*0,.205,.017)).__setattr__('rotation_euler',(-math.pi/2,0,0 if q>0 else math.pi)) for q in(-1,1)];[box(-.36+k*.10,-.24+.03*(k%2),.016,.08,.008,.002,190) for k in range(8)]
    grp(pc,0,.05,.785,.12);sheetp(-.75,-.35,.785,.5,.36,230,-.3,.01,5,0,2);cyl(.70,-.30,.785,.10,.10,215,.11);cyl(.70,-.30,.87,.095,.004,40);rod((.42,-.42,.80),(.1,-.46,.80),.012,40);light('AREA',(-1.2,1.0,1.7),(0,0,.8),30,.35);cam((.1,-1.0,1.65),(.02,.0,.78),46,3.6,(0,0,.8))
# ===== the second story: Forward =====
def cross(x,y,z,s=.2,v=25,rot=0,flat=False):
    for a in(-1,1):
        if flat:box(x,y,z,s*1.3,s*.22,.002,v,rot+a*math.pi/4)
        else:o=box(x,y,z-s*.11,s*1.3,.012,s*.22,v);o.rotation_euler=(0,a*math.pi/4,0)
def vposter(x,y,z,w=1.0,h=1.5,rot=0):
    def f():
        box(0,0,0,w,.02,h,235);box(0,-.013,h*.05,w*.88,.01,h*.90,60)
        def c(px,pz,r,v,s=(1,.06,1)):ball(px,-.02,pz,r,mat(v,.95),s)
        c(0,h*.34,w*.40,175,(1,.03,.55));c(0,h*.60,w*.17,190,(.86,.05,1.12));box(0,-.03,h*.705,w*.42,.012,w*.09,20);box(0,-.032,h*.67,w*.32,.012,w*.03,12);box(0,-.034,h*.555,w*.14,.012,w*.03,40)
        box(0,-.03,h*.09,w*.6,.012,h*.10,235)
    return grp(f,x,y,z,rot)
@S
def posters():
    day(1.5,115,200,.7);ground(150,snow=True);box(0,3.2,0,14,.5,5.2,mat(120,.95,noise=.2,bump=.5));[vposter(-4.2+i*1.12,2.93,1.0+j*1.62) for i in range(8) for j in range(2)];[rod((-1.9+q*.45,1.9,0),(-1.9+q*.45,2.8,3.2),.025,90) for q in(-.5,.5)];[rod((-2.12,1.9+k*.13,k*.45+.3),(-1.68,1.9+k*.13,k*.45+.3),.018,90) for k in range(6)];man(-1.0,1.7,2.9,coat=110,arms=('up','carry'),hd=dict(hat='cap'));cyl(-.55,1.5,0,.16,.3,90,.18);woman(1.3,1.0,2.6,coat=50,arms='pocket',hd=dict(hat='scarf'));kid(1.9,.9,2.9,coat=130);snowfall(160);cam((.5,-3.0,1.6),(-.2,2.4,1.75),32,5,(0,2.4,1.6))
@S
def ballots():
    night(.16);table(0,0,4,2.6);r=R(4)
    def bl(x,y,z,rot):
        def f():
            box(0,0,0,.42,.56,.004,240);[box(0,.18-k*.05,.004,.30,.014,.001,90) for k in range(2)]
            for q in(-1,1):box(q*.10,-.08,.004,.13,.13,.001,40);box(q*.10,-.08,.005,.11,.11,.001,242)
            cross(-.10,-.08,.007,.10,25,0,True)
        return grp(f,x,y,z,rot)
    [bl(-.62+i*.62+r.uniform(-.04,.04),-.42+j*.62,.785+k*.012,r.uniform(-.10,.10)) for i in range(3) for j in range(3) for k in range(3)];bl(.05,-.20,.84,.22);[bl(1.25,.35,.785+k*.010,r.uniform(-.03,.03)) for k in range(14)];light('AREA',(-1.4,1.1,1.8),(0,0,.8),36,.3);light('AREA',(1.6,-1,2.2),(0,0,.8),9,.5);cam((.18,-1.2,1.75),(.02,-.06,.8),46,3.5,(0,-.15,.83))
@S
def proofs():
    night(.12);table(0,0,3.6,2.4);r=R(5);sheetp(-.62,.12,.785,.62,.9,225,.16,.012,15,0,2);sheetp(.62,.18,.785,.62,.9,225,-.2,.012,15,0,4)
    def pg():
        box(0,0,0,.74,1.0,.004,243);[box(0,.42,.004,.6,.05,.001,40)];[box(-.02 if k%4==3 else 0,.33-k*.052,.004,.60 if k%4!=3 else .44,.018,.001,85) for k in range(14)]
        for x,y in((-.12,.12),(.16,-.04),(.02,-.25)):
            bpy.ops.mesh.primitive_torus_add(major_radius=.075,minor_radius=.006,location=(x,y,.008));C.object.scale=(1.3,.7,1);C.object.data.materials.append(mat(20,.8));rod((x+.1,y,.008),(.335,y+.03,.008),.005,20)
    grp(pg,0,-.05,.80,.05);rod((.12,-.38,.83),(.46,-.10,.92),.017,mat(60,.4),6);cyl(-.55,.62,.78,.12,.03,60);cyl(-.55,.62,.80,.10,.11,mat(190,.1),.11);[bpy.ops.mesh.primitive_torus_add(major_radius=.075,minor_radius=.007,location=(.52+q*.17,.55,.80)) or C.object.data.materials.append(mat(20,.2,.8)) for q in(0,1)];rod((.595,.55,.80),(.615,.55,.80),.006,20);light('SPOT',(-.9,.9,1.9),(0,0,.8),75,.12,spot=1.1);light('AREA',(1.5,-1,2.2),(0,0,.8),7,.5);cam((.12,-1.25,1.72),(0,-.02,.8),44,3.5,(0,-.1,.82))
def nightstreet():
    night(.20);ground(120,snow=True)
@S
def twopapers():
    nightstreet()
    for q in(-1,1):
        box(q*4.0,4,0,4.4,9,7.5,mat(80,.95,noise=.15));[box(q*1.79,.6+j*1.7,1.0+k*2.3,.05,1.0,1.4,mat(255,emit=5) if (j,k)==(1,1) else mat(14,.1)) for j in range(4) for k in range(3)];[box(q*1.78,.6+j*1.7,.93+k*2.3,.14,1.2,.08,130) for j in range(4) for k in range(3)]
        light('POINT',(q*1.2,2.3,4.1),e=60,size=.3)
    pts=[(-1.7+3.4*i/20,2.3,4.05-1.1*(1-(2*i/20-1)**2)*.6) for i in range(21)];[rod(pts[i],pts[i+1],.013,170) for i in range(20)];cyl(.0,2.3,2.92,.13,.24,140,.16);rod((-.12,2.3,3.16),(0,2.3,3.38),.008,170);rod((.12,2.3,3.16),(0,2.3,3.38),.008,170);sheetp(.02,2.22,3.18,.2,.26,240,.2,.02,4,1.2,1)
    [box(q*1.62,2.3,2.25,.42,1.3,.98,150) for q in(-1,1)];man(-1.80,2.3,1.57,z=2.42,coat=50,arms='hold');woman(1.80,2.3,-1.57,z=2.42,coat=100,arms='hold');lamp(-.9,6.2,True);snowfall(260);cam((.1,-2.8,1.5),(0,2.6,3.0),30,6,(0,2.3,3))
@S
def queuevote():
    day(2.2,115,205,.8);city(9,15,shops=0);box(-3.4,4.2,0,3.4,3,4.6,160);box(-3.4,2.66,0,1.3,.1,2.4,20);flag(-4.6,2.6,4.2,.9,2.0,60);[(woman if i%2 else man)(-2.7+i*.72,2.1-.10*i+.1*(i%2),-1.35,coat=(52,110,40,84,130,60,96,48,120)[i],arms=('pocket','fold','hold')[i%3],seed=i%3,hd=dict(hat=('scarf' if i%2 else 'cap'),mouth=-.4)) for i in range(9)];soldier(-1.9,3.0,-.2);soldier(-4.3,2.3,.2);crowd(rows(1,9,3.4,10,1.2,.8),6,-1.4);snowfall(150);cam((1.9,-3.2,1.7),(-.7,2.4,1.25),32,5,(0,2,1.4))
@S
def counting():
    night(.10);room(70,45,3.6,False);table(0,.1,3.2,1.5);r=R(8);light('POINT',(0,.0,2.35),e=120,size=.12);light('AREA',(-1.8,-2.0,2.6),(0,.8,1.3),55,.8);cyl(0,.1,2.42,.34,.20,40,.08);rod((0,.1,2.6),(0,.1,4),.01,30)
    box(-1.15,.35,.78,.55,.45,.62,mat(110,.5,noise=.25,scale=5),bev=.02);o=box(-1.15,.62,1.42,.55,.06,.45,90);o.rotation_euler=(-.4,0,0)
    for q,n in((-.45,5),(.15,11)):[box(q+r.uniform(-.02,.02),-.12+r.uniform(-.02,.02),.785+k*.013,.30,.40,.010,238,r.uniform(-.07,.07)) for k in range(n*2)]
    [sheetp(.85+i*.05,-.2+i*.08,.79+i*.004,.3,.4,236,r.uniform(-1,1),.012,2,0,i) for i in range(5)];woman(-.35,1.0,.05,coat=90,arms='hold',hd=dict(hat=None,hair=50,hs='bun',look=0));grp(lambda:box(0,0,0,.26,.004,.34,244),-.32,.70,1.22,.0);man(.75,1.05,-.25,coat=60,arms=('fold','carry'),hd=dict(hat=None,hair=120,old=1,glasses=0));cam((.2,-2.2,1.55),(-.05,.5,1.18),38,3.6,(-.1,.6,1.25))
# --- last pages
@S
def yes():
    night(.10);room(95,60,5,True,16);table(0,1.0,5.4,1.7);[vposter(q*2.2,4.85,1.5,1.5,2.2) for q in(-1,1)];sheetp(.05,.62,.79,.40,.55,246,.06,.012,10,0,3);rod((.32,.48,.80),(.44,.70,.84),.011,mat(40,.3));box(-1.5,1.0,.78,.5,.36,.10,16);cyl(1.4,1.1,.78,.16,.04,120);rod((1.4,1.1,.8),(1.25,1.1,1.45),.018,150);cyl(1.17,1.05,1.32,.24,.17,60,.07);cyl(1.17,1.05,1.31,.06,.05,mat(255,emit=30));light('SPOT',(1.17,1.0,1.3),(.2,.6,.78),60,.06,spot=2);man(0,2.05,0,z=-.38,coat=90,arms='fold',shirt=225,hd=dict(hat=None,hair=170,old=1,mouth=-1,look=0));box(0,2.5,0,.9,.2,1.75,mat(40,.4),bev=.05);[flag(q*4,4.6,5,1.4,4,42,q) for q in(-1,1)];light('AREA',(-3,-1.5,4),(0,1.6,1.2),260,1);light('AREA',(2,-1.0,3.4),(0,2,1.4),70,.6);cam((.0,-1.75,1.62),(0,1.7,1.28),32,5,(0,1.4,1.1))
@S
def misprint():
    day(1.7,120,210,.8,(-5,-6,5));ground(160,snow=True);box(0,3.4,0,16,.5,5.5,mat(120,.95,noise=.22,bump=.5));r=R(3)
    def pp():box(0,0,0,.62,.012,.86,240);box(0,-.008,.70,.52,.004,.07,30);box(0,-.008,.56,.52,.004,.09,45);box(-.10,-.008,.26,.32,.004,.24,110);[box(.17,-.008,.47-k*.055,.18,.004,.020,95) for k in range(5)];[box(0,-.008,.20-k*.045,.52,.004,.016,110) for k in range(4)]
    [grp(pp,-4.2+i*.74+r.uniform(-.05,.05),3.13,.9+j*.95+r.uniform(-.05,.05),0) for i in range(12) for j in range(3)]
    [(woman if i%2 else man)(x,y,math.pi+ro,coat=c,arms=a,seed=i%3,hd=dict(hat=('scarf','cap','fedora','bowler')[i%4])) for i,(x,y,ro,c,a) in enumerate(((-2.2,1.7,-.2,50,'pocket'),(-1.2,1.5,.1,110,('point','down')),(-.2,1.8,0,60,'fold'),(.9,1.5,.1,90,'pocket'),(1.8,1.9,.3,44,('up','down')),(2.7,1.6,.2,120,'fold')))];kid(.35,1.1,.5,coat=130,arms=('up','down'),hd=dict(mouth=1));soldier(3.6,1.2,-.4,gun=False);snowfall(120);cam((.5,-3.2,1.65),(0,2.4,1.75),32,5,(0,2,1.6))
@S
def mastheads():
    twopapers.__wrapped__ if False else None
    night(.10);room(80,60,3.4,False);[box(-1.8+k*.0,1.4+k*.32,k*.18,3.4,.34,.18,110) for k in range(9)];[rod((1.0,1.3+k*.32,k*.18),(1.0,1.3+k*.32,.95+k*.18),.022,60) for k in range(9)];rod((1.0,1.3,.95),(1.0,3.9,.95+8*.18),.035,70)
    man(-.55,.75,1.15,coat=60,arms=('hold','down'),hd=dict(hat='fedora',mouth=.8));woman(.45,.85,-1.15,coat=120,arms=('down','hold'),hd=dict(hat=None,hair=60,hs='bob',mouth=.8));[grp(lambda:[box(0,0,0,.34,.015,.46,240),box(0,-.012,.36,.28,.005,.05,30),box(0,-.012,.12,.28,.005,.18,100)],x,.42,1.02,ro) for x,ro in((-.16,.35),(.12,-.35))];light('POINT',(0,.2,3.0),e=50,size=.1);light('AREA',(-2,-2,2.8),(0,.8,1.3),40,.7);cam((.05,-2.0,1.5),(-.03,.9,1.38),36,3.6,(0,.7,1.4))
@S
def barge():
    night(.22);quad([(-60,-6,-.4),(60,-6,-.4),(60,40,-.4),(-60,40,-.4)],mat(30,.05,bump=.3,scale=.8));r=R(6);[box(r.uniform(-9,9),r.uniform(-1,20),-.42,r.uniform(.6,2.0),r.uniform(.4,1.2),.08,215,r.uniform(0,3)) for _ in range(46)];street(24,seed=8,fl=(2,4),lit=.10)
    def b():
        prism([(-3.2,0),(3.0,0),(3.7,.9),(-3.6,.9)],-.95,.95,34);box(0,0,.88,7.0,2.0,.06,70);box(2.2,0,.9,1.3,1.4,1.1,60);box(2.2,-.71,1.4,.5,.02,.36,16)
    grp(b,-.3,4.6,-.55,.28)
    for i,(x,y) in enumerate(((-2.7,3.7),(-2.0,4.1),(-1.4,3.85),(-.75,4.3),(-.2,4.15),(.5,4.6))):(woman if i%2==0 else man)(x,y,.3*(i%3-1),z=.35,h=1.6,coat=(60,90,44,120,70,100)[i],arms=('fold','carry','pocket')[i%3],hd=dict(hat=('scarf','cap')[i%2]))
    box(-5.5,23,3.0,.9,.2,1.0,mat(255,emit=22));light('POINT',(-5.5,22.4,3.4),e=300,size=.5);light('AREA',(-5,-3,6),(0,4,1),240,2);snowfall(200);cam((.6,-3.6,2.3),(-.6,5,1.1),31,6,(-1,4,1.2))
@S
def errata():
    night(.10);table(0,0,3.4,2.4);sheetp(0,.05,.785,1.25,1.7,230,.06,.01,0,0,2);[box(-.36+c*.36,.62-k*.062,.80,.30 if k%5!=4 else .2,.018,.001,105) for c in range(3) for k in range(20) if not(c==1 and 7<k<14)]
    box(0,-.03,.801,.36,.30,.001,236);[box(0,.09-k*.055,.803,.26 if k else .2,.026 if k==0 else .016,.001,35) for k in range(4)];[box(q*.17,-.03,.803,.006,.28,.001,25) for q in(-1,1)];[box(0,-.03+q*.14,.803,.35,.006,.001,25) for q in(-1,1)]
    def sc():
        for a in(-1,1):
            o=box(a*.02,.20,0,.045,.46,.012,mat(190,.2,.9));o.rotation_euler=(0,0,a*.16);bpy.ops.mesh.primitive_torus_add(major_radius=.075,minor_radius=.016,location=(a*.10,-.14,.006));C.object.data.materials.append(mat(30,.3))
    grp(sc,.42,-.22,.815,.9);rod((-.55,-.42,.81),(-.15,-.62,.83),.015,mat(70,.4),6);light('AREA',(-1.2,1.1,1.6),(0,0,.8),26,.25);light('AREA',(1.5,-1,2),(0,0,.8),7,.5);cam((.1,-1.05,1.62),(.02,-.05,.8),46,3.5,(0,-.05,.8))
@S
def farm():
    day(1.6,135,215,.9);ground(165,snow=True);[ (cyl(-7+i*1.0,5.4,0,.06,1.7,60)) for i in range(15)];[rod((-8,5.4,z),(8,5.4,z),.012,40) for z in(.5,.9,1.3,1.62)];house(6.5,12,7,5,1,130,90,snow=True);[cyl(-9+i*2.4,16+(i%3),0,.09,5,50) for i in range(9)];box(-.2,2.2,.42,2.6,.42,.07,100);[box(-.2+q*1.1,2.2,0,.08,.38,.42,80) for q in(-1,1)]
    man(-.75,2.0,.15,z=-.40,coat=100,arms='fold',hd=dict(hat='fedora',old=1,mous=1,hair=190,mouth=.6));man(.35,2.0,-.12,z=-.40,coat=60,arms='hold',hd=dict(hat='bowler',old=1,hair=170,mouth=.2));r=R(3)
    for i in range(9):
        for j in range(2):
            x,y=-3.4+i*.85,.3+j*.75;ball(x,y,.14,.17,120,(1,1,.85));[ball(x+.15*math.cos(a),y+.15*math.sin(a),.10,.12,95,(1,1,.35)) for a in [k*1.05+i for k in range(6)]]
    soldier(3.6,4.4,-.4);cam((.1,-2.9,1.45),(0,2.4,.95),34,5,(0,2,1.0))
@S
def merger():
    day(.6,120,195,.3);room(130,80,5,False);[box(q*2.4,4.9,1.4,1.5,.1,2.2,mat(245,emit=2)) for q in(-1,1)];r=R(9)
    def dk():box(0,0,.72,1.7,.85,.06,90);[box(q*.58,0,0,.42,.8,.72,80) for q in(-1,1)];[box(q*.58,-.41,.12+k*.2,.36,.02,.17,105) for q in(-1,1) for k in range(3)]
    grp(dk,0,2.0,.32,.06);man(-1.25,1.9,-1.4,coat=130,arms='hold',hd=dict(hat='cap'));man(1.3,2.1,1.4,coat=110,arms='hold',hd=dict(hat='cap',mous=1));woman(.2,.95,2.8,coat=60,arms=('hold','hold'),hd=dict(hat='bowler'));rod((-.75,1.45,1.12),(.8,1.5,1.12),.012,230);[box(-2.9+i*.55,1.2+.3*(i%2),0,.5,.42,.4,140,r.uniform(-.2,.2)) for i in range(2)];[sheetp(r.uniform(-2.5,2.5),r.uniform(.2,1.4),.01,.4,.55,235,r.uniform(0,3),.02,9,0,i) for i in range(9)];[quad([(x-.35,4.93,2.0+.0),(x+.35,4.93,2.0),(x+.35,4.93,2.9),(x-.35,4.93,2.9)],165) for x in(0,)];light('AREA',(-3,-1.6,4),(0,1.8,1),150,1.4);cam((.1,-2.9,1.6),(0,2,1.05),32,5,(0,1.7,1.2))
@S
def cellar():
    night(.10);ground(60);[box(x,5.2,0,.9,1.0,3.2,mat(85,.95,noise=.25,bump=.7)) for x in(-4.4,-1.5,1.5,4.4)];box(0,6.4,0,14,.5,5,mat(70,.95,noise=.25,scale=5,bump=.8));[box(0,5.2,3.1+k*.22,12,1.0,.22,mat(80,.95,noise=.2,bump=.5)) for k in range(4)]
    box(0,2.2,.0,1.9,1.1,.85,40);[box(q*.8,2.2,.85,.16,.5,1.25,44) for q in(-1,1)];box(0,2.2,2.05,2.0,.4,.2,44);cyl(0,2.2,1.3,.08,.8,130);box(0,2.15,1.2,1.2,.9,.12,60);rod((0,2.1,1.75),(1.35,1.7,1.95),.03,150);[wheel(-1.25,2.2,1.0,.5,95,8,math.pi/2,.06)]
    [box(-3.3+.05*(i%3),1.0+.04*(i%2),i*.055,.62,.46,.05,225-(i%2)*18,.05*(i%4)) for i in range(9)];[cyl(2.7+i*.35,3.6,0,.2,.6,90) for i in range(3)]
    man(1.65,1.5,-1.0,coat=84,arms=('up','fold'),shirt=215,hd=dict(hat='fedora',beard=1,old=1,hair=150));woman(-1.3,1.15,.7,coat=110,arms='hold',hd=dict(hat=None,hair=30,hs='bob'));man(-.35,3.3,0,coat=60,arms='fold',hd=dict(hat='bowler'))
    for x,y,z in((-.62,1.85,.86),(2.5,2.4,1.0),(-2.9,2.6,1.2)):cyl(x,y,z,.05,.16,mat(210,.2));ball(x,y,z+.21,.035,mat(255,emit=70),(1,1,1.7));light('POINT',(x,y-.15,z+.35),e=34,size=.08)
    [box(x,2.6 if x<0 else 2.4,0,.4,.4,1.0 if x>0 else 1.2,70) for x in(2.5,-2.9)];light('AREA',(-1.5,-2.5,3.0),(0,2,1.3),45,1);quad([(-.5,6.1,3.9),(.5,6.1,3.9),(.5,6.1,4.3),(-.5,6.1,4.3)],mat(200,emit=1.2));cam((.1,-2.9,1.6),(0,2.2,1.5),32,5,(0,1.8,1.4))
@S
def adawin():# the Chancellor's daughter, behind a window of the east wing
    night(.14);V=mat(150,.9,noise=.08,scale=1.5);box(-3.1,0,-2,4.2,.6,8,V);box(3.1,0,-2,4.2,.6,8,V);box(0,0,-2,2.1,.6,2.55,V);box(0,0,2.75,2.1,.6,3,V)
    for q in(-1,1):box(q*1.0,-.36,.5,.22,.2,2.35,205)
    box(0,-.40,.40,2.5,.34,.16,212);box(0,-.36,2.80,2.5,.28,.22,212);box(-.42,-.05,.55,.055,.07,2.25,200);box(0,-.05,2.18,1.9,.07,.05,200)
    [ball(-1.1+i*.2,-.44,.57,.11,mat(240,.7),(1.3,1,.42)) for i in range(12)];box(0,3.0,-.5,6,.1,5,mat(96,.9));[quad([(q*.98,.12,.5),(q*.62,.16,.5),(q*.74,.16,1.5),(q*.60,.16,2.8),(q*.98,.12,2.8)],mat(176,.9)) for q in(-1,1)]
    woman(.24,.42,.06,z=.24,h=1.68,coat=34,hd=dict(hat=None,hair=150,skin_=232,frown=.6),arms=(((-.08,-.12,-.22),(.02,-.36,-.10)),((.08,-.12,-.22),(-.04,-.34,-.12))),nod=.06,turn=-.12);[ball(.24+math.cos(a)*.082,.42-.045+math.sin(a)*.04,1.665,.013,240) for a in[i/14*2*math.pi for i in range(14)]];cyl(.24,.10,1.36,.028,.16,240);cyl(.24,.10,1.34,.08,.02,150);ball(.24,.10,1.555,.022,mat(255,emit=30),(1,1,1.8));light('POINT',(.24,.04,1.60),(0,0,0),7,.03)
    light('POINT',(-.5,1.5,2.1),(0,0,0),60,.2);light('AREA',(.8,-2.6,2.6),(.1,.3,1.5),26,1.2);snowfall(140,((-2,2),(-2.4,-.5),(0,3)),.016,4);cam((-.20,-2.9,1.70),(.10,.2,1.66),50,6,(.2,.4,1.7))
