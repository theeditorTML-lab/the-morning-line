"""the square under the office window, as a set: empty plates, and everybody who can stand in it, cut out with their shadows.
one camera for all. python3 plaza.py out plates|things [names]"""
import sys,os,time,math,random
import numpy as np
from kit import *;import kit;from kit import _me;from mathutils import Vector
import bpy
TAU=2*math.pi;CAM=(0,-13,4.3);TO=(0,22,3.15);LENS=31
def rgb(r,g,b,rough=.8,emit=0,noise=0,scale=6,bump=0):
    k=('c',r,g,b,rough,emit,noise,scale,bump)
    if k in kit.MAT:return kit.MAT[k]
    m=bpy.data.materials.new('c');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;B=n['Principled BSDF'];c=tuple((v/255)**2.2 for v in(r,g,b))+(1,);B.inputs['Base Color'].default_value=c;B.inputs['Roughness'].default_value=rough
    if emit:B.inputs['Emission Color'].default_value=c;B.inputs['Emission Strength'].default_value=emit
    if noise or bump:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=7;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],t.inputs['Vector'])
        if noise:
            R=n.new('ShaderNodeValToRGB');f=lambda q:tuple((min(255,v*q)/255)**2.2 for v in(r,g,b))+(1,);R.color_ramp.elements[0].color=f(1-noise);R.color_ramp.elements[1].color=f(1+noise);R.color_ramp.elements[0].position=.35;R.color_ramp.elements[1].position=.65;l.new(t.outputs[0],R.inputs[0]);l.new(R.outputs[0],B.inputs['Base Color'])
        if bump:u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.06;l.new(t.outputs[0],u.inputs['Height']);l.new(u.outputs[0],B.inputs['Normal'])
    kit.MAT[k]=m;return m
MOOD=dict(day=((255,226,186),3.6,(-7,-9,7),(150,184,226),(236,226,214),.62),gloom=((206,214,226),1.1,(-5,-8,9),(120,134,156),(190,192,196),.62),dark=((150,176,230),.42,(6,-5,8),(14,20,38),(40,52,84),.42))
def lightup(mood):
    sun,e,loc,top,bot,s=MOOD[mood];w=bpy.data.worlds.new('w');C.scene.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;b=n['Background'];tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],sp.inputs[0]);l.new(sp.outputs[2],r.inputs[0]);f=lambda v:tuple((x/255)**2.2 for x in v)+(1,)
    r.color_ramp.elements[0].color=f(bot);r.color_ramp.elements[1].color=f(top);r.color_ramp.elements[1].position=.42;l.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=s*1.5
    o=light('SUN',loc,(0,4,0),e,2 if mood=='day' else 9);o.data.color=tuple((x/255)**1.6 for x in sun)
def hous(x,y,w,h,col,roof=(74,66,66),seed=0,lit=.1,snow=True,shop=None,rot=0,face=1):
    """a town house: cornice, sills, a snowy roof, dormers, a shop"""
    r=random.Random(seed);n0=set(C.scene.collection.objects);W=rgb(*col,noise=.07,scale=1.4);T=rgb(*[min(255,int(c*1.22)) for c in col]);d=6;box(0,d/2,0,w,d,h,W);box(0,-.05,h-.25,w+.3,.35,.3,T);box(0,-.04,3.15,w+.1,.22,.16,T);[box(q*(w/2-.12),-.05,0,.28,.14,h,T) for q in(-1,1)]
    P=[(-w/2-.25,h),(w/2+.25,h),(w/2-.5,h+2.1),(-w/2+.5,h+2.1)];RF=rgb(*roof,noise=.15,scale=3);SN=rgb(236,240,246,.6,noise=.04,scale=3)
    quad([(-w/2-.25,-.25,h+.02),(w/2+.25,-.25,h+.02),(w/2-.3,d*.45,h+2.5),(-w/2+.3,d*.45,h+2.5)],SN if snow else RF);quad([(-w/2-.25,-.25,h),(-w/2+.3,d*.45,h+2.5),(-w/2-.25,d,h)],RF);quad([(w/2+.25,-.25,h),(w/2+.25,d,h),(w/2-.3,d*.45,h+2.5)],RF)
    nw=max(2,int(w/1.75));fl=int((h-3.3)/2.45)
    for f in range(fl):
        for i in range(nw):
            X=-w/2+(i+.5)*w/nw;z=3.75+f*2.45;L=r.random()<lit;box(X,-.03,z,.82,.10,1.35,rgb(255,190,104,emit=5) if L else rgb(38,46,62,.12));box(X,-.09,z+.62,.80,.05,.05,T);box(X,-.09,z,.05,.05,1.35,T);box(X,-.09,z-.10,1.08,.24,.09,T)
            if snow:box(X,-.10,z-.02,1.04,.22,.05,SN)
            if f==0 and r.random()<.5:[box(X+q*.56,-.08,z,.24,.07,1.35,rgb(*[int(c*.62) for c in col])) for q in(-1,1)]
    if r.random()<.75:box(r.uniform(-w*.3,w*.3),1.0,h+1.0,.55,.55,2.1,rgb(118,84,72,noise=.2,scale=6))
    if r.random()<.6:X=r.uniform(-w*.2,w*.2);box(X,.55,h+.5,1.1,1.0,1.1,T);box(X,.02,h+.72,.6,.06,.7,rgb(255,190,104,emit=4) if r.random()<lit*2 else rgb(38,46,62,.12));prism([(-.75,0),(.75,0),(0,.6)],0,1.3,SN if snow else RF,loc=(X,-.02,h+1.6))
    if shop:
        A=rgb(*shop);box(0,-.05,.35,w*.78,.12,2.2,rgb(255,206,140,emit=1.6) if lit>.3 else rgb(46,50,60,.15));[box(-w*.39+k*w*.78/4,-.10,.35,.10,.10,2.2,T) for k in range(5)];box(0,-.09,2.55,w*.86,.16,.5,A);quad([(-w*.43,-.1,2.55),(w*.43,-.1,2.55),(w*.43,-1.0,2.15),(-w*.43,-1.0,2.15)],A);box(0,-.17,2.70,w*.4,.03,.18,rgb(236,222,190))
    else:box(r.uniform(-w*.25,w*.25),-.05,0,1.15,.12,2.45,rgb(66,50,42))
    kit._grp(n0,x,y,0,rot)
def palace_(x,y,s,glow=False,night=False):
    V=rgb(206,196,176,noise=.05,scale=.8);T=rgb(232,224,206);DK=rgb(255,196,120,emit=3.2) if glow else rgb(44,48,60,.15);W=26*s;SN=rgb(236,240,246,.6);
    for q in(-1,1):# wings
        X=x+q*W*.80;box(X,y+5*s,0,W*.66,8*s,6.4*s,V);box(X,y+.92*s,6.3*s,W*.68,.5*s,.45*s,T);[(box(X-W*.29+i*W*.58/5,y+.95*s,1.0*s+f*2.75*s,.95*s,.16,1.75*s,DK),box(X-W*.29+i*W*.58/5,y+.88*s,.9*s+f*2.75*s,1.25*s,.18,.14*s,T)) for i in range(6) for f in range(2)];quad([(X-W*.34,y+.7*s,6.75*s),(X+W*.34,y+.7*s,6.75*s),(X+W*.32,y+5*s,8.1*s),(X-W*.32,y+5*s,8.1*s)],SN)
    box(x,y+5*s,0,W,10*s,8*s,V);[box(x,y-(3-i)*.62*s,0,W*.96-(i*.5)*s,2.6*s,.26*s*(i+1),T) for i in range(5)]
    for i in range(8):X=x-W*.42+i*W*.84/7;cyl(X,y-.9*s,1.2*s,.56*s,6.1*s,T,.46*s,n=20);box(X,y-.9*s,7.2*s,1.4*s,1.4*s,.36*s,T);box(X,y-.9*s,1.1*s,1.4*s,1.4*s,.22*s,T)
    for i in range(7):X=x-W*.42+(i+.5)*W*.84/7;box(X,y-.02,1.5*s,1.35*s,.16,2.7*s,DK);box(X,y-.02,5.0*s,1.15*s,.16,1.5*s,DK)
    box(x,y+.4*s,7.55*s,W+1*s,3.6*s,1.0*s,T);box(x,y-1.45*s,8.4*s,W+1.4*s,.4*s,.3*s,T);prism([(-W/2-.6*s,0),(W/2+.6*s,0),(0,3.7*s)],-1.4*s,2*s,V,loc=(x,y,8.6*s));prism([(-W/2+2.2*s,.45*s),(W/2-2.2*s,.45*s),(0,3.0*s)],-1.46*s,-1.4*s,rgb(150,140,124),loc=(x,y,8.6*s));prism([(-W/2-.8*s,.0),(-W/2-.8*s,.22*s),(0,4.0*s),(0,3.7*s)],-1.6*s,2.1*s,SN,loc=(x,y,8.6*s));prism([(W/2+.8*s,.22*s),(W/2+.8*s,.0),(0,3.7*s),(0,4.0*s)],-1.6*s,2.1*s,SN,loc=(x,y,8.6*s))
    cyl(x,y-1.55*s,9.5*s+.0,.9*s,.1,rgb(196,160,84,.35)).rotation_euler=(math.pi/2,0,0)
    cyl(x,y+6*s,8*s,4.9*s,2.2*s,V,n=40);[cyl(x+math.cos(a)*4.7*s,y+6*s+math.sin(a)*4.7*s,10*s,.26*s,2.4*s,T) for a in[i*TAU/18 for i in range(18)]];cyl(x,y+6*s,10*s,4.1*s,2.5*s,DK if glow else V,n=40);cyl(x,y+6*s,12.4*s,5.0*s,.4*s,T,n=40);ball(x,y+6*s,12.7*s,4.5*s,rgb(92,132,122,.55,noise=.14,scale=2),(1,1,.98));[rod((x+math.cos(a)*4.5*s,y+6*s+math.sin(a)*4.5*s,12.8*s),(x,y+6*s,17.2*s),.001,120) for a in ()];cyl(x,y+6*s,16.9*s,.8*s,1.5*s,T);ball(x,y+6*s,18.5*s,.7*s,rgb(206,170,92,.3));rod((x,y+6*s,18*s),(x,y+6*s,23*s),.09*s,60)
def lampost(x,y,on):
    I=rgb(40,46,48,.5);cyl(x,y,0,.20,.6,I);rod((x,y,.4),(x,y,4.1),.07,I)
    for q in(-1,1):rod((x,y,3.75),(x+q*.62,y,4.0),.04,I);ball(x+q*.62,y,4.22,.24,rgb(255,214,150,emit=26) if on else rgb(226,226,220,.3));cyl(x+q*.62,y,4.44,.17,.12,I,.02)
    if on:l=light('POINT',(x,y-.4,4.1),(0,0,0),260,.3);l.data.color=(1,.62,.28)
def ground_(mood):
    n=90;V=[];F=[];r=np.random.default_rng(4)
    xs=np.linspace(-46,46,n);ys=np.linspace(-14,40,n)
    for j,y in enumerate(ys):
        for i,x in enumerate(xs):V.append((x,y,.05*math.sin(x*.7+y*.4)+.04*math.sin(x*1.9-y*1.3)-.03))
    for j in range(n-1):
        for i in range(n-1):a=j*n+i;F.append((a,a+1,a+n+1,a+n))
    ob(pyd(V,F,True),m=rgb(226,230,236,.55,noise=.05,scale=1.6,bump=.5))
    CB=rgb(112,108,106,.7,noise=.28,scale=5,bump=.6)
    def way(P,w):# where many feet have been
        for a,b in zip(P,P[1:]):
            A,B=Vector(a+(0,)),Vector(b+(0,));t=(B-A).normalized();q=Vector((-t.y,t.x,0))*w/2;quad([tuple(A-q+Vector((0,0,.075))),tuple(B-q+Vector((0,0,.075))),tuple(B+q+Vector((0,0,.075))),tuple(A+q+Vector((0,0,.075)))],CB)
    way([(-46,11.6),(46,11.6)],2.7);[box(0,11.6+q*.72,.075,92,.07,.05,rgb(150,154,160,.25,)) for q in(-1,1)]
    F_=rgb(172,174,180,.8,noise=.14,scale=3)
    for _ in range(420):
        x0,y0=r.uniform(-16,16),r.uniform(-4.5,17);a=r.choice((0.,.1,-.12,1.3,1.5,1.7));
        for k in range(int(r.integers(4,11))):
            q=.10*(1 if k%2 else -1);x=x0+math.cos(a)*k*.42-math.sin(a)*q;y=y0+math.sin(a)*k*.42+math.cos(a)*q;o=box(x,y,.055,.24,.10,.012,F_,rot=a)
def plate(mood):
    lightup(mood);dk=mood=='dark';lit={'day':.05,'gloom':.32,'dark':.05}[mood];ground_(mood);palace_(0,25,.74,glow=dk)
    H=[(-27,14,7.4,10.5,(176,120,92),1),(-20.2,17.5,6.6,9.2,(198,178,138),2),(-14.4,21,5.6,11.4,(150,138,136),3),(27,14,7.4,11.2,(160,150,132),4),(20.4,17.5,6.4,9.8,(186,134,110),5),(14.6,21,5.4,10.2,(204,192,160),6),(-35,10,8,12,(140,128,122),7),(35,10,8,10.8,(190,160,120),8)]
    SHP={1:(120,40,34),4:(48,74,66),2:(60,58,84),5:(134,96,40)}
    for x,y,w,h,c,s in H:hous(x,y,w,h,c,seed=s*7+1,lit=lit,shop=SHP.get(s) if s in SHP else None,rot=(.50 if x<0 else -.50) if abs(x)>24 else (.34 if x<0 else -.34) if abs(x)>17 else 0)
    r=random.Random(9);[hous(-44+i*7.6,43+r.uniform(-2,2),7,r.uniform(9,17),r.choice(((150,140,140),(170,150,130),(136,130,140))),seed=60+i,lit=lit*.6) for i in range(12)]
    # the clock tower of Saint Orrin
    T=rgb(186,176,158,noise=.06,scale=1);box(17.5,37,0,4.2,4.2,21,T);box(17.5,37,20.6,4.9,4.9,.6,rgb(220,212,196));o=cyl(17.5,34.85,18.2,1.35,.12,rgb(250,244,226,emit=1.6 if dk else .3));o.rotation_euler=(math.pi/2,0,0);rod((17.5,34.7,18.2),(17.5,34.7,19.1),.06,20);rod((17.5,34.7,18.2),(18.1,34.7,18.0),.06,20);cyl(17.5,37,21.2,3.1,7,rgb(84,96,100,.6),.05,n=4,rot=math.pi/4)
    [lampost(x,y,mood=='gloom') for x,y in((-8.6,8.6),(8.6,8.6),(-10.6,18.4),(10.6,18.4))]
    [rod((-46,11.6+q,6.1),(46,11.6+q,6.1),.012,30) for q in(0,)];[rod((x,13.4,0),(x,13.4,6.4),.07,rgb(46,50,54)) for x in(-13,13)];[rod((x,13.4,6.3),(x,11.5,6.2),.04,rgb(46,50,54)) for x in(-13,13)]
    # bare trees and benches along the edge
    def tree(x,y,s):
        rr=random.Random(s)
        def br(p,d,l,w,k):
            q=(p[0]+d[0]*l,p[1]+d[1]*l,p[2]+d[2]*l);rod(p,q,w,rgb(62,52,48),6)
            if k:
                for _ in range(3):v=Vector((d[0]+rr.uniform(-.7,.7),d[1]+rr.uniform(-.5,.5),d[2]+rr.uniform(-.1,.5))).normalized();br(q,tuple(v),l*.68,w*.6,k-1)
        br((x,y,0),(0,0,1),1.9,.11,3)
    [tree(x,y,i) for i,(x,y) in enumerate(((-11.5,15.6),(11.6,15.4),(-14.8,12.9),(15.2,13.2)))]
    if mood!='day':fog(.006 if mood=='gloom' else .004,170 if mood=='gloom' else 60,60,26)
def look(w=800,h=480,spp=48,trans=False,exp=0,border=None):
    cam(CAM,TO,LENS);s=C.scene;s.render.film_transparent=trans;s.render.use_border=bool(border);s.render.use_crop_to_border=bool(border)
    if border:s.render.border_min_x,s.render.border_min_y,s.render.border_max_x,s.render.border_max_y=border
def shot(path,w,h,spp,trans=False,exp=0,border=None):
    look(trans=trans,border=border);s=C.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=5;s.cycles.volume_bounces=0;s.cycles.use_adaptive_sampling=True;s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if trans else 'RGB';s.view_settings.view_transform='Filmic';s.view_settings.look='None';s.view_settings.exposure=exp;s.render.filepath=path;s.render.threads_mode='FIXED';s.render.threads=2;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);W=int(os.environ.get('W','800'));SPP=int(os.environ.get('SPP','48'))
    if sys.argv[2]=='plates':
        for m in sys.argv[3:] or MOOD:t=time.time();reset();plate(m);b=time.time()-t;shot(f'{out}/{m}.png',W,W*3//5,SPP);print(f'@{m} build {b:.0f} total {time.time()-t:.0f}',flush=True)
