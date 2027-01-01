"""the films of the endings: twenty seconds each, then a front page with a headline. python3 ends.py out spp shot[:frames] ..."""
import sys,os,time,math,random
import numpy as np
from kit import *;import kit,scenes,alba,bpy;from kit import _me;from mathutils import Vector
from alba import ease,frak,typer,lampdesk,office,bigchair
TAU=2*math.pi;F_='/home/claude/ml3ds/tools/fnt/'
def font(n,t,x,y,z,s,v=16,flat=False):kit.text.f=F_+n+'.ttf';q=kit.text(t,x,y,z,s,v,0,flat);kit.text.f=F_+'league.ttf';return q
def lerp(a,b,t):return a+(b-a)*t
def boot(x,y,z=0,tilt=0,leg=True):
    o=ob(_me(('boot',),lambda:skin(lambda p:np.maximum(su(su(cap(p,(0,.10,.10),(0,-.16,.085),.088,.080),cap(p,(0,.10,.13),(0,.12,.62),.080,.098),.06),cap(p,(0,-.16,.075),(0,-.24,.070),.078,.066),.04),-(p[...,2])),(-.2,-.45,-.02),(.2,.32,.74),.008,lambda V:np.where(V[:,2]<.030,150.,np.where(V[:,2]<.05,10.,26.)))),(x,y,z),0,.95);o.rotation_euler=(tilt,0,0)
# ================ 1 the knock
def hall(door):
    sky(0,0,.02);box(0,-2,-.02,8,4,.02,mat(30,.16,noise=.25,scale=2));[box(-4+i*.5,-2,.0005,.008,4,.0006,8) for i in range(17)];[box(0,-4+i*.5,.0005,8,.008,.0006,8) for i in range(9)]
    box(0,2.2,-.02,8,4.4,.02,mat(190,.5));box(0,4.4,0,8,.1,4,mat(245,emit=1.1));box(0,.9,2.6,3,1,.05,mat(255,emit=2.5));light('AREA',(.1,3.4,1.7),(0,-1,.1),130,1.2)
    for x,w in((-4.0,6.6),(4.12,7.0)):box(x,0,0,w,.16,4,mat(26,.8,noise=.1))
    [box(q,-.06,0,.10,.10,3,mat(48,.6)) for q in(-.69,.63)]
    def d():
        box(.62,0,.040,1.24,.05,2.6,mat(30,.55,noise=.18,scale=3,bump=.4));[box(.62+q*.30,-.03,.30,.46,.02,.75,mat(38,.55,noise=.15)) for q in(-1,1)];ball(1.14,-.06,1.0,.035,160)
    grp(d,-.64,0,0,-door)
def feet(X,Y,ph,lift=1):
    for q in(-1,1):s=math.sin(ph+(0 if q<0 else math.pi));boot(X+q*.105,Y-.20*s*lift,.05*max(0,math.cos(ph+(0 if q<0 else math.pi)))*lift)
def kc():cam((.02,-2.05,.17),(.0,0,.165),72)
def under(k,n):t=k/(n-1);e=min(1,t*1.15);hall(0);feet(-.10,lerp(2.0,.24,e),t*TAU*2.0,1-ease((t-.75)*4));feet(.42,lerp(2.9,.62,e),t*TAU*2.0+1.2,1-ease((t-.75)*4));kc()
def opened(k,n):
    t=k/(n-1);hall(ease(t/.42)*1.45);w=max(0,(t-.42)/.58);feet(-.10,lerp(.24,-1.05,w),w*TAU*1.4,1 if 0<w<1 else 0);w2=max(0,(t-.55)/.45);feet(.42,lerp(.62,-.30,w2),w2*TAU*1.1,1 if 0<w2<1 else 0);kc()
def cell(k,n):
    sky(10,14,.10);S=mat(70,.95,noise=.35,scale=3,bump=.6);box(0,1,-.1,8,8,.1,mat(60,.6,noise=.3,scale=2));[box(q*2.0,0,0,.3,5.2,3.4,S) for q in(-1,1)];box(0,0,2.9,6,6,.2,S);box(0,4.6,0,10,.2,3.6,mat(120,.95,noise=.25,scale=3,bump=.5))
    [cyl(-1.75+i*.27,1.6,0,.022,2.9,mat(34,.3),n=12) for i in range(14)];[box(0,1.6,z,3.8,.03,.05,mat(34,.3)) for z in(.35,1.55,2.5)];box(1.0,1.55,1.0,.16,.10,.24,mat(40,.3))
    box(-1.45,.2,.42,.9,2.4,.08,mat(110,.95));[box(-1.45,q,.0,.8,.08,.42,40) for q in(-.8,1.2)];cyl(1.4,.9,0,.14,.28,90)
    t=k/n;soldier(-3.4+t*6.8,3.1,math.pi/2,step=math.cos(t*TAU*3),fine=True);light('POINT',(.1,3.0,2.8),(0,0,0),190,.12);cyl(.1,3.0,2.82,.22,.12,30,.06);light('AREA',(0,-2.2,2.6),(0,1,.6),7,1);cam((.15,-1.55,.78),(.02,3,1.42),26)
# ================ the front page that waits for its headline: 400 pixels to a metre, seen from straight above
def photo_(img,x,y,w,h,z=.006):
    m=bpy.data.materials.new('ph');m.use_nodes=True;nt=m.node_tree;b=nt.nodes.get('Principled BSDF');i=nt.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f'/home/claude/shoot/p/{img}.png');nt.links.new(i.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=1
    me=pyd([(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],[(0,1,2,3)]);uv=me.uv_layers.new();a=(i.image.size[0]/i.image.size[1])/(w/h)
    for j,(u,v) in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[j].uv=(.5+(u-.5)/max(a,1),.5+(v-.5)*min(a,1))
    ob(me,m=m)
def sheet_(img,mast='The Morning Line'):
    w,h=.66,.88;box(0,0,0,w,h,.004,mat(240,.95,noise=.05,scale=9));B=lambda x,y,l,t,v:box(x,y,.004,l,t,.0008,v)
    if mast=='rusk':font('mr-dafoe',"Rusk's News",0,.340,.006,.125,16,True)
    else:frak(mast,0,.345,.006,.0985,16,True)
    B(0,.318,.62,.003,30);B(0,.312,.62,.003,30);B(0,.108,.60,.002,120)
    if img:
        photo_(img,-.155,-.010,.29,.200)
        for i in range(12):B(.155,.092-i*.0175,.28-(.07 if i%6==5 else 0),.0068,105)
        for q in(-1,1):[B(q*.155,-.135-i*.0175,.28,.0068,105) for i in range(16)]
def over(z=2):
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=.80;o=bpy.data.objects.new('c',c);C.scene.collection.objects.link(o);o.location=(0,.175,z);C.scene.camera=o
def held(img,m='The Morning Line'):
    night(.12);box(0,0,-.6,4,4,.05,mat(26,.8));grp(lambda:sheet_(img,m),0,0,0);H=mat(190,.6,noise=.1)
    for q in(-1,1):
        rod((q*.335,-.02,-.02),(q*.268,.03,.016),.020,H,14);ball(q*.268,.03,.016,.020,H);rod((q*.46,-.13,-.06),(q*.33,-.02,-.03),.045,mat(34,.9),16)
    light('AREA',(-.7,1.2,1.7),(0,.1,0),26,.6);light('AREA',(.9,-.4,1.5),(0,.1,0),7,.6);over()
def fknock(k,n):
    night(.06);box(0,0,-.05,3,3,.05,mat(74,.9,noise=.5,scale=5,bump=.8));grp(lambda:sheet_('bars'),0,0,.004);light('SPOT',(.5,2.6,2.2),(0,.15,0),420,.03,spot=.9);[rod((-1.1+i*.19,1.15,.75),(-1.1+i*.19,.95,1.1),.012,30) for i in range(12)];light('AREA',(-.8,-.6,1.8),(0,.1,0),9,.8);over(2.6)
def freaders(k,n):
    day(2.2,130,215,.6,(-3,4,5));box(0,0,-.05,3,3,.05,mat(226,.95,noise=.12,scale=9,bump=.5));grp(lambda:sheet_('empty'),0,0,.004);r=random.Random(5)
    [ball(r.uniform(-.45,.45),r.uniform(-.2,.52),.006,r.uniform(.003,.008),246) for _ in range(90)];[ball(q*.36,-.14+.1*i,.0,.07,238,(1,1.2,.35)) for q in(-1,1) for i in range(3)];over(2.6)
def frusk(k,n):
    dusk(1.2,.6);box(0,0,-.05,3,3,.05,mat(52,.4,noise=.35,scale=3));grp(lambda:sheet_(None,'rusk'),0,0,.004)
    for i,(x,y) in enumerate(((-.20,.02),(0,.02),(.20,.02),(-.20,-.13),(0,-.13),(.20,-.13))):
        box(x,y,.008,.185,.130,.0008,(206,120,206,120,206,120)[i]);v=(26,238,40,236,20,240)[i];cx,cy=x,y-.022;o=cyl(cx,cy,.0092,.070,.001,v,n=30);o.scale=(1,.22+.05*(i%3),1)
        if i%3==0:box(cx,cy+.030,.0095,.066,.058,.001,v,bev=0)
        elif i%3==1:o=cyl(cx,cy+.020,.0095,.040,.001,v,n=30);o.scale=(1,.9,1)
        else:box(cx,cy+.036,.0095,.050,.074,.001,v)
        box(cx,cy+.012,.0106,.074,.012,.001,v^0x7f)
        if i%2:rod((cx+.03,cy+.02,.012),(cx+.066,cy+.066,.012),.005,v)
    cyl(-.44,.30,0,.05,.06,90);light('AREA',(-.8,1.2,1.8),(0,.1,0),32,.7);over(2.6)
def ftrain(k,n):held('train2')
def fpen(k,n):held('podium')
def fnew(k,n):held('general2')
def fbird(k,n):held('leaflets')
# ================ 2 no readers
def kiosk_(stack,q,snow,k,rival=False):
    day(2.6,130,215,.7,(-6,-6,5));ground(176,snow=True);street(12,-28,28,seed=7,fl=(3,4),snow=True,lit=.1,shops=.4);T=k/4*TAU
    def ki():
        G=70;box(0,0,0,2.5,1.7,.95,G);box(0,.45,.95,2.5,.8,1.35,34);box(0,-.12,.98,2.1,.04,1.15,mat(255,emit=.9));[box(s*1.2,-.1,.95,.12,1.2,1.35,G) for s in(-1,1)];box(0,-.02,2.3,3.0,2.3,.14,G);prism([(-1.55,0),(1.55,0),(0,.62)],-1.15,1.15,238,loc=(0,0,2.42));box(0,-1.18,2.02,2.7,.05,.36,40);frak('The Morning Line',0,-1.21,2.11,.26,232);box(0,-.80,.93,2.6,.42,.06,110)
        r=random.Random(1);[box(.74+r.uniform(-.015,.015),-.80,.99+i*.035,.46,.36,.033,(238,222)[i%2],r.uniform(-.06,.06)) for i in range(stack)];[box(-.95,-.80,.99+i*.035,.40,.36,.033,(120,104)[i%2]) for i in range(max(1,9-stack//2) if rival else 0)]
        [box(.74+r.uniform(-.02,.02),-1.42,i*.035,.46,.36,.033,(236,220)[i%2],r.uniform(-.06,.06)) for i in range(max(0,stack-12)*2)]
        man(-.10,.22,0,z=.12,coat=70,hd=dict(hat='cap',hatv=50,mous=1),arms='fold',nod=.05+(.22 if stack>12 else 0),fine=True)
    grp(ki,1.3,2.4,0,-.14)
    for i in range(q):
        x,y=.92-i*.66,1.05+.05*(i%2)+i*.05;s=.03*math.sin(T+i*1.7);folk(x,y,math.pi/2*.85+(.9 if i==0 else 0),h=(1.75,1.64,1.8,1.7,1.6,1.76)[i%6],coat=(46,120,72,36,96,58)[i%6],sex='f' if i%3==1 else 'm',arms=('carry','pocket') if i%2 else 'pocket',res=.012,hres=.006,turn=s*2,lean=s*.2,head_=dict(hat='scarf',scarfv=(150,190)[i%2]) if i%3==1 else dict(hat=('fedora','cap','bowler')[i%3],hatv=40))
    cam((-1.0,-3.9,1.75),(.05,2.0,1.35),32)
def day1(k,n):kiosk_(4,7,0,k)
def day2(k,n):kiosk_(13,3,0,k,True)
def day3(k,n):kiosk_(24,1,0,k,True)
def wrap_(k,n):
    dusk(1.0,.45,(-3,-4,5));box(0,0,-.05,4,3,.05,mat(92,.6,noise=.3,scale=3));t=k/(n-1);H=mat(196,.6,noise=.1);f1=ease((t-.34)/.22);f2=ease((t-.62)/.22);w,h=.60,.80
    def half(s,f):
        def g():
            box(s*w*.3,0,0,w*.6,h,.003,mat(238,.95))
            if s<0 or 1:[box(s*w*.3,.10-i*.03,.003,w*.5,.010,.001,110) for i in range(12)]
        g_=grp(g,s*.105,0,.004);g_.rotation_euler=(0,-s*f*math.pi*.985,0);g_.location=(s*.105,0,.004+.17*math.sin(min(1,f)*math.pi*.5))
    box(0,.02,0,.215,h-.06,.003,mat(238,.95));frak('The Morning Line',0,.31,.006,.083,16,True);half(-1,f1);half(1,f2)
    L=ease((t-.04)/.20)
    if f2<.99:
        def lf():
            o=ball(0,0,.075,1,mat(172,.75,noise=.10,scale=9,bump=.08),(.105,.21,.085));[(lambda q:setattr(q,'rotation_euler',(0,0,.7)))(ball(0,-.11+i*.075,.150-.012*abs(i-1.5),1,mat(246,.9),(.062,.014,.016))) for i in range(4)]
        grp(lf,0,-.04,.62*(1-L))
    else:ball(0,-.04,.02,1,mat(238,.95),(.10,.21,.05))
    def hand(x,y,z,s):
        rod((x+s*.46,y-.36,z+.26),(x+s*.10,y-.06,z+.06),.07,mat(44,.95),16);ball(x+s*.06,y-.03,z+.045,.05,H,(1.2,1,.7))
        for i in range(4):rod((x+s*.05,y+.02-.026*i,z+.045),(x-s*.05,y+.035-.028*i,z+.025),.0145,H,10);ball(x-s*.05,y+.035-.028*i,z+.025,.0145,H)
    if t<.30:hand(.06,-.04,.66*(1-L)+.12,1);hand(-.06,-.02,.66*(1-L)+.12,-1)
    else:hand(-.42*math.cos(f1*1.95)+.02-.5*ease((t-.62)/.2) if f1<1 or t>.6 else -.10,-.04,.03+.26*math.sin(f1*math.pi),-1);hand(.42*math.cos(f2*1.95)-.02+.55*ease((t-.86)/.13) if f2>0 else .44,-.04,.03+.26*math.sin(f2*math.pi),1)
    light('AREA',(-1.2,.9,1.6),(0,0,0),30,.6);cam((0,-.78,1.25),(0,-.01,.06),38)
# ================ 3 paid in full
def frontage(new,z,tilt,k):
    day(2.8,130,215,.75,(-6,-7,6));ground(170,cob=True);W=mat(150,.95,noise=.18,scale=4,bump=.4);box(0,2,0,14,2,8,W);[box(x,.98,4.75,1.0,.1,1.5,200) for x in(-3.6,-1.2,1.2,3.6)];[box(x,.93,4.83,.84,.06,1.34,mat(26,.15)) for x in(-3.6,-1.2,1.2,3.6)];box(0,.95,3.98,14,.3,.12,190)
    [box(x,.95,.7,2.3,.1,2.0,mat(30,.15)) for x in(-2.4,2.4)];[box(x,.92,.62,2.5,.12,.1,190) for x in(-2.4,2.4)];box(0,.95,0,1.3,.12,2.7,46);box(0,.9,2.75,8.2,.05,1.15,mat(172,.95,noise=.3,scale=6))
    def s():
        box(0,0,-.42,6.4,.10,.86,mat(20 if not new else 226,.4));box(0,.03,-.46,6.56,.08,.94,mat(170 if not new else 60,.4))
        if new:font('mr-dafoe',"Rusk's News",0,-.075,-.24,.80,20)
        else:frak('The Morning Line',0,-.075,-.21,.64,232)
    grp(s,0,.72,z,(0,tilt,0));[rod((q*2.7,.72,z+.4-q*2.7*math.sin(tilt)),(q*2.7,.85,7.6),.022,60) for q in(-1,1)]
    a=.12*math.sin(k*.9);[man(x,-.25,math.pi+ro,coat=c,arms=('up','up') if i<1 else ('up','fold'),nod=-.25,hd=dict(hat='cap'),lean=-.03+a*.2) for i,(x,ro,c) in enumerate(((-3.0,.2,70),(3.05,-.2,96)))];[rod((q*2.7,.80,7.6),(q*2.95,-.35,2.2),.018,70) for q in(-1,1)]
    cam((-1.1,-6.6,1.5),(.0,1.0,2.85),31)
def signd(k,n):t=k/(n-1);e=ease(t);frontage(False,lerp(3.32,1.05,e),.10*math.sin(t*9)*(1-t)+.05*math.sin(t*4),k)
def signu(k,n):t=k/(n-1);e=ease(t*1.12);frontage(True,lerp(1.05,3.32,e),(.09*math.sin(t*8+1))*(1-e),k)
def hatstand(x,y,z,v,tall=False):cyl(x,y,z,.07,.015,60);rod((x,y,z),(x,y,z+.20),.010,150);cyl(x,y,z+.20,.155,.012,v);cyl(x,y,z+.21,.085,.15 if tall else .09,v,.078);cyl(x,y,z+.215,.088,.025,230 if v<120 else 40)
def rdesk(k,n):
    dusk(1.0,.42,(3,5,4));office(win=236);box(0,3.10,1.80,.96,.05,.46,30);box(0,3.07,1.83,.90,.05,.40,226);font('mr-dafoe',"Rusk's News",0,3.03,1.97,.20,20);t=k/n;q=.5+.5*math.sin(t*TAU)
    folk(0,1.95,0,z=-.40,sex='f',h=1.7,res=.009,hres=.0034,coat=34,arms=(((-.05,-.14,-.24),(.02,-.40,-.20)),((.05,-.14,-.24),(-.02+.07*math.sin(t*TAU*2),-.40,-.19))),lapel=True,shirt=225,head_=dict(scenes.RUSK if hasattr(scenes,'RUSK') else kit.RUSK),nod=.20*(1-q),turn=.10*q)
    [ball(-.09+i*.022,1.95-.135-.012*math.sin(i*.4),1.045-.045*math.sin(i*math.pi/8),.011,240) for i in range(9)];box(0,1.28,.785,.40,.28,.004,246);rod((.03+.07*math.sin(t*TAU*2),1.50,.80),(.08+.07*math.sin(t*TAU*2),1.58,.97),.008,20)
    hatstand(-.85,1.05,.78,24,True);hatstand(-.48,.85,.78,226);hatstand(.62,.85,.78,40);hatstand(1.0,1.1,.78,232,True);[cyl(1.45,1.7-.0*i,.0+i*.34,.30,.32,(200,120,220)[i],.30) for i in range(3)];[cyl(1.45,1.7,.30+i*.34,.315,.05,60) for i in range(3)]
    [light('AREA',(x,2.9,2.1),(x*.3,-.3,.6),70,1.2) for x in(-1.35,1.35)];light('AREA',(-1.3,-1.6,2.3),(0,1.9,1.0),75,.9);cam((-.25,-1.35,1.45),(.04,1.7,1.08),34,5,(0,1.8,1.1))
# ================ 4 the 21:40
def tele(x,y,z,ring,k):
    G=mat(16,.15);j=.012*math.sin(k*2.6)*ring
    def f():
        box(0,0,0,.30,.26,.09,G,bev=.03);prism([(-.12,0),(.12,0),(.07,.11),(-.07,.11)],-.07,.09,G,loc=(0,.03,.08));o=cyl(0,-.095,.115,.065,.02,200);o.rotation_euler=(math.pi/2-.5,0,0);[ball(.043*math.cos(a),-.112+.02*math.sin(a),.115+.040*math.sin(a),.009,20) for a in(i*TAU/10 for i in range(10))]
        def r():rod((-.15,0,0),(.15,0,0),.018,G,14);[ball(q*.155,0,-.018,.042,G,(1,1,.8)) for q in(-1,1)]
        grp(r,0,.03+j*.3,.225+abs(j),(0,j*2.2,0))
    grp(f,x,y,z,.25)
def noffice(k,ring,clock=True):
    night(.14);office(win=70);typer(-.92,1.15,.78,.35);lampdesk(.80,1.25);[sheetp(-.30+.3*j,.95,.79,.24,.32,236,.2*j-.2,.01,9,0,j) for j in range(2)];light('POINT',(.80,1.20,1.10),(0,0,0),34,.08);light('AREA',(.2,1.5,2.7),(0,.6,.8),45,.8);tele(.33,.86,.78,ring,k)
def wclock(x,y,z,s=.3):
    o=cyl(x,y,z,s,.06,40);o.rotation_euler=(math.pi/2,0,0);o=cyl(x,y-.05,z,s*.9,.04,235);o.rotation_euler=(math.pi/2,0,0);y-=.10
    [rod((x+math.sin(a)*s*.72,y,z+math.cos(a)*s*.72),(x+math.sin(a)*s*.84,y,z+math.cos(a)*s*.84),s*.02,20) for a in(i*TAU/12 for i in range(12))]
    for a,l,w in(((9+40/60)/12*TAU,.45,.035),(40/60*TAU,.70,.022)):rod((x,y,z),(x+math.sin(a)*s*l,y,z+math.cos(a)*s*l),s*w,14)
def phone(k,n):noffice(k,1);wclock(-.35,3.05,1.40,.21);cam((.62,-.42,1.26),(.10,1.35,.98),36,3.5,(.33,.86,.9))
def phonew(k,n):noffice(k,1);wclock(0,3.0,2.55,.20);grp(bigchair,0,-.05,0,math.pi+.5);cam((-.60,-2.6,1.75),(.05,.7,1.22),34,5,(0,0,1.2))
def depart(k,n):
    t=k/(n-1);sky(40,90,.5);key(.7,(5,-5,6),2);ground(120,snow=True);box(0,-2.2,0,60,4.4,.9,130);[cyl(-10+i*4,-.6,.9,.12,3.2,50) for i in range(7)];box(0,-1.2,4.1,60,4.4,.2,45)
    for i in range(6):ball(-8+i*4,-1.2,3.68,.09,mat(255,emit=60));light('POINT',(-8+i*4,-1.3,3.5),e=300,size=.1)
    X=1.0+11*t*t;kit.train(X,2.4,0,3);smoke(X+2.8,2.4,4.0,12,1.3,170,-.7-1.2*t,.7,2);[smoke(X+q,1.4,.7,6,.9,200,-.5,.5,i) for i,q in enumerate((1.5,-1.0,3.0))];wclock(-1.6,-1.0,3.25,.42);box(1.9,-.95,2.98,1.7,.08,.5,225);font('league','21:40',1.9,-1.01,3.08,.36,25)
    man(3.6,-1.0,-.4,z=.9,coat=36,arms=('up','down'),hd=dict(hat='officer',hatv=30));cam((-2.8,-5.4,2.2),(1.6,1.6,2.05),30)
def window_t(k,n):
    t=k/n*TAU;night(.22);W=mat(52,.35);[box(x,0,0,1.7,.12,3.2,W) for x in(-1.75,1.75)];box(0,0,0,2,.12,.98,W);box(0,0,2.02,2,.12,1.2,W);[box(q*.90,-.04,.98,.08,.10,1.04,150) for q in(-1,1)];[box(0,-.055,z,1.90,.10,.07,150) for z in(.95,1.98)];box(0,-.07,.55,5.2,.03,.05,190)
    box(0,1.9,0,5,.1,3.2,mat(96,.9,noise=.1));light('AREA',(0,.9,2.5),(0,.7,1.2),75,.9)
    woman(.30,.62,.12,z=-.02,coat=120,hd=dict(hat=None,hair=40,skin_=214,hs='bob'),arms=('down','fold'),nod=.03*math.sin(t),turn=-.20+.1*math.sin(t));kid(-.32,.42,-.05,h=1.36,z=.10,coat=160,hd=dict(mouth=.8),arms=('down',((.12,-.06,.10),(.12+.07*math.sin(t*2),-.16,.36))),turn=.1)
    # you, on the other seat: a hat, and a newspaper
    man(-.98,.40,2.45,z=-.10,coat=40,hd=dict(hat='fedora',hatv=36,hair=40),turn=.25,arms='down');[smoke(-2.4+((i*1.3+k/n*2.6)%5.2),-.6,-.35,5,.4,190,-.4,.22,i) for i in range(4)];light('AREA',(-1.4,-2.6,2.6),(0,0,1.3),60,.8);cam((.18,-2.35,1.52),(.02,.2,1.44),42,5,(0,.45,1.4))
# ================ 5 the loyal pen
def palfront(k,n,ban=True):
    day(3,120,215,.8);ground(170,cob=True);box(0,6,0,30,2,14,mat(195,.9,noise=.05));[box(x,4.95,0,.7,.3,14,215) for x in(-13,-9,-5.6,5.6,9,13)];[box(x,4.93,z,1.5,.12,3.0,26) for x in(-11,-7.3,7.3,11) for z in(.6,4.6)]
    box(0,4.86,4.4,2.5,.1,2.75,225);box(0,4.80,4.4,2.1,.1,2.55,12);box(0,4.1,3.9,8,1.9,.4,215);[cyl(-3.7+i*.46,3.3,4.3,.10,.75,225,.07) for i in range(17)];box(0,3.3,5.0,8,.35,.16,225);[flag(q*4.6,4.6,9.6,1.6,5.0,42,k/n*TAU+q) for q in(-1,1)]
    if ban:
        V=[];F=[];N=24
        for i in range(N+1):x=-3.2+6.4*i/N;z=.10*math.cos(i/N*TAU)-.10;y=.03*math.sin(i/N*9+k/n*TAU);V+=[(x,3.4+y,7.02+z),(x,3.4+y,7.78+z)]
        ob(pyd(V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N)],True),m=mat(26,.9));[rod((q*3.2,3.4,7.75),(q*3.9,4.9,8.9),.02,60) for q in(-1,1)]
def sq(n_,k,n,y0=-4.6,seed=3):
    O=kit.crowd(rows(n_,13,-7.0,7.0,y0,.95,3),seed,math.pi,arms=('up','wave','down','wave','up'),res=.018,hres=.009,jit=.18);r=random.Random(5)
    for o in O:
        if o is None:continue
        a=r.random()*TAU;o.location.z+=.035*math.sin(k/n*TAU*2+a);o.rotation_euler=(o.rotation_euler[0],.05*math.sin(k/n*TAU*2+a),o.rotation_euler[2])
def wv(q,s=1):return((s*.15,-.05,.16),(s*(.13+.10*q),-.10,.44))
def balcf(k,n):
    t=k/(n-1);e=ease(t);palfront(k,n);sq(5,k,n);chan(0,3.9,0,z=4.3,arms=('down',wv(math.sin(t*TAU*4))));man(-1.5,4.2,0,z=4.3,coat=30,hd=dict(hat='officer',hatv=40,old=1),fine=False);man(1.6,4.2,0,z=4.3,coat=36,hd=dict(hat='bowler',mous=1),fine=False);cam((lerp(-1.6,-.2,e),lerp(-11.0,-4.6,e),lerp(3.0,5.2,e)),(0,3.6,lerp(4.4,6.35,e)),lerp(30,43,e))
def balco(k,n):
    t=k/(n-1);palfront(0,1);e=ease(t/.45);chan(lerp(0,1.35,ease(t/.35)),3.9,lerp(0,-.75,ease((t-.2)/.3)),z=4.3,arms=('down','down') if t<.5 else ('down','fold'));man(-1.9,4.2,.2,z=4.3,coat=30,hd=dict(hat='officer',hatv=40,old=1),fine=True)
    if t>.22:
        w=ease((t-.22)/.45);u=max(0,(t-.70)/.30);p=w*TAU*1.5;man(0,lerp(4.95,3.85,w),0,z=4.3+.02*abs(math.sin(p)),coat=118,trous=70,step=math.sin(p) if w<1 else 0,arms=('down',wv(math.sin(u*TAU*2)) if u>.04 else 'down'),hd=dict(hat='fedora',hatv=150,skin_=34,hair=20),nod=.34);light('AREA',(-1.2,.6,8.2),(0,3.9,5.2),160,1.2)
    cam((-.2,-4.6,5.2),(0,3.6,6.35),43)
def wave(k,n):
    day(2.6,130,220,.75,(-5,8,8));t=k/n*TAU;box(0,-.6,-.1,9,3.0,.1,205);[cyl(-3.7+i*.46,.75,0,.10,.75,225,.07) for i in range(17)];box(0,.75,.72,9,.35,.16,228);man(0,.05,math.pi,coat=118,trous=70,arms=(wv(math.sin(t),-1),'down'),hd=dict(hat='fedora',hatv=150,hair=60));[box(q*2.45,-.4,0,.8,.8,5,215) for q in(-1,1)]
    def f():
        ground(168,cob=True);O=kit.crowd(rows(11,15,-9.5,9.5,4.4,1.05,4),6,0,arms=('up','wave','up','wave','down'),res=.020,hres=.009,jit=.2);r=random.Random(5)
        for o in O:
            a=r.random()*TAU;o.location.z+=.05*math.sin(t+a);o.rotation_euler=(-.10,.06*math.sin(t+a),o.rotation_euler[2])
        street(19,-34,34,seed=9,fl=(3,4),lit=0);[flag(-9+i*4.5,18.4,8.5,1.5,4,42,t+i) for i in range(5)]
    grp(f,0,0,-4.3);cam((-.75,-2.7,2.35),(.15,4.2,.35),29)
# ================ 6 new management
def tanksd(k,n):
    t=k/(n-1);sky(100,215,.55);key(2.0,(9,-3,2.6),1);ground(165,cob=True);kit.palace(0,34,.8,200);street(20,-44,-14,seed=4,fl=(3,4),lit=.1);street(20,14,44,seed=8,fl=(3,4),lit=.1)
    for i,(x,y0) in enumerate(((-2.9,15.0),(1.6,18.0),(5.6,21.5),(-7.2,20.0))):y=y0-11.0*t;kit.tank(x,y,-math.pi/2);smoke(x+.6,y+2.8,1.2,4,.6,120,.3,.35,i)
    [soldier(-5.0+i*.0,12.5-11*t+i*1.2,0,step=math.cos(t*TAU*6+i),fine=False) for i in range(5)];fog(.010,200,60,22);cam((-.4,-5.0,1.05),(.2,14,3.0),30)
def bust(kind):
    """a painted head and shoulders: the figure cut at the belt and pressed flat on the canvas"""
    import bmesh
    o=(kit.chan if kind=='chan' else kit.varga)(0,0,.18 if kind=='chan' else -.15,arms='down' if kind=='chan' else 'fold');me=o.data.copy();b=bmesh.new();b.from_mesh(me);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,.96),plane_no=(0,0,1),clear_inner=True);b.to_mesh(me);b.free();o.data=me
    p=bpy.data.objects.new('e',None);C.scene.collection.objects.link(p);o.parent=p;o.location=(0,0,-.96);p.scale=(1.30,.12,1.30);return p
def canvas(kind,z,x=0,rot=0):
    def f():
        box(0,0,-.70,1.10,.03,1.40,mat(120 if kind=='chan' else 88,.9,noise=.35,scale=2))
        b=bust(kind);b.location=(0,-.04,-.70);
        box(0,-.03,-.98,1.6,.02,.28,mat(170,.9)) if False else None
    return grp(f,x,3.0,z,(0,rot,0))
def pframe(x,z,rot):
    def f():
        G=mat(196,.35,.5,noise=.1)
        for q in(-1,1):box(q*.62,-.10,-.82,.16,.14,1.64,G,bev=.02);box(0,-.115,q*.76-.08,1.42,.14,.16,G,bev=.02);box(q*.545,-.13,-.70,.03,.12,1.40,60)
        box(0,-.10,-1.75,1.40,.12,.80,mat(104,.9)) if False else None
    return grp(f,x,3.0,z,(0,rot,0))
def pwall():
    night(.16);room(104,60,3.2,True);[box(q*2.1,3.05,0,.5,.3,5,150) for q in(-1,1)];[flag(q*1.45,3.0,3.7,.75,2.6,42,q) for q in()];light('AREA',(-1.6,-.6,3.4),(0,3,1.9),150,.8);light('AREA',(2.2,.2,2.6),(0,3,1.6),30,.8)
def swap(k,n):
    t=k/(n-1);pwall();box(0,3.06,1.20,1.10,.02,1.42,mat(134,.95));o=ease(t/.36);i=ease((t-.52)/.40)
    if o<1:canvas('chan',1.92+1.9*o)
    if t>.5:canvas('varga',3.82-1.9*i)
    # what hangs below the shoulders is behind the wainscot
    pframe(0,1.92,0);[soldier(q*1.28,2.35,math.pi-q*.35,arms=('up','up') if (.0<t<.4 or t>.5) else 'down',gun=False,nod=-.25) for q in(-1,1)];cam((-.25,-1.1,1.55),(0,3,1.80),34)
def fix(k,n):
    t=k/(n-1);pwall();e=ease((t-.12)/.34);r=.085*(1-e);canvas('varga',1.92,0,r);pframe(0,1.92,r);u=ease((t-.60)/.30)
    A=(((-.08,-.16,.18),(.02,-.30,.40)),'down') if u<.35 else 'fold';x=.80;kit.varga(x,2.32,lerp(math.pi-.55,.12,u),arms=A,nod=-.12*(1-u),turn=-.15*(1-u));cam((-.10+.05*t,-1.1+.35*t,1.55),(.20,3,1.72),36)
# ================ 7 a bird over the door
def plume(x,y,z,rot,s=1,tilt=0,roll=0):
    V=[];F=[];N=18
    for i in range(N+1):
        u=i/N;w=.030*math.sin(min(1,u*1.15)**.8*math.pi)**.7*(1-.25*u) if 0<u<1 else 0;c=.05*u*u;w*=1 if u>.14 else 0
        V+=[(c-w*.75,u*.34,.010*math.sin(u*3)+w*.18),(c,u*.34,.010*math.sin(u*3)),(c+w,u*.34,.010*math.sin(u*3)+w*.18)]
    for i in range(N):F+=[(3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4)]
    def f():ob(pyd(V,F,True),m=mat(8,.45,noise=.4,scale=40));[rod((.05*(i/9)**2,i/9*.34,.010*math.sin(i/9*3)+.002),(.05*((i+1)/9)**2,(i+1)/9*.34,.010*math.sin((i+1)/9*3)+.002),.0022*(1-i/12),90,6) for i in range(9)]
    return grp(f,x,y,z,(tilt,roll,rot),s)
def quill(k,n):
    night(.12);box(0,0,-.1,6,4,.1,mat(58,.4,noise=.35,scale=3));t=k/(n-1);sheetp(-.12,.02,.002,.50,.68,240,.05,.008,0,0,2);L=min(9,2+int(t*9)) if t<.70 else 8
    grp(lambda:[box(-.01,.22-i*.045,0,.36 if i<L-1 or t>.7 else .36*((t*9)%1),.007,.001,40) for i in range(L) if (i<L-1 or t>.7 or (t*9)%1>.05)],-.12,.02,.016,.05)
    H=mat(196,.6,noise=.1);SL=mat(30,.9);y=.22-(L-1)*.045+.02;x=-.30+.36*(((t*9)%1) if t<.7 else 1);x+=.02*math.sin(k*2.1)*(t<.7);C_=lambda p0,p1,r,m=H:(rod(p0,p1,r,m,14),ball(*p1,r,m))
    rod((x,y,.018),(x+.11,y-.05,.20),.0075,24,12)
    for i in range(3):C_((x+.10+.01*i,y-.055-.022*i,.06),(x+.035+.012*i,y-.018-.018*i,.048-.012*i),.0145)
    C_((x+.09,y-.02,.085),(x+.040,y-.004,.060),.016);C_((x+.20,y-.11,.075),(x+.10,y-.06,.062),.043);C_((x+.60,y-.34,.17),(x+.24,y-.13,.085),.070,SL);rod((x+.28,y-.155,.092),(x+.23,y-.125,.084),.058,235,18)
    f=ease((t-.10)/.60);z=1.05*(1-f)+.012;plume(-.52+.10*math.sin(f*9)*(1-f)-.0,.02+.12*math.cos(f*7)*(1-f),z,-.55+.8*math.sin(f*6)*(1-f),1.25,.35*math.sin(f*8)*(1-f),.6*math.cos(f*8)*(1-f))
    lampdesk(-.95,.62,0);light('AREA',(-1.1,.9,1.5),(0,0,0),34,.5);light('AREA',(1.4,-1.2,1.6),(0,0,0),12,1.);cam((-.10,-1.08,1.12),(-.14,.04,.05),38,6,(-.1,0,.05))
NINE=((-1.75,.55,'m',44,dict(hat='cap',hatv=60,beard=1)),(-.98,.65,'f',110,dict(hat='scarf',scarfv=180)),(-.12,.7,'m',24,dict(hat='fedora',hatv=18)),(.72,.65,'m',84,dict(hat=None,hair=30,glasses=1)),(1.55,.55,'f',60,dict(hat=None,hair=70,hs='bob')),(-1.35,-.1,'m',96,dict(hat='bowler',hatv=36,mous=1)),(-.50,-.18,'f',150,dict(hat=None,hair=30)),(.36,-.18,'m',52,dict(hat='cap',hatv=90)),(1.18,-.1,'m',120,dict(hat=None,hair=190,old=1)))
def nine_(k=0,n=1,fine=True):
    for i,(x,y,s,c,h) in enumerate(NINE):folk(x,y,-x*.08+.05*math.sin(i*2.3),z=.32 if y>.3 else 0,sex=s,h=1.62 if s=='f' else 1.76,coat=c,arms=('fold','down','pocket','fold','down','pocket','fold','fold','pocket')[i],res=.011 if fine else .016,hres=.0045 if fine else .008,turn=.06*math.sin(k/n*TAU+i),head_=h);plume(x+.11,y-.165,1.36*(1.62 if s=='f' else 1.76)/1.75+(.32 if y>.3 else 0)-.13,0,.38,math.pi/2)
    box(0,.62,0,4.4,.6,.32,120)
def fotog(x,y,rot=math.pi):
    def f():[rod((0,0,1.35),(.42*math.cos(a),.42*math.sin(a),0),.022,70) for a in(.5,2.6,4.7)];box(0,0,1.35,.34,.30,.30,mat(60,.5),bev=.02);o=cyl(0,-.15,1.50,.07,.16,20);o.rotation_euler=(math.pi/2,0,0)
    grp(f,x,y,0,rot);man(x+.05,y-.55,math.pi,coat=36,arms=('up','fold'),nod=.18,hd=dict(hat='cap'));rod((x-.28,y-.65,1.95),(x-.28,y-.65,2.2),.014,90);box(x-.28,y-.65,2.2,.40,.06,.05,160)
def bcity(k=0,n=1):ground(176,snow=True);street(9,-30,30,seed=6,fl=(3,4),snow=True,lit=.2);[flag(-6+i*4,8.5,7.0,1.2,3.0,230,k/n*TAU+i,False) for i in range(4)]
def nine(k,n):day(2.8,130,215,.8,(-5,-7,6));bcity(k,n);nine_(k,n);fotog(-1.25,-3.4);kit.crowd([(3.4,2.5),(4.2,1.6),(-3.6,2.4),(-4.4,1.6),(4.9,3.0),(-5.0,3.2)],3,0,1.0,arms=('up','wave','down'),res=.016,hres=.0075);cam((.75,-6.0,1.75),(-.05,.4,1.25),36)
def ninep(k,n):day(2.8,130,215,.8,(-5,-7,6));bcity();nine_();cam((0,-6.2,1.45),(0,.4,1.14),50)
def towin(k,n):
    t=k/(n-1);e=ease(t*1.1);day(2.6,130,215,.7,(-6,-7,6))
    def out():bcity(k,n);grp(lambda:nine_(fine=False),0,2.4,0,.0);fotog(-1.0,-1.2);kit.crowd([(3.2,3.6),(4.0,2.6),(-3.4,3.4),(-4.4,2.4),(5.0,4.0),(-5.2,4.4),(3.8,.6),(-4.2,.4)],3,0,1.2,arms=('up','wave','down'),res=.020,hres=.009)
    grp(out,0,5.6,-1.75);W=mat(70,.9);[box(x,1.6,0,3,.2,4,W) for x in(-2.35,2.35)];box(0,1.6,0,2,.2,.92,W);box(0,1.6,2.55,2,.2,1.5,W);[box(q*.82,1.50,.92,.07,.08,1.65,205) for q in(-1,1)];[box(0,1.485,z,1.72,.08,.06,205) for z in(.92,1.9,2.52)];box(0,1.50,.92,.05,.06,1.6,205);box(0,1.38,.86,1.9,.34,.07,215)
    table(0,.25,2.6,1.1);sheetp(-.12,.0,.785,.50,.68,240,.05,.008,9,0,2);plume(-.52,.02,.80,-.55,1.25);lampdesk(-1.05,.5);light('AREA',(-.6,-1.2,2.4),(0,.2,.8),30,.8);cam((lerp(-.10,.0,e),lerp(-1.08,-.35,e),lerp(1.90,1.72,e)),(lerp(-.14,.0,e),lerp(.04,6.0,e),lerp(.80,-.10,e)),lerp(38,44,e))
# ================ 8 more than one newspaper
NAMES=(('mr-dafoe','The Voice'),('league','DAILY BELL'),('frak','The New Page'),('league','TRAM NEWS'),('frak','Orrin Post'),('league','FREE WORD'),('mr-dafoe','Evening Star'),('league','THE MINER'),('frak','The Ladder'),('league','THE KETTLE'))
SLOT=((-1.02,1.36),(-.34,1.36),(.34,1.36),(1.02,1.36),(-.86,.70),(.86,.70),(-1.02,.04),(-.34,.04),(.34,.04),(1.02,.04))
def paper_up(font_,t,w,h,big=False,seed=0):
    r=random.Random(seed);box(0,0,0,w,.012,h,mat(238 if seed%3 else 224,.95));f=lambda x,z,l,q,v:box(x,-.008,z,l,.004,q,v)
    if font_=='frak':frak(t,0,-.012,h*.84,.118 if big else .072,16)
    else:font(font_,t,0,-.012,h*.84,.098 if font_=='league' else .115,16)
    f(0,h*.80,w*.9,.006,30);[f(0,h*(.70-.085*i),w*(.84-.2*i),h*.055,26) for i in range(2 if big or seed%2 else 1)];sx=-1 if seed%2 else 1;f(sx*w*.21,h*.16,w*.42,h*.36,(110,70,150)[seed%3]);[f(-sx*w*.23,h*(.48-.045*i),w*.38,.009,110) for i in range(9)]
def rack(k,n):
    sky(130,215,.7);box(0,.1,-.4,6,.1,3.4,mat(74,.7,noise=.15,scale=3));[box(0,.0,z-.05,3.2,.16,.05,120) for z in(0,.66,1.32)];[box(q*1.62,-.02,-.4,.12,.22,3.2,58) for q in(-1,1)]
    grp(lambda:paper_up('frak','The Morning Line',.62,.60,True,1),0,-.02,.67);t=k/(n-1)*11.2-.7
    for i in range(10):
        q=(3,7,0,5,9,1,4,8,2,6)[i];e=ease((t-i)/1.0)
        if t<=i:continue
        x,z=SLOT[q];sd=-1 if x<0 else 1;X=x+sd*(1-e)*1.9;grp(lambda:paper_up(*NAMES[q],.54,.56,False,q+2),X,-.03-.10*(1-e),z,(0,.10*(1-e)*sd,0))
        if e<1:rod((X+sd*.25,-.10,z+.10),(X+sd*1.2,-.30,z-.10),.06,mat(60,.9),14);ball(X+sd*.24,-.11,z+.11,.055,200)
    key(2.4,(-4,-6,5));cam((0,-3.6,1.12),(0,0,.94),45)
def bunting(y,z,x0=-9,x1=9):
    P=lambda x:z-.5*math.sin((x-x0)/3%1*math.pi);n=54;[rod((x0+(x1-x0)*i/n,y,P(x0+(x1-x0)*i/n)),(x0+(x1-x0)*(i+1)/n,y,P(x0+(x1-x0)*(i+1)/n)),.012,60) for i in range(n)]
    for i in range(1,n,2):x=x0+(x1-x0)*i/n;quad([(x-.14,y,P(x)),(x+.14,y,P(x)),(x,y,P(x)-.36)],(230,60,140)[i//2%3])
def queue(k,n):kiosk_(9,9,0,k*4/n);bunting(3.2,4.4)
def argue(k,n):
    day(3.0,140,220,.85,(-5,-7,6));ground(176,snow=True);street(10,-28,28,seed=7,fl=(3,4),snow=True,lit=.2,shops=.8);bunting(6,4.6);t=k/n*TAU;P=lambda f,nm,sd:grp(lambda:paper_up(f,nm,.46,.60,False,sd),0,0,0)
    a=.10*math.sin(t*2);man(-.62,.2,.55,coat=60,arms=('hold','fold'),hd=dict(hat='bowler',hatv=30,mous=1,mouth=.5+.4*math.sin(t*3)),nod=.05+.05*math.sin(t*2),turn=.25);g=grp(lambda:paper_up('frak','The Morning Line',.46,.60,False,1),-.44,-.22,.66,(-.45+a*.3,0,.35))
    woman(.62,.2,-.55,coat=130,arms=('hold','fold') if k%n<n//2 else ('point','fold'),hd=dict(hat='scarf',scarfv=200,mouth=.5-.4*math.sin(t*3)),nod=.05-.05*math.sin(t*2),turn=-.25);grp(lambda:paper_up('league','TRAM NEWS',.46,.60,False,3),.44,-.22,.62,(-.45-a*.3,0,-.35))
    for i,(x,y,ro,c) in enumerate(((-1.9,1.5,.35,96),(-1.05,1.9,.1,40),(0,2.1,0,150),(1.0,1.9,-.1,70),(1.9,1.4,-.35,110))):folk(x,y,ro,coat=c,sex='f' if i%2 else 'm',res=.012,hres=.005,arms=('fold','hold','fold','hold','pocket')[i],turn=.18*math.sin(t+i),head_=dict(hat=('cap','scarf',None,'cloche','fedora')[i],mouth=.75,hair=60,hatv=60))
    kid(0,.95,0,h=1.15,coat=170,arms=('carry','up'),hd=dict(hat='cap',mouth=.8),turn=.3*math.sin(t));cam((.05,-3.2,1.6),(0,.6,1.18),36,5.6,(0,.2,1.3))
def fpaper(k,n):held('twopapers')
# ================ 9 the record
def bench(sheet=True):
    box(0,1.9,0,5.2,1.3,1.05,mat(56,.45,noise=.3,scale=3));[box(-2.1+i*1.05,1.23,.12,.86,.05,.78,74) for i in range(5)];box(0,1.85,1.05,5.4,1.5,.06,mat(80,.4,noise=.3,scale=3))
def court(k,n):
    day(1.0,120,200,.35,(-5,-3,6));room(120,64,4.4);t=k/n*TAU;bench();box(0,4.25,1.3,1.8,.12,3.0,mat(66,.5,noise=.2));o=cyl(0,4.15,3.1,.50,.06,mat(170,.4));o.rotation_euler=(math.pi/2,0,0)
    for i,x in enumerate((-1.55,0,1.55)):
        box(x,3.35,0,.95,.14,2.05,mat(44,.4),bev=.05);man(x,2.95,0,z=.10,coat=20,shirt=248,arms='hold' if i==1 else 'fold',hd=dict(hat=None,hair=(150,220,60)[i],old=1,glasses=i==1,mous=i==2,mouth=.35+.35*math.sin(t*3) if i==1 else 0),nod=(.24+.04*math.sin(t)) if i==1 else .10,turn=(0,0,0)[i])
    grp(lambda:box(0,0,0,.36,.02,.34,240),0,2.50,1.12,(-.75,0,0));g=grp(lambda:sheet_('bridge'),-.95,1.62,1.32,(.50,0,.10),.92)
    def basket():cyl(0,0,0,.30,.34,mat(150,.95,noise=.15,scale=20,bump=.5),.38,cap=True);[box(.02*i-.05,.0,.30+i*.022,.44,.34,.02,232-(i%2)*20,.2*i) for i in range(7)]
    grp(basket,1.0,1.62,1.11);kit.crowd([(-3.0,-.4),(-2.2,-.55),(2.2,-.5),(3.0,-.35),(-3.4,.5),(3.5,.5)],4,math.pi,.2,arms=('down','fold'),res=.016,hres=.0075);light('AREA',(-3.0,-1.2,4.0),(0,2.2,1.3),190,1.3);light('AREA',(2.6,-1.6,3.4),(0,2,1.2),40,1.3);cam((.0,-2.5,2.15),(0,2.2,1.55),32)
def candleb(k,n):
    old_=scenes.day,scenes.smoke;scenes.day=scenes.smoke=lambda *a,**q:None;scenes.bridge();scenes.day,scenes.smoke=old_;sky(34,120,.42);key(.55,(6,3,3),2);box(-1.5,-5.6,-1.2,16,3.4,1.15,mat(214,.95,noise=.12,scale=5,bump=.5));t=k/(n-1)
    r=random.Random(8);C_=[(-3.9+i*.44+(j%2)*.2+r.uniform(-.07,.07)-.0,-6.15+j*.42+r.uniform(-.06,.06)) for j in range(3) for i in range(11)];O=list(range(len(C_)));r.shuffle(O)
    for a,i in enumerate(O):
        x,y=C_[i];h=.16+.05*(i%3);cyl(x,y,-.05,.030,h,245);on=t*1.12*len(C_)>a
        if on:ball(x,y,h-.005,.022,mat(255,emit=70),(.8,.8,1.9));a%3==0 and light('POINT',(x,y-.05,h+.08),e=6.5,size=.04)
    for i,(x,y,ro,sx,c) in enumerate(((-.15,-4.75,-.5,'f',64),(.42,-4.55,-.6,'m',50),(-3.35,-4.75,.5,'m',58),(-3.85,-4.5,.6,'f',80))):folk(x,y,ro,z=-.05,sex=sx,coat=c,arms='fold',res=.012,hres=.005,nod=.30,head_=dict(hat='scarf' if sx=='f' else None,hair=70,scarfv=60))
    cam((-1.55,-9.6,1.25),(-1.5,0,1.05),31)
def dock(k,n):
    day(.9,120,200,.25,(-5,-3,6));room(112,64,4.4);box(0,2.2,0,2.9,2.0,.32,mat(60,.45,noise=.3));[cyl(-1.35+i*.27,1.25,.32,.035,.62,90) for i in range(11)];box(0,1.25,.92,2.95,.10,.08,96);grp(lambda:chair(0,0,0,150),0,2.25,.32,.12,1.12);box(0,1.18,.40,1.02,.03,.27,236);font('league','VARGA',0,1.155,.455,.20,20)
    soldier(-1.75,2.3,.35,arms='down',fine=True);soldier(1.75,2.3,-.35,arms='down',fine=True);light('SPOT',(-1.6,-.8,4.2),(0,2.25,.7),900,.25,spot=.42);light('AREA',(2.4,-2,3.2),(0,2,1),34,1.4);cam((.0,-2.5,1.62),(0,2.2,1.02),35)
def frecord(k,n):
    night(.10);box(0,0,-.05,3,3,.05,mat(56,.45,noise=.3,scale=3));grp(lambda:sheet_('bridge'),0,0,.004);light('AREA',(-.7,1.2,1.7),(0,.1,0),30,.6);light('AREA',(.9,-.4,1.5),(0,.1,0),7,.6);over(2.6)
# ================ 10 the grey paper
def lib():
    night(.10);box(0,0,-.1,16,16,.1,mat(52,.5,noise=.2));r=random.Random(4)
    for x in range(-3,4):
        box(x*1.5,4.3,0,1.48,.5,3.4,60)
        for z in range(5):
            box(x*1.5,4.02,.12+z*.62,1.40,.03,.56,20);q=-.66
            while q<.62:w=r.uniform(.05,.11);h=r.uniform(.36,.50);box(x*1.5+q+w/2,3.98,.13+z*.62,w*.92,.12,h,r.choice((70,96,130,160,50,110)));q+=w
    table(0,.9,2.8,1.15,v=78)
def vol(x,y,z,rot,open_=True):
    def f():
        C_=mat(46,.6);box(0,0,0,1.02,.70,.03,C_)
        for q in(-1,1):box(q*.245,0,.03,.47,.64,.045 if q<0 else .06,mat(226,.95))
        [box(.245,.20-.0*i,.092,.36,.05,.002,40) for i in(0,)]
    return grp(f,x,y,z,rot)
def elder(nod=.2):man(-.62,-.32,math.pi-.22,z=-.38,coat=88,shirt=220,arms='fold',hd=dict(hat=None,hair=222,old=1),nod=nod);chair(-.62,-.42,math.pi-.22,50)
def student(t,nod,mouth,look=0):woman(.42,2.02,.10,z=-.36,h=1.7,coat=170,arms=('fold','down') if mouth else 'fold',hd=dict(hat=None,hair=34,hs='bob',mouth=mouth),nod=nod,turn=-.22+look)
def liblight():cyl(.95,1.15,.78,.10,.03,60);rod((.95,1.15,.78),(.95,1.15,1.22),.012,150);cyl(.95,1.15,1.16,.21,.15,mat(225,emit=1.6),.08);light('POINT',(.95,1.12,1.10),e=26,size=.10);light('AREA',(-1.4,1.0,3.0),(.2,1.4,.8),70,1.2);light('AREA',(-1.5,-2.4,2.6),(-.5,0,1),20,1.2);cam((-1.05,-2.15,1.68),(.12,1.35,1.02),35,4,(.3,1.9,1.2))
def asks(k,n):t=k/n*TAU;lib();vol(.05,1.0,.78,math.pi-.12);elder(.12+.02*math.sin(t));student(t,.05+.03*math.sin(t*2),.3+.3*math.sin(t*3));liblight()
def waits(k,n):t=k/n*TAU;lib();vol(.05,1.0,.78,math.pi-.12);elder(.34+.015*math.sin(t));student(t,.08,0,.03*math.sin(t));liblight()
def leaf(k,n):
    dusk(.9,.35,(-3,-3,5));box(0,0,-.05,5,4,.05,mat(74,.45,noise=.3,scale=3));t=k/n;w,h=.60,.82
    def printed(ret=False):
        frak('The Morning Line',w*.5,h*.40,.004,.080,24,True);box(w*.5,h*.365,.003,w*.88,.003,.0008,60);box(w*.5,h*.358,.003,w*.88,.003,.0008,60)
    box(0,0,0,2*w+.06,h+.06,.02,mat(40,.6));box(-w/2,0,.02,w,h,.035,mat(232,.95,noise=.08,scale=5));box(w/2,0,.02,w,h,.045,mat(236,.95,noise=.08,scale=5));photo_('pagehead',w/2,0,w,h,.0665);[box(q*(w+.004*i),0,.022+i*.008,.004,h,.004,150) for q in(-1,1) for i in range(4)]
    # two pages turn, one after the other
    u=(t*2)%1;e=ease((u-.18)/.64);a=e*math.pi;N=14;V=[];F=[];x=z=0;P=[(0,0)]
    for i in range(N):b=a+(.9*math.sin(a))*(.5-i/N)*-1.0;x+=math.cos(b)*w/N;z+=math.sin(b)*w/N;P.append((x,max(z,0)))
    for px,pz in P:V+=[(px,-h/2,.068+pz),(px,h/2,.068+pz)]
    m_=bpy.data.materials.new('pg');m_.use_nodes=True;nt=m_.node_tree;b_=nt.nodes.get('Principled BSDF');im_=nt.nodes.new('ShaderNodeTexImage');im_.image=bpy.data.images.load('/home/claude/shoot/p/pagehead.png');mx_=nt.nodes.new('ShaderNodeMix');mx_.data_type='RGBA';ge=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(ge.outputs['Backfacing'],mx_.inputs[0]);nt.links.new(im_.outputs[0],mx_.inputs[6]);mx_.inputs[7].default_value=(.80,.80,.80,1);nt.links.new(mx_.outputs[2],b_.inputs['Base Color']);b_.inputs['Roughness'].default_value=1
    me=pyd(V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N)],True);uv=me.uv_layers.new()
    for i in range(N):
        for j,(a_,b2) in enumerate(((i,0),(i+1,0),(i+1,1),(i,1))):uv.data[i*4+j].uv=(a_/N,b2)
    ob(me,m=m_)
    H=mat(188,.75,noise=.06,scale=9,bump=.05);SL=mat(92,.95)
    def hand(x,y,z,s):
        rod((x+s*.62,y-.62,z+.20),(x+s*.13,y-.16,z+.055),.075,SL,16);rod((x+s*.17,y-.20,z+.065),(x+s*.12,y-.145,z+.052),.055,225,16);ball(x+s*.05,y-.06,z+.045,.058,H,(1.05,1.15,.62))
        for i in range(4):rod((x+s*(.07-.032*i),y-.03,z+.045),(x+s*(.075-.038*i),y+.085+.018*(1.5-abs(i-1.5)),z+.018),.0145,H,10);ball(x+s*(.075-.038*i),y+.085+.018*(1.5-abs(i-1.5)),z+.018,.0145,H)
        rod((x+s*.01,y-.06,z+.04),(x-s*.05,y+.01,z+.018),.016,H,10)
    hand(-.50,-.30,.06,-1);ex,ez=P[-1];hx=ex*.97 if .05<e<.75 else (.56 if e<=.05 else lerp(-.40,.56,ease((u-.72)/.28)));hz=(ez if .05<e<.75 else (.0 if e<=.05 else .30*math.sin(ease((u-.72)/.28)*math.pi)));hand(hx+.02,-.24,.08+hz*.9,1)
    light('AREA',(-1.2,1.1,1.8),(0,0,0),40,.7);cam((0,-.62,1.72),(0,-.02,.04),36)
def fgrey(k,n):
    dusk(.9,.35,(-3,-3,5));box(0,0,-.05,3,3,.05,mat(74,.45,noise=.3,scale=3));w,h=.66,.88;box(0,0,0,w,h,.004,mat(226,.95,noise=.10,scale=6));frak('The Morning Line',0,.345,.006,.0985,30,True);[box(0,y,.004,.62,.003,.0008,60) for y in(.318,.312)];light('AREA',(-.8,1.1,1.8),(0,.1,0),26,.6);over(2.6)
# ================ 11 the cellar press
def cwall():
    B=mat(78,.95,noise=.3,scale=4,bump=.7);box(-3.2,3,0,4.6,.4,4,B);box(3.2,3,0,4.6,.4,4,B);box(0,3,0,1.9,.4,1.75,B);box(0,3,2.55,1.9,.4,1.5,B);[box(-5+ (i%2)*.3+j*.62,2.79,i*.24,.60,.02,.008,40) for i in range(16) for j in range(17) if not(-1.2<-5+(i%2)*.3+j*.62<1.2 and 1.6<i*.24<2.6)]
def grate(k,n):
    sky(14,30,.12);cwall();[cyl(-.76+i*.253,2.86,1.72,.020,.86,30,n=10) for i in range(7)];box(0,2.76,1.70,2.0,.16,.06,130)
    box(0,8,1.72,12,9.6,.03,mat(190,.95));box(0,9,1.7,16,.2,5,mat(120,.9));light('SPOT',(-1.6,8.4,4.2),(0,3.4,2.0),2600,.15,spot=.8);light('AREA',(0,7.5,3.6),(0,3,1.8),260,1.5);t=k/n
    def f():
        for m_ in range(3):
            X=((t+m_/3)%1)*4.8-2.4;ph=t*TAU*2+m_
            for q in(-1,1):
                g=grp(lambda:(boot(0,0,0),rod((0,.12,.55),(0,.14,1.4),.098,24,16)),X+.26*math.sin(ph+(0 if q<0 else math.pi)),3.75+q*.10+m_*.12,1.76+.06*max(0,math.cos(ph+(0 if q<0 else math.pi))),math.pi/2,1.28)
    f();table(-.2,1.7,2.4,.8,v=60);cyl(-.75,1.6,.78,.045,.15,225);ball(-.75,1.6,.97,.022,mat(255,emit=70),(.8,.8,1.9));light('POINT',(-.75,1.55,1.02),e=9,size=.04);man(.75,1.0,math.pi-.3,z=-.1,coat=70,hd=dict(hat='cap',hair=190,old=1),nod=-.30,arms='down');cam((-.35,-1.3,1.10),(.02,3,1.72),41)
def hpress(lift=0,z=0):
    box(0,.4,.78,.9,.7,.12,40);[box(q*.38,.45,.9,.10,.16,.95,46) for q in(-1,1)];box(0,.45,1.82,.95,.2,.14,46);cyl(0,.45,1.25+lift,.05,.6-lift,120);box(0,.42,1.10+lift,.62,.5,.08,60)
def cset():
    night(.05);box(0,3.0,0,12,.3,4,mat(74,.95,noise=.3,scale=4,bump=.7));box(0,0,-.1,10,10,.1,mat(50,.8,noise=.3));[box(q*2.6,2.2,0,.7,.9,3.2,mat(84,.95,noise=.25,bump=.6)) for q in(-1,1)];table(0,.4,1.9,1.0);[box(-1.9,1.9,i*.055,.62,.46,.05,215-(i%2)*18,.05*(i%4)) for i in range(11)]
    for x,y,z in((-.72,.05,.78),(1.75,1.6,.95)):cyl(x,y,z,.04,.15,mat(225,.4));ball(x,y,z+.20,.022,mat(255,emit=70),(.8,.8,1.9));light('POINT',(x,y-.12,z+.27),e=15,size=.05)
    box(1.75,1.6,0,.5,.5,.95,50);light('AREA',(-1.6,-1.9,2.8),(0,.4,1.3),22,.6)
def bolt(k,n):
    cset();t=k/n*TAU;q=.30*math.sin(t);hpress(.12);rod((.38,.32,1.62),(.38+.36*math.cos(q),.24,1.62+.36*math.sin(q)),.018,170);cyl(.38,.30,1.60,.035,.05,190,n=6);man(.95,.18,-1.15,coat=96,trous=60,arms=(((.02,-.18,.10+.10*math.sin(t)),(-.02,-.42,.22+.22*math.sin(q))),'fold'),apron=170,hd=dict(hat='cap',mous=1,old=1,hair=190),nod=.12,turn=.1)
    woman(-1.05,.75,.75,coat=60,arms='hold',hd=dict(hat=None,hair=26,hs='bob'),nod=.2+.03*math.sin(t));cyl(-.92,.42,1.10,.03,.10,225);ball(-.92,.42,1.24,.020,mat(255,emit=70),(.8,.8,1.9));light('POINT',(-.92,.32,1.30),e=10,size=.04);cam((.05,-2.35,1.52),(.02,.5,1.26),38,3.4,(.3,.3,1.35))
def pull(k,n):
    cset();t=k/(n-1);dn=ease(t/.22)-ease((t-.34)/.16);hpress(.16-.21*dn);a=.5-1.1*dn;rod((0,.36,1.62),(.72*math.cos(a),.36-.72*abs(math.sin(a))-.05,1.66),.022,150);ball(.72*math.cos(a),.31-.72*abs(math.sin(a)),1.66,.045,60)
    e=ease((t-.52)/.36);X,Y,Z=lerp(0,-.10,e),lerp(.30,-.55,e),lerp(.915,1.12,e);grp(lambda:sheet_('handpress'),X,Y,Z,(e*1.18,0,-.16),.60)
    H=mat(196,.6)
    if t>.46:
        for q in(-1,1):rod((X+q*.235,Y-.02,Z-.10*e),(X+q*.165,Y-.035,Z-.06*e),.020,H,12);rod((X+q*.52,Y-.42,Z-.34),(X+q*.24,Y-.04,Z-.12*e),.050,mat(70,.95),14)
    man(1.00,.42,-1.2,coat=96,arms=('up','fold') if t<.5 else 'fold',apron=170,hd=dict(hat='cap',mous=1,old=1,hair=190,mouth=.4*e),nod=.18);cam((.0,-2.0,1.60),(0,.25,1.20),38)
def slip(k,n):
    t=k/(n-1);hall(0);g=1-ease((t-.62)/.38);feet(-.02,lerp(1.9,.26,g),(1-g)*TAU*1.2,1 if 0<g<1 else 0);e=ease((t-.08)/.46);grp(lambda:sheet_('handpress'),lerp(.10,-.02,e),lerp(.72,-.78,e),.004,.10-.03*e,.80);light('AREA',(-1.4,-2.2,1.8),(0,-.7,0),12,.7);cam((.02,-2.35,.62),(.0,-.25,.10),46)
def fcellar(k,n):
    night(.10);box(0,0,-.02,4,4,.02,mat(60,.3,noise=.25,scale=2));[box(-2+i*.5+.08,0,.0005,.008,4,.0006,10) for i in range(9)];[box(0,-2+i*.5+.12,.0005,4,.008,.0006,10) for i in range(9)];grp(lambda:sheet_('handpress'),0,0,.004);light('AREA',(.2,1.9,.9),(0,.3,0),30,.6);light('AREA',(-.7,.4,1.7),(0,.1,0),14,.7);over(2.6)
# ================ Forward: the other story
from reel import vflag
SKIN=196
def HD(x,y,z,s=1,skin=SKIN,sl=30,cuff=235,a=0,r=1,z2=.20):
    """an open hand from the side s, seen from above"""
    H=mat(skin,.7,noise=.05,scale=9);ca,sa=math.cos(a),math.sin(a);P=lambda u,v,w:(x+(u*ca-v*sa)*r,y+(u*sa+v*ca)*r,z+w*r)
    rod(P(s*.62,-.62,z2),P(s*.13,-.16,.055),.075*r,mat(sl,.95),16);cuff and rod(P(s*.17,-.20,.065),P(s*.12,-.145,.052),.055*r,cuff,16);ball(*P(s*.05,-.06,.045),.058*r,H,(1.05,1.15,.62))
    for i in range(4):q=.018*(1.5-abs(i-1.5));rod(P(s*(.07-.032*i),-.03,.045),P(s*(.075-.038*i),.085+q,.018),.0145*r,H,10);ball(*P(s*(.075-.038*i),.085+q,.018),.0145*r,H)
    rod(P(s*.01,-.06,.04),P(-s*.05,.01,.018),.016*r,H,10)
def FI(x,y,z,s=1,skin=SKIN,sl=30,a=0,r=1,cuff=235):
    """a hand closed on something at x, y, z"""
    H=mat(skin,.7,noise=.05,scale=9);ca,sa=math.cos(a),math.sin(a);P=lambda u,v,w:(x+(u*ca-v*sa)*r,y+(u*sa+v*ca)*r,z+w*r)
    for i in range(4):rod(P(s*.055,-.045+.026*i,.03-.004*i),P(-s*.035,-.040+.024*i,.004),.0150*r,H,10);ball(*P(-s*.035,-.040+.024*i,.004),.0150*r,H)
    rod(P(s*.03,-.08,.02),P(-s*.03,-.055,.0),.018*r,H,10);ball(*P(s*.075,-.012,.035),.050*r,H,(1.1,1.1,.75));cuff and rod(P(s*.15,-.06,.055),P(s*.11,-.035,.045),.052*r,cuff,16);rod(P(s*.62,-.36,.22),P(s*.13,-.045,.05),.074*r,mat(sl,.95),16)
def fsheet(img):
    w,h=.66,.88;box(0,0,0,w,h,.004,mat(240,.95,noise=.05,scale=9));B=lambda x,y,l,t,v:box(x,y,.004,l,t,.0008,v);B(0,.108,.60,.002,120)
    photo_(img,-.155,-.010,.29,.200)
    for i in range(12):B(.155,.092-i*.0175,.28-(.07 if i%6==5 else 0),.0068,105)
    for q in(-1,1):[B(q*.155,-.135-i*.0175,.28,.0068,105) for i in range(16)]
def fheld(img):
    night(.12);box(0,0,-.6,4,4,.05,mat(26,.8));grp(lambda:fsheet(img),0,0,0);H=mat(190,.6,noise=.1)
    for q in(-1,1):rod((q*.335,-.02,-.02),(q*.268,.03,.016),.020,H,14);ball(q*.268,.03,.016,.020,H);rod((q*.46,-.13,-.06),(q*.33,-.02,-.03),.045,mat(34,.9),16)
    light('AREA',(-.7,1.2,1.7),(0,.1,0),26,.6);light('AREA',(.9,-.4,1.5),(0,.1,0),7,.6);over()
def fyes(k,n):fheld('queuevote')
def fmis(k,n):fheld('counting')
def ftwo(k,n):fheld('handshake')
def fbarge(k,n):fheld('ship')
def ferr(k,n):fheld('papers')
def ffarm(k,n):fheld('fence')
def fmer(k,n):
    night(.10);box(0,0,-.05,3,3,.05,mat(24,.8));grp(lambda:fsheet('candle'),0,0,.004);light('AREA',(-.7,1.2,1.7),(0,.1,0),26,.6);light('AREA',(.9,-.4,1.5),(0,.1,0),7,.6);over(2.6)
def fwp(x,y,z,rot=0,w=.42,tilt=None,flat=True):
    h=w*4/3
    def f():box(0,0,-.004,w,h,.004,mat(228,.95));photo_('fwpage',0,0,w,h,.001)
    return grp(f,x,y,z,(tilt or 0,0,rot))
# ---- 12 yes
def hall_(k,n):
    day(1.2,120,205,.45,(-6,-4,6));room(140,84,5.0);t=k/n*TAU
    for i,x in enumerate((-2.1,0,2.1)):
        table(x,1.6,1.9,.9,v=70);box(x-.55,1.65,.78,.42,.42,.52,mat(60,.4),bev=.02);box(x-.55,1.65,1.302,.22,.03,.006,8);q=.5+.5*math.sin(t+i*1.4);h=(9,15,12)[i]
        [box(x+.38+.004*(j%3),1.62,.78+j*.018,.30,.36,.016,(238,222)[j%2],.03*(j%4)) for j in range(h)]
        X=lerp(x-.05,x+.30,q);Z=lerp(1.40,1.10,q);box(X,1.52,Z,.22,.012,.30,242);e=X;rod((e-.06,1.505,Z+.13),(e-.02,1.505,Z+.08),.013,20);rod((e-.02,1.505,Z+.08),(e+.07,1.505,Z+.22),.013,20)
        man(x,2.35,0,z=.05,coat=(44,60,36)[i],arms=(((.05,-.16,-.12),(X-x+.13,-.72,Z-1.36)),'fold'),hd=dict(hat=(None,'officer',None)[i],hair=(40,60,190)[i],mous=i!=1,glasses=i==0,mouth=.4*q),nod=.15)
    for i in(0,1,2):vflag(-2.6+i*2.6,4.3,4.7,1.3,2.9,t+i)
    [man(-2.6+i*.95,-.1-.1*(i%2),math.pi,coat=(70,110,50,90,130,60)[i],sex='m',fine=False,hd=dict(hat=('cap','fedora','cap','bowler','cap','fedora')[i])) for i in range(6)];light('AREA',(-3.2,-1.4,4.2),(0,2,1),190,1.4);cam((.25,-2.9,2.35),(0,2.0,1.65),29)
def bigdesk(k,n):
    t=k/(n-1);g=1-ease(t);sky(20,60,.12+.2*g);room(96,60,5.4,True,16);[box(x,4.05,1.2,1.5,.06,3.2,mat(lerp(34,236,g),emit=.9*g)) for x in(-3.0,3.0)];[box(x+q*.5,3.98,1.2,.05,.05,3.2,180) for x in(-3.0,3.0) for q in(-1,0,1)];[box(x,3.98,z,1.6,.05,.06,180) for x in(-3.0,3.0) for z in(1.2,2.3,3.4,4.4)];vflag(0,3.9,5.0,1.7,3.4,1)
    box(0,1.55,0,5.6,1.7,.80,mat(48,.35,noise=.3,scale=3));box(0,1.55,.80,5.9,1.9,.07,mat(62,.25,noise=.3,scale=3));sheetp(-.0,1.0,.875,.34,.46,244,.04,.01,11,0,2);lampdesk(1.0,1.5,.87);light('POINT',(1.0,1.45,1.19),(0,0,0),lerp(26,5,g),.08);tele(-1.5,1.4,.87,0,0);[box(-2.3,1.5,.87+i*.03,.40,.52,.028,(210,190)[i%2],.05*(i%3)) for i in range(8)]
    grp(lambda:(bigchair(),seated_()),0,.12,0,math.pi);[light('AREA',(x,3.6,3.4),(x*.2,0,.8),150*g+.5,1.6) for x in(-3.0,3.0)];light('AREA',(-2.6,-3.0,3.2),(0,.5,1),10+14*g,1.2);cam((-1.35,-3.9,2.35),(.12,1.5,1.35),30)
def seated_(coat=60,hair=44,nod=.28):
    man(0,.04,0,z=-.40,coat=coat,arms='fold',hd=dict(hat=None,hair=hair),nod=nod)
def approve(k,n):
    night(.10);box(0,0,-.1,6,4,.1,mat(60,.35,noise=.35,scale=3));t=k/(n-1);sl=ease(t/.16);sheetp(-.10,.02+(1-sl)*.9,.002,.50,.68,240,.05,.008,14,0,2)
    # it comes down, stops, goes up again; and then it comes down
    H_=np.interp(t,[0,.16,.34,.48,.60,.72,.78,.86,1],[.62,.60,.16,.15,.30,.29,.0,.0,.50]);hit=t>=.775;z=.03+H_;x,y=-.04+.05*(z>.2)*min(1,(z-.2)*3),-.10
    def mark():
        m=mat(40,.9);box(0,0,0,.330,.012,.002,m);box(0,.105,0,.330,.012,.002,m);[box(q*.160,.052,0,.012,.105,.002,m) for q in(-1,1)];rod((-.13,.018,.001),(.13,.088,.001),.005,m,8);rod((-.13,.088,.001),(.13,.018,.001),.005,m,8)
    if hit:grp(mark,-.04,-.15,.021,-.12)
    box(x,y,z,.36,.14,.035,mat(20,.4),-.12);cyl(x,y,z+.035,.045,.05,mat(90,.3,noise=.3),.028);cyl(x,y,z+.085,.026,.11,mat(90,.3,noise=.3),.040);FI(x+.015,y-.0,z+.15,1,sl=26);HD(-.46,-.22,.0,-1,sl=26)
    lampdesk(-.80,.62,0);light('AREA',(-1.0,.9,1.5),(0,0,0),34,.5);light('AREA',(1.4,-1.2,1.6),(0,0,0),10,1.);cam((.06,-1.12,1.18),(.04,.0,.05),38,6,(-.1,0,.05))
# ---- 13 six in ten
def type_(k,n):
    night(.08);t=k/(n-1);box(0,0,-.1,6,4,.1,mat(70,.35,.3,noise=.3,scale=3));M_=mat(150,.30,.7,noise=.12,scale=12);r=random.Random(5)
    for a,b,w,h in((0,.46,1.56,.05),(0,-.46,1.56,.05),(-.76,0,.05,.92),(.76,0,.05,.92)):box(a,b,0,w,h,.10,mat(60,.3,.6))
    def line(x,y,z,seed,n_=22,big=1):
        q=random.Random(seed);X=-.68
        while X<.66:
            w=q.uniform(.035,.060)*big
            if q.random()>.16:box(x+X+w/2,y,z,w*.90,.085*big,.085,M_);box(x+X+w/2,y,z+.085,w*.50,.050*big,.006,30);q.random()>.4 and box(x+X+w/2+.004,y,z+.0855,w*.20,.028*big,.0062,200)
            X+=w
    [line(0,y,0,i+1) for i,y in enumerate((.36,.26,-.20,-.30,-.40))]
    out=ease((t-.06)/.26);inn=ease((t-.44)/.30);y0=.03
    if out<1:line(-1.75*out,y0+.0,.22*math.sin(min(1,out*2)*math.pi/2),11,big=1.5)
    if inn>0:line(1.75*(1-inn),y0,.22*math.sin(min(1,(1-inn)*2)*math.pi/2),29,big=1.5)
    if t<.40:X=-.70-1.75*out;z=.22*math.sin(min(1,out*2)*math.pi/2);FI(X-.02,y0,z+.09,-1,185,70);
    if t<.40:X=.70-1.75*out;FI(X+.04,y0,z+.09,1,185,70)
    if t>=.40:
        b=ease((t-.80)/.18);X=1.75*(1-inn);z=.22*math.sin(min(1,(1-inn)*2)*math.pi/2)
        if b<.999:FI(X+.72+b*.8,y0-b*.3,z+.09+b*.2,1,185,70);FI(X-.72-b*.8,y0-b*.3,z+.09+b*.2,-1,185,70)
    lampdesk(-1.15,.72,0);light('AREA',(-1.1,1.0,1.5),(0,0,0),40,.4);light('AREA',(1.6,-1.0,1.4),(0,0,0),14,.7);cam((.0,-1.05,1.30),(0,.0,.04),35)
def brick(y=0,v=120):
    box(0,y+.1,-2,14,.2,9,mat(v*.55,.95));r=random.Random(2);[box(-4+(i%2)*.16+j*.33,y,-1.4+i*.125,.315,.03,.112,mat(v+r.choice((-16,-6,4,14)),.95,noise=.15,scale=6)) for i in range(36) for j in range(26)]
def wallp(k,n):
    day(2.4,130,215,.7,(-4,-6,5));brick()
    def f():box(0,0,0,.66,.012,.88,mat(240,.95,noise=.05,scale=6));[box(q*.155,-.008,.40-i*.0175,.28,.003,.0068,105) for q in(-1,1) for i in range(20)]
    grp(f,0,-.03,0);[grp(lambda:(box(0,0,0,.66,.01,.88,mat(232,.95)),box(0,-.007,.72,.62,.003,.13,60),[box(q*.155,-.007,.62-i*.03,.28,.003,.010,110) for q in(-1,1) for i in range(18)]),x,-.025,z,(0,a,0)) for x,z,a in((-.80,.06,.05),(.82,-.05,-.06))]
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=.80;o=bpy.data.objects.new('c',c);C.scene.collection.objects.link(o);o.location=(0,-3,.615);o.rotation_euler=(math.pi/2,0,0);C.scene.camera=o
def gate():
    day(2.6,130,215,.75,(-6,-6,6));ground(176,snow=True);box(0,8,0,40,2,12,mat(178,.95,noise=.06,scale=2));[cyl(x,6.4,0,.42,7,214) for x in(-6,-3.2,3.2,6)];box(0,6.95,0,3.2,.2,4.6,24);[box(q*1.75,6.8,0,.35,.4,4.8,214) for q in(-1,1)];box(0,6.4,0,15,2.4,.35,200);[vflag(q*4.6,6.8,7.2,1.3,4.0,q) for q in(-1,1)]
    [box(q*3.0,2.6,0,.5,.5,1.9,196) for q in(-1,1)];[ball(q*3.0,2.6,2.05,.24,210) for q in(-1,1)]
def helmet(x,y,z,rot=0):
    o=ball(x,y,z,1,mat(70,.5),(.155,.175,.13));cyl(x,y,z-.02,.20,.02,60,.165)
def bare(x,y,rot,k_=0,arms='down',nod=.0,turn=0,lean=0,z=0):return man(x,y,rot,z=z,coat=92,belt=True,lapel=False,arms=arms,step=k_,hd=dict(hat=None,hair=50,skin_=205),nod=nod,turn=turn,lean=lean)
def guard_(k,n):
    gate();t=k/(n-1);fwp(-1.72,2.36,1.62,0,.62,math.pi/2);box(-1.72,2.6,0,.12,.12,2.3,90);box(-1.72,2.48,1.05,.86,.04,1.1,110)
    [soldier(x,4.8,0,fine=True) for x in(-1.0,1.0)]
    # he reads. he takes it off. he goes home
    if t<.40:soldier(-.72,1.55,math.pi-.95+.0,gun=True,nod=.10+.05*math.sin(t*20),turn=.05*math.sin(t*14),arms='down')
    else:
        u=ease((t-.40)/.20);w=max(0,(t-.64)/.36);ro=lerp(math.pi-.95,.35,ease((t-.52)/.18));x,y=-.72+.9*w,1.55-3.4*w;A=(((.10,-.02,.30),(.05,-.02,.52)),'down') if u<.45 else 'down'
        bare(x,y,ro,math.sin(w*TAU*1.6)*(w>0),A,.06);helmet(lerp(-.72,-.30,u),lerp(1.50,1.35,u),lerp(1.90,.12,u*u)) if u<1 else helmet(-.30,1.35,.12)
        rod((-1.55,2.38,.05),(-1.66,2.40,1.45),.022,40)
    cam((.55,-3.4,1.65),(-.35,2.0,1.45),34)
def leave(k,n):
    gate();t=k/(n-1)
    for i,(x0,y0,d) in enumerate(((-1.6,5.2,.0),(.0,5.6,.10),(1.5,5.1,.2),(-.8,6.6,.32),(.9,6.8,.40))):
        u=max(0,t-d);x=x0+(-1.3,.5,1.6,-.6,1.0)[i]*u*1.2;y=y0-6.4*u;p=u*TAU*3.2+i;bare(x,y,(-.2,.1,.25,-.1,.15)[i],1.0*math.sin(p) if u>0 else 0,('down','pocket')[i%2],.04,z=.35*(y>5.2)+.02*abs(math.sin(p)))
    [helmet(x,y,.12) for x,y in((-1.9,4.6),(-1.45,4.4),(1.7,4.5),(-.2,4.75),(.35,4.5),(2.1,4.8))];[rod((-2.6+i*.12,2.38,.05),(-2.68+i*.10,2.42,1.45),.022,40) for i in range(5)];cam((-.4,-3.9,1.55),(.1,3.0,1.45),32)
# ---- 14 two mastheads
def stairs(k,n):
    night(.06);t=k/(n-1);B=mat(80,.95,noise=.3,scale=4,bump=.7);box(0,5.2,0,12,.4,6,B);box(-2.6,2,0,.4,8,5,B);box(0,0,-.1,10,10,.1,mat(52,.85,noise=.3))
    [box(.6,4.9-i*.34,0,1.7,.36,1.9-i*.21,mat(112,.9,noise=.2)) for i in range(9)];box(1.62,3.4,0,.3,3.6,4.6,B);box(.6,5.05,1.9,1.7,.2,2.5,mat(180,emit=.12))
    w=ease(t*1.05);i=w*8.6;y=4.85-i*.34;z=max(0,1.9-math.floor(i+.35)*.21) if i<8.8 else 0;p=t*TAU*4
    x=.62;man(x,y-.12,-.12,z=z,coat=54,step=.7*math.sin(p)*(t<.95),arms=('down',((.06,-.12,-.08),(.02,-.34,.02))),hd=dict(hat='fedora',hatv=38,skin_=60),nod=.32);lx,ly,lz=x+.20,y-.52,z+1.32;cyl(lx,ly,lz,.05,.13,mat(255,emit=8));cyl(lx,ly,lz+.13,.065,.03,60);cyl(lx,ly,lz-.03,.065,.03,60);light('POINT',(lx,ly-.10,lz+.05),e=48,size=.06)
    # the other one: from behind, sleeves rolled up
    man(-.75,1.05,math.pi-.45,coat=196,trous=50,arms='down',apron=90,hd=dict(hat=None,hair=70),nod=-.08);table(-1.75,2.2,.9,1.5);[box(-1.75,2.1,.78+i*.035,.42,.56,.032,(230,212)[i%2],.05*(i%3)) for i in range(9)];cyl(-1.55,2.75,.78,.04,.14,225);ball(-1.55,2.75,.97,.022,mat(255,emit=70),(.8,.8,1.9));light('POINT',(-1.55,2.65,1.03),e=11,size=.05);light('AREA',(-1.8,-2.4,2.6),(-.4,2,1),16,1);cam((-1.35,-1.75,1.55),(.18,3.0,1.28),33)
def shake(k,n):
    night(.10);t=k/n*TAU;q=.018*math.sin(t*2);r=random.Random(3);box(0,1.3,-1,6,.2,4,mat(70,.95,noise=.3,scale=4,bump=.5))
    for s,sl,cuff in((-1,30,235),(1,205,0)):
        H=mat(192,.7,noise=.06,scale=9);S_=mat(sl,.95);rod((s*.95,.05,-.16+q),(s*.24,.0,.0+q),.085,S_,20);cuff and rod((s*.27,.0,.0+q),(s*.21,.0,.005+q),.070,cuff,18);rod((s*.24,0,q),(s*.10,0,.012+q),.044,H,16);ball(s*.07,s*.012,.012+q,.060,H,(1.15,.62,1))
        for i in range(4):y=-s*.052;z=.050-.028*i+q;rod((s*.03,y*.9,z),(-s*.075,y*1.05,z-.004),.0165,H,12);ball(-s*.075,y*1.05,z-.004,.0165,H)
        rod((s*.05,-s*.02,.065+q),(-s*.02,-s*.012,.082+q),.0175,H,12);ball(-s*.02,-s*.012,.082+q,.0175,H);[ball(s*(.07+r.uniform(-.05,.05)),-.058,.01+r.uniform(-.04,.05)+q,.008,40,(1,.4,1)) for _ in range(7)]
    light('AREA',(-.8,-1.2,1.1),(0,0,0),20,.5);light('AREA',(.9,-.6,.9),(0,0,0),9,.4);cyl(.62,.75,-.40,.05,.18,225);ball(.62,.75,-.15,.028,mat(255,emit=60),(.8,.8,1.9));light('POINT',(.62,.65,-.08),e=8,size=.05);cam((0,-1.35,.16),(0,0,.0),46,4,(0,0,0))
# ---- 15 the barge
def hq_(x=0,y=0,s=1,sign=True,win=True):
    """the house of Forward: five floors, a sign on the roof that is as wide as the street"""
    def f():
        box(0,0,0,9.6,5,11.2,mat(66,.95,noise=.10,scale=2));box(0,-2.55,10.9,10.0,.3,.4,104);[box(q*4.4,-2.55,0,.5,.2,11,86) for q in(-1,0,1)]
        for i in range(8):
            for j in range(4):
                X=-3.85+i*1.1;Z=1.9+j*2.25;lit=win and i==5 and j==3;box(X,-2.52,Z,.72,.08,1.35,mat(255,emit=5.5) if lit else mat(14,.15))
                if lit:box(X,-2.58,Z,.05,.04,1.35,60);box(X,-2.58,Z+.7,.72,.04,.05,60)
        box(0,-2.6,0,1.6,.1,1.5,20)
        if sign:[rod((q*3.4,-1.2,11.2),(q*3.4,-1.6,11.9),.08,60) for q in(-1,-.33,.33,1)];[rod((q*3.4,.6,11.2),(q*3.4,-1.4,13.4),.06,50) for q in(-1,1)];box(0,-1.6,11.75,8.9,.25,2.15,mat(120,emit=.35))
    return grp(f,x,y,0,0,s)
def hqs(k,n):
    sky(16,46,.18);ground(120,snow=True);hq_();house(-9.6,.6,8,5,3,96,seed=3,lit=0,snow=True);house(9.6,.8,8,5,3,84,seed=5,lit=0,snow=True);lamp(-5.6,-4.4,True);lamp(5.6,-4.4,True);key(.35,(-5,-6,8),2);[light('SPOT',(q*3.0,-4.6,9.6),(q*2.0,-1.7,12.7),700,.2,spot=1.1) for q in(-1,1)]
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=18.0;o=bpy.data.objects.new('c',c);C.scene.collection.objects.link(o);o.location=(0,-30,7.4);o.rotation_euler=(math.pi/2,0,0);C.scene.camera=o
def water(v=40):quad([(-80,-30,0),(80,-30,0),(80,120,0),(-80,120,0)],mat(v,.10,bump=.35,scale=.9))
def lene(x,y,rot,z=0,**k):return woman(x,y,rot,z=z,coat=140,hd=dict(hat='scarf',scarfv=224,skin_=210),**k)
def barge_(k,n):
    t=k/(n-1);sky(30,78,.32);water();D=ease(t)*26
    def town():
        hq_(3.0,30,1.0);[house(-20+i*7.2+(12 if i>2 else 0),31+(i%2),7,6,(2,3,2,3,2,3)[i],70,seed=i,lit=0) for i in range(6)];box(0,27,-.6,80,1.4,1.3,90);light('POINT',(4.7,26.0,10.0),e=500,size=.4)
    grp(town,0,D,0);fog(.014+.014*t,130,110,38)
    b=.03*math.sin(t*TAU*1.5);box(0,-.4,.0,7.5,3.6,.55+b,mat(46,.8,noise=.2));box(0,1.35,.5+b,7.5,.12,.32,64);rod((-1.9,1.1,.5),(-1.9,1.1,2.2),.03,60);cyl(-1.9,1.1,2.05,.07,.16,mat(255,emit=5))
    man(.28,.45,math.pi,z=.08+b,coat=46,arms='fold',hd=dict(hat='fedora',hatv=34));lene(-.12,.42,math.pi,z=.08+b,arms='fold',tilt=.0,lean=0,nod=0) if False else folk(-.10,.42,math.pi-.10,z=.08+b,sex='f',h=1.62,res=.011,hres=.0042,coat=140,arms='fold',tilt=.42,nod=.05,head_=dict(hat='scarf',scarfv=224,skin_=210));box(-.95,.35,.55+b,.60,.24,.42,mat(110,.7),bev=.02);light('AREA',(-2.2,-1.8,3.4),(0,.5,1.3),24,1);cam((.12,-2.6,1.82),(.42,5,2.55),35)
def river(k,n):
    t=k/n;sky(150,205,.8);water(110);fog(.022,185,90,20);b=.05*math.sin(t*TAU)
    def f():
        prism([(-5.6,.75),(-5.0,-.2),(4.6,-.2),(5.6,.9)],-1.1,1.1,34);box(-3.6,0,.7,2.0,1.6,1.25,44);cyl(-3.3,0,1.95,.10,.8,50);r=random.Random(2)
        for i in range(8):X=-1.9+i*.80;folk(X,.2*(i%2)-.1,math.pi/2,z=.10,coat=(30,44,26,50,34,40,28,46)[i],sex='f' if i in(2,5) else 'm',res=.016,hres=.008,arms='fold',head_=dict(hat=('cap','fedora','scarf','bowler','cap','scarf','fedora','cap')[i],hatv=30))
    grp(f,-1.0+.0*t,9,0+b,(0,.012*math.sin(t*TAU),0));smoke(-4.3,9,2.9,6,.5,110,-.9,.5,3);cam((0,-3,1.6),(0,9,1.9),36)
# ---- 16 another winter
def cutp(k,n):
    dusk(1.1,.45,(-3,-3,5));box(0,0,-.1,6,4,.1,mat(120,.6,noise=.3,scale=3));t=k/(n-1);w,h=.92,1.2;x0,y0,cw,ch=.10,-.16,.30,.22
    def pg():
        box(0,0,0,w,h,.004,mat(236,.95));[box(-.26+c*.26,.50-i*.030,.004,.22,.010,.001,118) for c in range(3) for i in range(34) if not(c>=1 and -.30<.50-i*.030<-.02)];box(-.14,.53,.004,.5,.03,.001,60)
    def art_(v=244):box(0,0,0,cw,ch,.003,mat(v,.95));box(-.02,.075,.003,.22,.024,.001,40);[box(0,.035-i*.024,.003,.25-(.08 if i==5 else 0),.009,.001,100) for i in range(6)]
    pg();u=ease(t/.72);L=[(x0-.18,y0-.13),(x0-.18,y0+.13),(x0+.18,y0+.13),(x0+.18,y0-.13),(x0-.18,y0-.13)];S_=[.26,.36,.26,.36];T=sum(S_);d=u*T;P=[L[0]];acc=0
    for a in range(4):
        q=min(1,max(0,(d-acc)/S_[a]))
        if q>0:P.append((lerp(L[a][0],L[a+1][0],q),lerp(L[a][1],L[a+1][1],q)))
        acc+=S_[a]
    for a in range(len(P)-1):rod((*P[a],.005),(*P[a+1],.005),.0045,20,6)
    lift=ease((t-.76)/.22)
    if t>.72:box(x0,y0,.0045,.36,.26,.002,34)
    grp(art_,x0+.10*lift,y0-.10*lift,.006+.16*lift,(0,0,-.15*lift));px,py=P[-1];a=len(P)-2;an=(math.pi/2,0,-math.pi/2,math.pi)[max(0,min(3,a))];op=.28*abs(math.sin(t*34)) if t<.72 else .3
    if t<.72:
        for q in(-1,1):b=an+q*op;rod((px-.05*math.cos(an),py-.05*math.sin(an),.030),(px-.05*math.cos(an)+.16*math.cos(b),py-.05*math.sin(an)+.16*math.sin(b),.024),.0085,mat(190,.2,.8),8)
        hx,hy=px-.05*math.cos(an)+.10,py-.05*math.sin(an)-.12;[rod((px-.05*math.cos(an),py-.05*math.sin(an),.030),(hx+q*.03,hy+.03,.05),.010,mat(150,.2,.8),8) for q in(-1,1)];FI(hx+.02,hy,.05,1,216,170,r=.78,cuff=0)
    else:FI(x0+.10*lift+.17,y0-.10*lift,.03+.16*lift,1,216,170,r=.78,cuff=0)
    HD(-.36,-.24,.0,-1,216,170,0,r=.80);cyl(-.72,.30,0,.07,.12,200);light('AREA',(-1.1,1.0,1.6),(0,0,0),30,.6);cam((.02,-1.15,1.30),(.03,-.05,.03),36)
def tinbox(x,y,n_,lid,extra=0):
    G=mat(150,.30,.7,noise=.1)
    for a,b,w,d in((0,.20,.62,.02),(0,-.20,.62,.02),(-.30,0,.02,.40),(.30,0,.02,.40)):box(x+a,y+b,0,w,d,.20,G)
    box(x,y,0,.60,.40,.02,G);r=random.Random(7)
    for i in range(n_):
        def c():box(0,0,0,.24,.17,.0025,mat((242,228,214)[i%3],.95));box(-.01,.055,.0025,.17,.018,.001,50);[box(0,.022-j*.019,.0025,.20,.007,.001,112) for j in range(5)]
        grp(c,x+r.uniform(-.11,.11),y+r.uniform(-.055,.055),.03+i*.0055,(r.uniform(-.08,.08),r.uniform(-.08,.08),r.uniform(-.5,.5)))
def tin(k,n):
    dusk(1.0,.42,(-3,-3,5));box(0,0,-.1,6,4,.1,mat(104,.6,noise=.35,scale=3));t=k/(n-1);tinbox(-.02,.02,26,0);e=ease(t/.42);G=mat(158,.28,.7,noise=.1)
    def c():box(0,0,0,.24,.17,.0025,mat(246,.95));box(-.01,.055,.0025,.17,.018,.001,40);[box(0,.022-j*.019,.0025,.20,.007,.001,100) for j in range(5)]
    grp(c,.02,-.0,lerp(.55,.185,e),(lerp(.5,0,e),0,.10));b=ease((t-.42)/.12)
    if t<.56:FI(.16+b*.7,-.04-b*.3,lerp(.57,.205,e)+b*.2,1,216,170,r=.78,cuff=0)
    L=ease((t-.60)/.34);X=lerp(1.35,-.02,L);Z=lerp(.34,.20,L)
    def lid():box(0,0,0,.66,.45,.035,G,bev=.015);ring=[(math.cos(a)*.10,math.sin(a)*.10) for a in(i*TAU/28 for i in range(28))];[ball(p,q,.036,.010,90) for p,q in ring];prism([(-.05,-.04),(.05,-.04),(0,.05)],-.001,.004,90,loc=(0,0,.036)).rotation_euler=(0,0,0)
    if t>.58:grp(lid,X,.02,Z,0);FI(X+.35,-.02,Z+.03,1,216,170,r=.78,cuff=0)
    HD(-.42,-.14,.0,-1,216,170,0,r=.80);light('AREA',(-1.0,.9,1.6),(0,0,0),30,.5);cam((.05,-.98,1.05),(.04,.0,.06),38)
def hide(k,n):
    night(.12);room(96,70,3.0,True);t=k/n*TAU;box(.9,1.9,.32,2.0,1.0,.16,mat(200,.95),bev=.05);box(.9,1.9,.46,2.02,1.02,.12,mat(150,.95,noise=.2),bev=.05);[box(-.08+q*1.96,1.9,0,.08,1.0,(.95,.75)[q],60) for q in(0,1)];box(.18,1.9,.55,.42,.7,.14,mat(236,.95),bev=.05)
    box(-1.55,2.94,1.1,1.0,.05,1.3,mat(90,emit=.18));[box(-1.55,2.90,1.1+q*.62,1.1,.05,.05,190) for q in(0,1,2)];box(-1.55,2.90,1.1,.05,.05,1.3,190);snow_=random.Random(3)
    # one board is up, and the box goes under it
    box(-.55,1.05,.004,.62,.44,.004,10);grp(lambda:box(0,0,0,.70,.20,.03,mat(110,.8,noise=.3)),-.60,1.52,.02,(.0,.0,.2));q=.5+.5*math.sin(t);grp(lambda:(box(0,0,0,.42,.28,.14,mat(158,.3,.7),bev=.01)),-.55,.98,.02+.05*q,(.12*q,0,.05))
    kid(-.55,1.62,.0,h=1.30,z=-.42,sex='f',coat=176,arms=(((-.02,-.18,-.24),(.04,-.42,-.30+.05*q)),((.02,-.18,-.24),(-.04,-.42,-.30+.05*q))),hd=dict(hat=None,hair=50,hs='bob',mouth=.2),nod=.38-.30*max(0,math.sin(t*.5)),turn=.55*max(0,math.sin(t*.5)));cyl(-1.35,1.15,0,.045,.16,230);ball(-1.35,1.15,.20,.022,mat(255,emit=70),(.8,.8,1.9));light('POINT',(-1.30,1.02,.30),e=16,size=.05);light('AREA',(-1.5,2.6,2.0),(-.4,1.2,.4),22,.8);light('AREA',(1.6,-1.6,2.4),(-.4,1.3,.5),14,1);cam((-.15,-1.75,1.35),(-.28,1.45,.58),35)
# ---- 17 country air
def cabbage(x,y,s=1,sd=0):
    ball(x,y,.10*s,.13*s,mat(176,.8),(1,1,.85))
    for i in range(6):a=i*TAU/6+sd;o=ball(x+.12*s*math.cos(a),y+.12*s*math.sin(a),.07*s,.11*s,mat((140,156)[i%2],.8),(.9,.45,.85));o.rotation_euler=(0,0,a+math.pi/2)
def fencew(y,x0=-14,x1=14,h=2.4):
    n=int((x1-x0)/2.2);[rod((x0+i*2.2,y,0),(x0+i*2.2,y,h),.05,70) for i in range(n+1)];[rod((x0+i*2.2,y,h),(x0+i*2.2,y-.35,h+.35),.035,70) for i in range(n+1)];[rod((x0,y,z),(x1,y,z),.010,40,5) for z in(.3,.7,1.1,1.5,1.9,2.3)];[rod((x0,y-.17*q,h+.17*q),(x1,y-.17*q,h+.17*q),.010,40,5) for q in(1,2)]
def cab(k,n):
    sky(150,205,.75);key(1.4,(-6,-5,5),2);ground(150);t=k/n*TAU
    for r_ in range(6):
        y=.6+r_*1.15;box(0,y,-.02,24,.5,.09,mat(96,.95,noise=.4,scale=3,bump=.6));[cabbage(-9+i*.72+(r_%2)*.3,y,1.05-.1*((i*7+r_)%3)*.5,i) for i in range(26) if not(r_==1 and -1.9<-9+i*.72+.3<-.4)]
    fencew(8.2);box(5.2,12,0,3,3,4.6,86);box(5.2,12,4.6,3.6,3.6,.2,70);[box(5.2+q*1.6,10.3,4.8,.1,.1,1.3,70) for q in(-1,1)];box(5.2,12,6.1,3.8,3.8,.25,60);box(-7,14,0,9,4,2.4,100);prism([(-4.8,0),(4.8,0),(0,1.4)],-2.2,2.2,80,loc=(-7,14,2.4));soldier(2.8,7.5,-.3)
    q=.5+.5*math.sin(t);q2=.5+.5*math.sin(t+2.4)
    man(-1.15,1.25,math.pi+.12,coat=104,trous=80,lapel=False,arms=(((-.02,-.18,-.18),(.10,-.40,-.18-.10*q)),((.05,-.16,-.22),(-.02,-.36,-.42-.10*q))),hd=dict(hat='cap',hatv=80),lean=.0,nod=.38);x,y=-1.20,1.66;rod((x-.10,y-.05,1.10-.10*q),(x+.10,y+.32,.05-.0*q),.018,120);box(x+.12,y+.36,-.04,.20,.03,.26,120)
    man(.75,1.85,-.55,coat=120,trous=80,lapel=False,arms=(((-.02,-.18,-.18),(.10,-.40,-.18-.10*q2)),((.05,-.16,-.22),(-.02,-.36,-.42-.10*q2))),hd=dict(hat='cap',hatv=100,hair=215,old=1,mous=1),nod=.18-.1*q2,turn=-.35);rod((.60,1.45,1.10-.10*q2),(.42,1.10,.05),.018,120);box(.40,1.06,-.04,.20,.03,.26,120);cam((-.35,-3.3,1.75),(.1,3.0,1.10),31)
def env_(x,y,z,rot=0,tilt=0,v=236):
    def f():box(0,0,0,.30,.19,.006,mat(v,.95));rod((-.15,.095,.007),(0,-.005,.008),.0022,120,5);rod((.15,.095,.007),(0,-.005,.008),.0022,120,5);box(.0,-.05,.0065,.13,.006,.001,60);box(.0,-.068,.0065,.09,.006,.001,60)
    return grp(f,x,y,z,(tilt,0,rot))
def drawer(k,n):
    night(.12);t=k/(n-1);W_=mat(74,.5,noise=.3,scale=3);box(0,.95,-.55,3.4,1.0,.95,W_);box(0,.95,.40,3.6,1.1,.05,mat(92,.4,noise=.3,scale=3))
    c=ease((t-.72)/.24);Y=lerp(0,.50,c)
    def d():
        box(0,-.02,-.30,1.24,.92,.02,96);[box(q*.61,-.02,-.30,.03,.92,.34,96) for q in(-1,1)];box(0,-.48,-.32,1.36,.04,.42,mat(100,.45,noise=.3,scale=3));o=ball(0,-.53,-.10,.035,190);r=random.Random(6);[env_(r.uniform(-.42,.42),r.uniform(-.34,.32),-.27+i*.0065,r.uniform(-.7,.7),r.uniform(-.10,.10),(238,224,212)[i%3]) for i in range(46)]
    grp(d,0,Y,.0);e=ease((t-.08)/.34)
    if t<.72 or 1:env_(.06,lerp(-.10,-.05,e)+Y,lerp(.62,.045,e*e),.12,lerp(.45,.02,e))
    if t<.60:b=ease((t-.24)/.20);FI(.22+.06*b,-.12-.25*b,lerp(.62,.42,ease(t/.24)*.4)+.14*b,1,196,92,cuff=0) if b<1 else None
    if t>.66:FI(.10,-.60+Y,-.03,1,196,92,cuff=0)
    light('AREA',(-1.1,-1.0,1.7),(0,0,-.1),46,.5);light('AREA',(1.4,-.8,1.5),(0,0,-.1),14,.8);cam((.02,-1.35,1.12),(.02,.02,-.02),38)
def lbox(k,n):
    day(1.2,120,200,.45,(-6,-4,5));room(136,80,3.2);t=k/n*TAU;box(-.35,2.9,0,1.15,.10,2.3,60);ball(.10,2.82,1.05,.04,200)
    for i in range(6):
        x=.75+(i%3)*.42;z=1.22+(i//3)*.36
        if i==0:
            box(x,2.86,z,.38,.20,.32,mat(20,.9));[box(x+a,2.74,z+b,w,.03,h,130) for a,b,w,h in((0,.0,.38,.03),(0,.29,.38,.03),(-.18,0,.03,.32),(.18,0,.03,.32))];grp(lambda:box(-.17,0,0,.34,.02,.30,mat(150,.35,.4)),x-.18,2.73,z,1.9)
        else:box(x,2.84,z,.38,.22,.32,mat(150,.35,.4),bev=.01);box(x,2.72,z+.20,.20,.01,.02,20);ball(x+.13,2.72,z+.10,.012,60)
    q=max(0,math.sin(t));woman(1.42,2.10,math.pi+.62,coat=196,apron=236,arms=(((.03,-.17,-.02),(.03,-.44,.04)),'fold'),hd=dict(hat='scarf',scarfv=240,skin_=212),nod=.16+.12*q,turn=.12*q);light('AREA',(-2.0,-1.0,3.0),(.6,2.6,1.2),80,1);light('AREA',(2.6,.4,2.6),(.6,2.4,1.2),24,.9);cam((-.35,-1.05,1.60),(.85,2.6,1.32),38)
# ---- 18 for the stove
def mat_(k,n):
    dusk(.8,.30,(4,-4,3));t=k/(n-1);box(0,1.0,-.1,8,8,.1,mat(96,.6,noise=.3,scale=3));box(0,1.75,0,8,.1,4,mat(112,.95));box(0,1.70,.02,1.5,.10,3,mat(52,.5,noise=.2,scale=3));box(0,1.63,.62,.46,.03,.13,mat(180,.3,.6));box(0,1.615,.655,.36,.03,.05,8);box(0,.75,0,1.5,.95,.025,mat(76,.98,noise=.6,scale=30,bump=.8))
    r=random.Random(4);[fwp(r.uniform(-.25,.25),.72+r.uniform(-.16,.16),.03+i*.012,r.uniform(-.6,.6),.50) for i in range(9)]
    a=ease(t/.22);b=ease((t-.22)/.24)
    if t<.22:fwp(0,1.60-.30*a,.66,0,.36,.06)
    elif t<.60:fwp(lerp(0,.03,b),lerp(1.30,.62,b),lerp(.66,.145,b*b),.25*b,.50,.9*math.sin(b*math.pi))
    if t>.52:
        c=ease((t-.52)/.18);u=ease((t-.72)/.26);X,Y,Z=.03,lerp(.62,.2,u),lerp(.145,.95,u)
        if t>=.60:fwp(X,Y,Z,.25,.50,.7*u)
        FI(X+.24+.9*(1-c),Y-.10-.5*(1-c),Z+.02+.35*(1-c),1,208,120,cuff=0)
    light('AREA',(-1.4,-.6,2.2),(0,.9,.2),42,.7);cam((.05,-1.45,1.02),(0,1.05,.32),37)
def stove(k,n):
    night(.08);t=k/n;room(74,50,3.0);G=mat(38,.35,.5,noise=.1);box(0,1.7,.25,1.5,.9,1.05,G,bev=.03);[box(q*.62,1.7+w*.34,0,.09,.09,.28,G) for q in(-1,1) for w in(-1,1)];box(0,1.7,1.30,1.65,1.0,.06,G);cyl(.45,1.9,1.36,.13,2,G)
    box(0,1.24,.42,.86,.06,.62,mat(60,.9,emit=.25));box(0,1.235,.42,.86,.05,.62,mat(6,.9)) if False else None;[box(a,1.20,b,w,.10,h,G) for a,b,w,h in((0,.36,1.0,.07),(0,1.03,1.0,.07),(-.47,.36,.07,.74),(.47,.36,.07,.74))];grp(lambda:box(-.46,0,0,.92,.05,.70,G,bev=.02),-.50,1.16,.38,1.25)
    fire(0,1.12,.42,.42,8,k%6,7);cyl(-.35,1.55,1.36,.17,.20,mat(120,.3,.6),.13);u=(t*2)%1;e=ease(u/.55);X,Y,Z=lerp(.55,.05,e),lerp(-.05,1.02,e),lerp(.75,.55,e)
    r=random.Random(int(t*2)+3)
    if u<.62:o=_ball_paper(X,Y,Z,int(t*2))
    back=ease((u-.55)/.4);FI(lerp(X,.65,back)+.12,lerp(Y,-.1,back)-.12,lerp(Z,.72,back)+.05,1,206,130,-.6,cuff=0)
    [_ball_paper(-.85+i*.30,.55+.12*(i%2),.12,i+5) for i in range(2)];[fwp(.95+.02*(i%3),.9,.02+i*.02,.1*(i%4),.50) for i in range(12)]
    light('POINT',(0,.95,.75),e=60+18*math.sin(k*2.3),size=.2);light('AREA',(-1.6,-1.4,2.6),(0,1.2,.6),14,1);cam((-.15,-1.75,1.15),(.02,1.3,.72),36)
def _ball_paper(x,y,z,sd):
    r=random.Random(sd);V=[];F=[];n=9
    for j in range(n+1):
        for i in range(n):a=i*TAU/n;b=(j/n-.5)*math.pi;q=.13*(1+r.uniform(-.28,.18));V.append((x+q*math.cos(b)*math.cos(a),y+q*math.cos(b)*math.sin(a),z+q*math.sin(b)))
    for j in range(n):
        for i in range(n):F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    return ob(pyd(V,F),m=mat(220,.95,noise=.5,scale=9))
def adv(k,n):
    night(.10);box(0,0,-.1,3,3,.1,mat(30,.8));box(0,0,0,1.4,1.2,.004,mat(236,.95,noise=.07,scale=8));B=lambda x,y,l,t,v:box(x,y,.004,l,t,.0008,v)
    [B(-.27+c*.27,.31-i*.0175,.235-(.06 if (i+c)%7==6 else 0),.0068,112) for c in range(3) for i in range(36) if not(abs(.31-i*.0175-0)<.088 and c in(0,1,2))];[B(0,q*.082,.62,.003,40) for q in(-1,1)];[box(q*.31,0,.004,.003,.166,.0008,40) for q in(-1,1)]
    light('AREA',(-.7,1.2,1.7),(0,0,0),28,.6);light('AREA',(.9,-.4,1.5),(0,0,0),7,.6);c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=.80;o=bpy.data.objects.new('c',c);C.scene.collection.objects.link(o);o.location=(0,0,2);C.scene.camera=o
SH=dict(under=(under,16),opened=(opened,24),cell=(cell,12),fknock=(fknock,1),day1=(day1,4),day2=(day2,4),day3=(day3,4),wrap=(wrap_,24),freaders=(freaders,1),signd=(signd,20),signu=(signu,20),rdesk=(rdesk,12),frusk=(frusk,1),phone=(phone,6),depart=(depart,28),window=(window_t,12),phonew=(phonew,6),ftrain=(ftrain,1),balcf=(balcf,28),balco=(balco,28),wave=(wave,12),fpen=(fpen,1),tanksd=(tanksd,28),swap=(swap,28),fix=(fix,24),fnew=(fnew,1),quill=(quill,28),towin=(towin,20),nine=(nine,6),ninep=(ninep,1),fbird=(fbird,1),rack=(rack,24),queue=(queue,6),argue=(argue,12),fpaper=(fpaper,1),court=(court,12),candleb=(candleb,30),dock=(dock,1),frecord=(frecord,1),asks=(asks,12),leaf=(leaf,32),waits=(waits,8),fgrey=(fgrey,1),grate=(grate,18),bolt=(bolt,12),pull=(pull,24),slip=(slip,28),fcellar=(fcellar,1),hall=(hall_,12),bigdesk=(bigdesk,16),approve=(approve,32),fyes=(fyes,1),type=(type_,28),wallp=(wallp,1),guard=(guard_,36),leave=(leave,28),fmis=(fmis,1),stairs=(stairs,30),shake=(shake,12),ftwo=(ftwo,1),hq=(hqs,1),barge=(barge_,30),river=(river,12),fbarge=(fbarge,1),cutp=(cutp,24),tin=(tin,24),hide=(hide,12),ferr=(ferr,1),cab=(cab,12),drawer=(drawer,24),lbox=(lbox,12),ffarm=(ffarm,1),mat=(mat_,24),stove=(stove,24),adv=(adv,1),fmer=(fmer,1))
if __name__=='__main__':
    out,spp=sys.argv[1],int(sys.argv[2]);W,H=int(os.environ.get('W','320')),int(os.environ.get('H','240'));os.makedirs(out,exist_ok=True)
    for a in sys.argv[3:] or list(SH):
        nm,_,fr=a.partition(':');f,n=SH[nm]
        for k in ([int(x) for x in fr.split(',')] if fr else range(n)):
            p=f'{out}/{nm}_{k:02d}.png'
            if os.path.exists(p):continue
            t=time.time()
            try:reset();f(k,n);b=time.time()-t;shoot(p,W,H,spp);print(f'@{nm} {k} build {b:.0f} total {time.time()-t:.0f}',flush=True)
            except Exception as e:import traceback;print('@FAIL',nm,k,repr(e),traceback.extract_tb(e.__traceback__)[-1],flush=True)
