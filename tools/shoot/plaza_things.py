"""everything that can be in the square. each is rendered with the camera of the plates, cut out, with its shadow on the snow"""
import sys,json;from plaza import *;from bpy_extras.object_utils import world_to_camera_view as W2C
TINT={}
def tint(c):# a grey person gets a coloured coat; faces, hands and shirts stay what they are
    if c in TINT:
        try:TINT[c].name;return TINT[c]
        except ReferenceError:pass
    m=bpy.data.materials.new('t');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;B=n['Principled BSDF'];B.inputs['Roughness'].default_value=.85;a=n.new('ShaderNodeVertexColor');a.layer_name='Col';R=n.new('ShaderNodeValToRGB');l.new(a.outputs[0],R.inputs[0]);l.new(R.outputs[0],B.inputs['Base Color']);e=R.color_ramp;f=lambda v:tuple((max(0,min(255,x))/255)**2.2 for x in v)+(1,);p=lambda g:(g/255)**2.2
    k=[(0,(8,8,10)),(60,tuple(x*.62 for x in c)),(105,c),(150,tuple(x*1.3 for x in c)),(172,(206,160,134)),(206,(236,196,168)),(214,(240,236,226)),(255,(255,255,250))]
    while len(e.elements)<len(k):e.elements.new(.5)
    for i,(g,v) in enumerate(k):e.elements[i].position=p(g) if g else 0
    for i,(g,v) in enumerate(k):e.elements[i].color=f(v)
    TINT[c]=m;return m
def dye(o,c):
    m=tint(c)
    for q in [o]+list(o.children):
        if q.type=='MESH' and q.data.color_attributes and len(q.material_slots):q.material_slots[0].link='OBJECT';q.material_slots[0].material=m
    return o
COATS=[(112,74,52),(58,72,98),(74,88,66),(120,52,46),(96,92,88),(140,112,70),(70,58,84)]
FK=[dict(sex='m',coat=104,trous=44,head_=dict(hat='cap',hatv=70,hair=40,skin_=196)),dict(sex='f',coat=108,trous=36,head_=dict(hat='scarf',scarfv=130,skin_=200)),dict(sex='m',coat=88,trous=40,head_=dict(hat='fedora',hatv=52,hair=60,skin_=196,mous=1)),dict(sex='f',coat=100,trous=36,head_=dict(hair=70,skin_=202)),dict(sex='m',coat=112,trous=50,head_=dict(hat='cap',hatv=96,hair=140,old=1,beard=1,skin_=196)),dict(sex='m',coat=96,trous=40,head_=dict(hat='bowler',hatv=40,hair=40,skin_=198))]
def pers(i,x,y,rot,c,step=0,arms='down',z=0,**k):
    d=dict(FK[i%len(FK)]);d.update(k);b=.018*abs(step) if step else 0;return dye(folk(x,y,rot,z=z-.0,h=(1.72,1.62,1.78,1.6,1.66,1.74)[i%6]*k.get('hh',1),res=.017,hres=.0085,step=round(step,2),arms=arms,seed=i,**{q:v for q,v in d.items() if q!='hh'}),COATS[c%len(COATS)])
def sold(x,y,rot,step=0,gun=True,z=0):
    o=folk(x,y,rot,z=z,res=.017,hres=.0085,coat=96,trous=84,belt=True,lapel=False,step=round(step,2),head_=dict(hat='helmet',hatv=80,hair=40,skin_=194));dye(o,(92,98,72))
    if gun:rifle(x,y,z,rot)
    return o
WL=-(math.pi/2-.32);WR=math.pi/2-.32
st=lambda k,n=8:1.05*math.cos(k/n*TAU)
def signs(x,y,rot,c,s,step,i):
    o=pers(i,x,y,rot,c,step,'hold');kit.sign(x,y,0,random.Random(s),.0,236,.95,.55);return o
def kiosk():
    G=rgb(52,84,74,.5);D=rgb(38,62,56,.5);box(0,0,0,2.5,1.7,.95,G);box(0,.35,.95,2.5,1.0,1.35,D);box(0,-.12,.98,2.1,.04,1.15,rgb(255,204,128,emit=2.4));box(0,-.02,2.3,3.0,2.3,.14,G);prism([(-1.55,0),(1.55,0),(0,.62)],-1.15,1.15,rgb(236,240,246,.6),loc=(0,0,2.42));box(0,-1.18,2.02,2.7,.05,.36,rgb(150,40,32));box(0,-1.215,2.10,1.7,.02,.17,rgb(240,228,200))
    r=random.Random(3);[box(-.95+i*.38,-.88+.0,.18+j*.36,.30,.03,.32,rgb(238,232,214)) for i in range(6) for j in range(2)];[box(-.95+i*.38,-.90,.40+j*.36,.22,.02,.05,rgb(40,38,36)) for i in range(6) for j in range(2)];box(0,-.80,.93,2.6,.42,.06,rgb(120,84,56));[box(-.8+i*.4,-.80,.99,.30,.32,.05+.05*r.random(),rgb(236,230,212)) for i in range(5)]
    man(.35,.25,0,z=.12,coat=70,hd=dict(hat='cap',hatv=50),arms='fold',fine=False)
def pile():
    r=random.Random(11);C_=((104,74,50),(134,98,64),(84,60,44),(120,116,110),(90,96,88),(150,60,44))
    for i in range(70):
        x=r.uniform(-3.6,3.6);h=max(0,1.9*(1-(abs(x)/3.9)**2));o=box(x,r.uniform(-.7,.7),r.uniform(0,h),r.uniform(.4,1.5),r.uniform(.12,.5),r.uniform(.1,.55),rgb(*r.choice(C_),noise=.2,scale=5));o.rotation_euler=(r.uniform(-.5,.5),r.uniform(-.7,.7),r.uniform(0,3))
    for x,z in((-1.9,.9),(1.4,1.3),(2.6,.6)):o=wheel(x,-.8,z,.62,60)
    [ball(x,-.9,.22,.34,rgb(168,150,116,noise=.1),(1.25,.8,.62)) for x in(-3,-2.4,-1.8,.2,.8,2.9,3.4)];[ball(x,-.92,.58,.33,rgb(160,142,110,noise=.1),(1.25,.8,.62)) for x in(-2.7,-2.1,.5)]
    for i in range(16):x=r.uniform(-3.3,3.3);ball(x,r.uniform(-.7,.3),max(.1,1.75*(1-(abs(x)/3.9)**2)),.2,rgb(238,242,248,.6),(1.6,1,.35))
    rod((.3,.1,1.4),(.15,.1,4.1),.035,rgb(110,80,56));flag(.95,.1,4.05,1.5,1.0,40,2,False);[setattr(o.material_slots[0],'link','OBJECT') or setattr(o.material_slots[0],'material',rgb(190,36,30)) for o in list(C.scene.objects) if o.type=='MESH' and len(o.data.vertices)==525]
def recol():# flames in colour
    for m in bpy.data.materials:
        if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes:
            B=m.node_tree.nodes['Principled BSDF']
            if B.inputs['Emission Strength'].default_value>5 and tuple(B.inputs['Emission Color'].default_value)[:3]==(1,1,1):e=B.inputs['Emission Strength'].default_value;B.inputs['Base Color'].default_value=(0,0,0,1);B.inputs['Emission Color'].default_value=(1,.17+.012*e,.012,1);B.inputs['Emission Strength'].default_value=1.1+e*.10
def blaze(k):
    r=random.Random(2)
    for i in range(24):o=box(r.uniform(-1.5,1.5),r.uniform(-.7,.7),r.uniform(0,.8),r.uniform(.6,1.6),.14,.14,rgb(48,38,34));o.rotation_euler=(r.uniform(-.6,.6),r.uniform(-.7,.7),r.uniform(0,3))
    [kit.fire(x,-.1,.35,s*(1+.12*math.sin(k/8*TAU+x*3)),11,int(x*10)+k*3,16) for x,s in((-1.2,1.3),(.1,2.0),(1.25,1.2))];recol()
    l=light('POINT',(0,-1.0,1.4),(0,0,0),420+120*math.sin(k/8*TAU*2),.6);l.data.color=(1,.45,.14)
def banner(k,new):
    n,m=20,34;w,h=1.25,4.7;V=[];F=[]
    for j in range(m+1):
        for i in range(n+1):u=i/n;t=j/m;V.append(((u-.5)*w,.16*t*math.sin(u*6+k/8*TAU+t*4),-t*h-(.28*(1-abs(u-.5)*2) if j==m else 0)*-1))
    for j in range(m):
        for i in range(n):a=j*(n+1)+i;F.append((a,a+1,a+n+2,a+n+1))
    ob(pyd(V,F,True),(0,0,0),0,1,rgb(186,30,26,.75));rod((-w/2-.12,0,.02),(w/2+.12,0,.02),.05,rgb(196,160,84,.4));P=rgb(244,236,216);e=.46;c=-1.75
    q=lambda P_:ob(pyd([(a*e,-.22,c+b*e) for a,b in P_],[tuple(range(len(P_)))]),m=P)
    if new:q([(-1,.75),(-.55,.75),(0,-.45),(.55,.75),(1,.75),(.22,-1),(-.22,-1)]);q([(math.sin(i*math.pi/5)*(.36 if i%2==0 else .15),.66+math.cos(i*math.pi/5)*(.36 if i%2==0 else .15)) for i in range(10)][::-1])
    else:
        o=cyl(0,-.22,c,.46,.01,P,n=28);o.rotation_euler=(math.pi/2,0,0);R_=rgb(186,30,26,.75);[rod((q_*.02,-.24,c+.24),(q_*.19,-.24,c-.26),.035,R_) for q_ in(-1,1)];rod((-.11,-.24,c-.05),(.11,-.24,c-.05),.03,R_);ball(0,-.24,c+.27,.06,R_)
def bigpic():
    """the new President, five metres high, between the columns"""
    im=bpy.data.images.load('/tmp/vposter.png');m=bpy.data.materials.new('p');m.use_nodes=True;n=m.node_tree.nodes;t=n.new('ShaderNodeTexImage');t.image=im;m.node_tree.links.new(t.outputs[0],n['Principled BSDF'].inputs['Base Color']);w,h=3.0,3.9;me=pyd([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)]);uv=me.uv_layers.new();[setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))];o=bpy.data.objects.new('p',me);C.scene.collection.objects.link(o);me.materials.append(m);o.location=(0,0,0);rod((-w/2-.1,0,h+.03),(w/2+.1,0,h+.03),.07,rgb(196,160,84,.4));rod((-w/2-.1,0,-.03),(w/2+.1,0,-.03),.07,rgb(196,160,84,.4))
def statue():
    S_=rgb(168,162,152,noise=.08);box(0,0,0,3.4,2.4,.3,S_);box(0,0,.3,2.7,1.8,.3,S_);box(0,0,.6,2.1,1.4,1.7,S_);box(0,0,2.3,2.4,1.7,.2,S_);box(0,-.72,1.2,1.2,.04,.5,rgb(150,116,60,.35));o=folk(0,0,0,z=2.5,h=2.9,res=.013,hres=.0065,coat=90,trous=90,arms=('fold','down'),head_=dict(hat='top',hatv=90,mous=1,hair=90,skin_=90),hand=90,shirt=90,boots=90);b=rgb(86,96,72,.38,noise=.25,scale=4)
    for q_ in [o]+list(o.children):q_.material_slots[0].link='OBJECT';q_.material_slots[0].material=b
    [ball(x,-.1,z,.12,rgb(240,244,248,.6),(1.6,1.2,.5)) for x,z in((-.33,4.80),(.33,4.80),(0,5.62))]
def ropes():
    Wd=rgb(150,112,72,noise=.15);Y=rgb(222,176,52)
    for X in(-3.4,0,3.4):
        for q_ in(-.75,.75):rod((X+q_,-.3,0),(X+q_*.9,0,1.05),.05,Wd);rod((X+q_,.3,0),(X+q_*.9,0,1.05),.05,Wd)
        box(X,0,.95,1.95,.08,.22,rgb(236,232,222));[box(X-.75+i*.5,-.05,.95,.22,.02,.22,rgb(186,40,32)) for i in range(4)]
    for a in(-3.4,0):P=[(a+.95+i*.375,0,.98-.28*math.sin(i/4*math.pi)) for i in range(5)];[rod(P[i],P[i+1],.03,rgb(196,176,130)) for i in range(4)]
    rod((1.7,.1,0),(1.7,.1,2.5),.04,Wd);quad([(1.7,.08,2.45),(2.7,.0,2.4),(2.65,.02,1.75),(1.7,.08,1.8)],Y)
def tram_():
    n0=set(C.scene.collection.objects);L=8.8;B=rgb(168,44,34,.4);K=rgb(240,226,190,.5);D=rgb(46,44,46,.5);G=rgb(255,212,146,emit=.55)
    box(0,0,.55,L,2.3,.95,B,bev=.05);box(0,0,1.5,L,2.32,.10,rgb(214,170,84,.35));box(0,0,1.6,L,2.3,1.15,K);[box(-L/2+.62+i*(L-1.24)/7,-1.16,1.72,.86,.04,.86,G) for i in range(8)];box(0,0,2.75,L+.3,2.5,.16,D,bev=.05);box(0,0,2.9,L-1.2,1.7,.34,K);box(0,0,3.24,L-1.0,1.9,.10,rgb(238,242,248,.6));box(0,-1.17,.95,1.5,.03,.32,K)
    for k in(-2.5,-1.5,1.5,2.5):o=cyl(k,-.9,.36,.36,.12,D);o.rotation_euler=(math.pi/2,0,0)
    ball(-L/2-.02,-.5,1.1,.13,rgb(255,236,190,emit=9));rod((0,0,3.3),(-1.2,0,4.6),.035,D);rod((0,0,3.3),(1.2,0,4.6),.035,D);rod((-1.2,0,4.6),(0,0,6.0),.03,D);rod((1.2,0,4.6),(0,0,6.0),.03,D);rod((0,-.6,6.02),(0,.6,6.02),.04,D)
def tank_(wreath=False):
    tank(0,0,.10,92);t=rgb(104,108,78,.6,noise=.18,scale=3,bump=.15)
    for o in C.scene.objects:
        if o.type=='MESH' and o.material_slots and o.material_slots[0].material and o.material_slots[0].material.name!='c' and not o.get('keep'):
            B=o.material_slots[0].material.node_tree.nodes.get('Principled BSDF')
            if B and .02<B.inputs['Base Color'].default_value[0]:o.material_slots[0].link='OBJECT';o.material_slots[0].material=t
    [ball(x,-.2,z,.3,rgb(238,242,248,.6),(1.8,1.2,.25)) for x,z in((-1.6,1.62),(-.3,2.3),(1.2,1.6))]
    if wreath:
        for i in range(26):a=i/26*TAU;ball(-.2+math.cos(a)*.62,-1.12,1.95+math.sin(a)*.62,.17,rgb(52,92,52) if i%5 else rgb(196,40,34))
    dye(folk(-.45,.3,.2,z=1.25,res=.02,hres=.009,coat=96,trous=84,belt=True,lapel=False,arms='fold',head_=dict(hat='helmet',hatv=80,skin_=194)),(92,98,72))
def rowof(n,x0,x1,y,s,k=0,f=1,sg=0,arms=('down','pocket','fold','down'),face=0,rows_=1,dy=.9):
    r=random.Random(s)
    for j in range(rows_):
        for i in range(n):
            x=x0+(x1-x0)*(i+.5+.4*(j%2))/n+r.uniform(-.14,.14);Y=y+j*dy+r.uniform(-.15,.15);t=r.randrange(6);a=r.random()*TAU;ph=math.sin(k/f*TAU+a);c=r.randrange(7);tr=r.uniform(-.35,.35)
            if r.random()<sg:o=signs(x,Y,face+tr*.3,c,s*31+i+j*9,0,t)
            else:o=pers(t,x,Y,face+tr,c,0,r.choice(arms))
            o.location.z+=.02*ph;o.rotation_euler=(o.rotation_euler[0],.03*ph,o.rotation_euler[2])
# name: (world y, frames, builder, x from, x to, height)
TH={}
for i in range(5):TH[f'w{i}']=(.1,8,lambda k,i=i:pers(i,0,0,WL,i,st(k)),-.9,.9,2.0)
for i in range(4):TH[f'p{i}']=(3.4,8,lambda k,i=i:signs(0,0,WR,i+2,i*5+1,st(k),(0,1,4,5)[i]),-1.,1.2,3.1)
TH.update({'sm':(1.9,8,lambda k:sold(0,0,WL,st(k)),-.9,1.,2.6),'sg':(5.5,1,lambda k:sold(0,0,-.2),-.8,.9,2.6),'bo':(2.4,8,lambda k:dye(folk(0,0,WL,res=.017,hres=.0085,h=1.55,coat=110,trous=60,step=round(st(k),2),head_=dict(hat='cap',hatv=70,hair=60,skin_=202)),(112,96,70)),-.9,.9,1.9),
'q0':(1.0,1,lambda k:pers(0,0,0,2.2,0,0,'pocket'),-.7,.7,2.),'q1':(1.0,1,lambda k:pers(1,0,0,1.9,3,0,'fold'),-.7,.7,2.),'q2':(1.0,1,lambda k:pers(2,0,0,2.4,1,0,'pocket'),-.7,.7,2.),'q3':(1.0,1,lambda k:pers(3,0,0,1.2,2,0,'fold'),-.7,.7,2.),'q4':(1.0,1,lambda k:pers(4,0,0,2.0,5,0,'pocket'),-.7,.7,2.),'q5':(1.0,1,lambda k:pers(5,0,0,.9,6,0,'fold'),-.7,.7,2.),
'kiosk':(1.7,1,lambda k:kiosk(),-1.9,1.9,3.4),'tank':(5.6,1,lambda k:tank_(),-3.4,4.2,3.3),'tankw':(5.6,1,lambda k:tank_(True),-3.4,4.2,3.3),'tankf':(17.5,1,lambda k:tank_(),-3.4,4.2,3.3),'tram':(11.6,1,lambda k:tram_(),-5.2,5.2,6.3),'pile':(4.4,1,lambda k:pile(),-4.6,4.6,4.4),
'ropes':(1.5,1,lambda k:ropes(),-4.7,4.7,2.7),'nurse':(3.0,1,lambda k:dye(folk(0,0,.2,sex='f',res=.017,hres=.0085,coat=100,trous=40,apron=236,arms='fold',head_=dict(hat='scarf',scarfv=236,skin_=204)),(70,98,128)),-.7,.7,2.),'blaze':(9.2,8,blaze,-2.6,2.6,5.2),'statue':(6.4,1,lambda k:statue(),-2.6,2.6,6.4),
'drv':(8.6,1,lambda k:rowof(6,-3.4,3.4,0,5,arms=('pocket','fold')),-4.2,4.2,2.1),'mob':(6.6,4,lambda k:rowof(15,-9.5,9.5,0,21,k,4,.32,rows_=2),-10.5,10.5,3.2),'mobq':(6.6,4,lambda k:rowof(17,-9.5,9.5,0,33,k,4,0,rows_=2),-10.5,10.5,2.2),'vline':(9.4,1,lambda k:rowof(16,-7.5,7.5,0,44,arms=('pocket','fold','down'),face=1.2),-8.4,8.4,2.1)})
Z={'bn':(24.0,8,lambda k:banner(k,0),-.8,.8,-5.1,.2),'bv':(24.0,8,lambda k:banner(k,1),-.8,.8,-5.1,.2),'pic':(23.6,1,lambda k:bigpic(),-1.7,1.7,-.2,4.2)}
def render(out,name,spp=40):
    HT=0;zz=0
    if name in Z:y,n,f,x0,x1,z0,z1=Z[name];zz={'bn':6.05,'bv':6.05,'pic':1.55}[name];X=0
    else:y,n,f,x0,x1,z1=TH[name];z0=-.35
    meta={}
    for k in range(n):
        p=f'{out}/{name}_{k}.png'
        if os.path.exists(p) and os.path.exists(f'{out}/{name}.json'):continue
        t=time.time();reset();TINT.clear();f(k);e=bpy.data.objects.new('e',None);C.scene.collection.objects.link(e);e.location=(0,y,zz+.05)
        for o in list(C.scene.objects):
            if o.parent is None and o is not e:o.parent=e
        if name not in Z:
            g=ob(pyd([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)]),(0,y,.05),m=rgb(226,230,236));g.is_shadow_catcher=True
        MOOD['x']=((236,232,226),1.9,(-7,-8,8),(150,166,190),(206,206,206),.62);lightup('x');look(trans=True);s=C.scene;s.render.resolution_x,s.render.resolution_y=800,480;bpy.context.view_layer.update()
        P=[W2C(s,s.camera,Vector((a,y+b,zz+c))) for a in(x0-.3,x1+.3) for b in(-.9,.9) for c in(z0,z1)];u0,u1=min(q.x for q in P),max(q.x for q in P);v0,v1=min(q.y for q in P),max(q.y for q in P);u0,v0=max(0,u0),max(0,v0);u1,v1=min(1,u1),min(1,v1);A=[math.floor(u0*400)/400,math.floor(v0*240)/240,math.ceil(u1*400)/400,math.ceil(v1*240)/240]
        shot(p,800,480,spp,True,0,A);json.dump(dict(x=round(A[0]*400)-200,y=240-round(A[3]*240),w=round((A[2]-A[0])*400),h=round((A[3]-A[1])*240),n=n,ppm=400*LENS/36/(y-CAM[1])),open(f'{out}/{name}.json','w'));print(f'@{name} {k} {time.time()-t:.0f}',flush=True)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);spp=int(os.environ.get('SPP','40'))
    for a in sys.argv[2:] or list(TH)+list(Z):
        try:render(out,a,spp)
        except Exception as e:import traceback;print('@FAIL',a,repr(e),[(q.name,q.lineno) for q in traceback.extract_tb(e.__traceback__)][-3:],flush=True)
