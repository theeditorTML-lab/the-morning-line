"""the window one looks through: casing, velvet, a sill with snow. orthographic, one unit a pixel"""
import sys;from plaza import *
reset();U=.01
def bx(x0,y0,x1,y1,d,z,m,bev=.015):box((x0+x1)/2*U-2,-z,2.4-y1*U,(x1-x0)*U,d,(y1-y0)*U,m,bev=bev)
W=rgb(112,70,42,.45,noise=.32,scale=2.2,bump=.12);W2=rgb(94,58,36,.45,noise=.32,scale=2.4,bump=.12)
bx(-8,-6,408,7,.22,0,W);bx(-8,-6,9,250,.22,0,W);bx(391,-6,408,250,.22,0,W);bx(7,5,393,10,.12,.02,W2);bx(7,5,12,208,.12,.02,W2);bx(388,5,393,208,.12,.02,W2);
bx(-8,205,408,250,.34,.14,W);bx(-8,203,408,208,.50,.22,rgb(128,82,50,.4,noise=.3,scale=2,bump=.1),.02)
r=random.Random(3)
for i in range(58):# snow along the outside of the glass
    x=12+i*6.6;h=r.uniform(1.6,4.4)*(1+1.1*(abs(x-200)/190)**3);ball(x*U-2,.12,2.4-2.045,1,rgb(238,242,250,.6),(.052,.05,h*U*1.15))
V=rgb(142,24,28,.85,noise=.12,scale=9,bump=.08);G=rgb(206,164,82,.35)
def cur(q):
    n,m=70,60;P=[];F=[]
    for j in range(m+1):
        t=j/m;pin=math.exp(-((t-.60)/.20)**2);w=(.50-.27*pin+.02*math.sin(t*9))*(1+.10*(t>.75)*(t-.75)*4)
        for i in range(n+1):
            u=i/n;f=math.sin(u*TAU*6.5+.5*math.sin(t*5+u*3))*(.045-.022*pin);x=-2.03+u*w+.01*math.sin(t*14+u*8);P.append((q*x,-.24-f-.05*math.sin(u*math.pi),2.42-t*2.10))
    for j in range(m):
        for i in range(n):a=j*(n+1)+i;F.append((a,a+1,a+n+2,a+n+1)[::q])
    ob(pyd(P,F,True),m=V)
    for k in range(18):# the cord that holds it
        a=k/17;ball(q*(-2.03+a*.27),-.33-.03*math.sin(a*math.pi),2.42-.60*2.10-.05*math.sin(a*math.pi),.017,G)
    ball(q*(-1.77),-.36,2.42-.60*2.10-.10,.030,G,(1,1,1.4));cyl(q*(-1.77),-.36,2.42-.60*2.10-.26,.034,.13,G,.018)
cur(1);cur(-1);rod((-2.1,-.26,2.375),(2.1,-.26,2.375),.022,G)
for i in range(12):
    for q in(-1,1):o=cyl(q*(-2+.04+i*.04),-.26,2.365,.030,.012,G);o.rotation_euler=(0,math.pi/2,0)
w=bpy.data.worlds.new('w');C.scene.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.80,.95,1);w.node_tree.nodes['Background'].inputs[1].default_value=.45
light('AREA',(-1.6,-3.2,3.6),(0,0,1.1),70,1.4).data.color=(1,.86,.68);light('AREA',(2.6,-2.6,.4),(0,0,1),18,1.5)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=4.0;o=bpy.data.objects.new('c',c);C.scene.collection.objects.link(o);o.location=(0,-6,1.2);o.rotation_euler=(math.pi/2,0,0);C.scene.camera=o
import plaza;plaza.look=lambda **k:setattr(C.scene.render,'film_transparent',True);shot(sys.argv[1],1600,960,int(sys.argv[2]) if len(sys.argv)>2 else 48,True)
