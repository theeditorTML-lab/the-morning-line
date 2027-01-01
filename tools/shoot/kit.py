"""a model town, its people, and a camera. metres; z up; people face -y"""
import bpy,numpy as np,math,random,os
from mathutils import Vector
from skimage import measure
C=bpy.context
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);MESH.clear();MAT.clear()
MESH={};MAT={}
def mat(v,rough=.8,metal=0,emit=0,noise=0,scale=8,bump=0,attr=False):
    key=(v,rough,metal,emit,noise,scale,bump,attr)
    if key in MAT:return MAT[key]
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'] if 'Principled BSDF' in n else n[0]
    c=(v/255)**2.2;b.inputs['Base Color'].default_value=(c,c,c,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if emit:b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=emit
    if attr:
        a=n.new('ShaderNodeVertexColor');a.layer_name='Col';l.new(a.outputs[0],b.inputs['Base Color'])
    if noise or bump:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=6;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],t.inputs['Vector'])
        if noise and not attr:
            r=n.new('ShaderNodeValToRGB');lo=((v*(1-noise))/255)**2.2;hi=(min(255,v*(1+noise))/255)**2.2;r.color_ramp.elements[0].color=(lo,lo,lo,1);r.color_ramp.elements[1].color=(hi,hi,hi,1);r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.65;l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
        if bump:
            u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.05;l.new(t.outputs[0],u.inputs['Height']);l.new(u.outputs[0],b.inputs['Normal'])
    MAT[key]=m;return m
def M(v):return v if not isinstance(v,(int,float)) else mat(v)
def ob(me,loc=(0,0,0),rot=0,s=1,m=None):
    o=bpy.data.objects.new('o',me);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot if isinstance(rot,tuple) else (0,0,rot);o.scale=s if isinstance(s,tuple) else (s,s,s)
    if m is not None:
        if not me.materials:me.materials.append(M(m))
        else:o.material_slots[0].link='OBJECT';o.material_slots[0].material=M(m)
    return o
def _me(name,make):
    if name not in MESH:MESH[name]=make()
    return MESH[name]
def pyd(V,F,smooth=False):
    me=bpy.data.meshes.new('x');me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]);me.update()
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return me
def box(x,y,z,w,d,h,v=120,rot=0,bev=0):
    """x,y centre, z bottom"""
    me=_me(('box',bev),lambda:pyd([(a,b,c) for a in(-.5,.5) for b in(-.5,.5) for c in(0,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]));o=ob(me.copy(),(x,y,z),rot,(w,d,h),v)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2
        for i in range(3):pass
        o.data.transform(__import__('mathutils').Matrix.Diagonal((w,d,h,1)));o.scale=(1,1,1)
    return o
def cyl(x,y,z,r,h,v=120,r2=None,rot=0,n=24,cap=True):
    r2=r if r2 is None else r2;V=[];F=[]
    for i in range(n):
        a=i*2*math.pi/n;V+=[(r*math.cos(a),r*math.sin(a),0),(r2*math.cos(a),r2*math.sin(a),h)]
    for i in range(n):j=(i+1)%n;F.append((2*i,2*j,2*j+1,2*i+1))
    if cap:F+=[tuple(2*i+1 for i in range(n)),tuple(2*i for i in range(n))[::-1]]
    me=pyd(V,F);o=ob(me,(x,y,z),rot,1,v);
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    return o
def rod(a,b,r,v=60,n=10):
    a,b=Vector(a),Vector(b);d=b-a;o=cyl(*a,r,d.length,v,n=n);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return o
def ball(x,y,z,r,v=120,s=(1,1,1)):
    def mk():
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=1);o=C.object;me=o.data;bpy.data.objects.remove(o);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return me
    return ob(_me('ball',mk).copy(),(x,y,z),0,(r*s[0],r*s[1],r*s[2]),v)
def quad(V,v,emit=None):return ob(pyd(V,[tuple(range(len(V)))]),m=v)
def prism(P,y0,y1,v,rot=0,loc=(0,0,0)):
    """a flat outline in x,z pushed from y0 to y1"""
    n=len(P);V=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P];F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)];return ob(pyd(V,F),loc,rot,1,v)
# ---------- soft shapes: distance fields, then a skin
def el(p,c,r):
    q=(p-np.array(c,np.float32))/np.array(r,np.float32);k0=np.sqrt((q*q).sum(-1));return (k0-1)*min(r)
def cap(p,a,b,r1,r2=None):
    r2=r1 if r2 is None else r2;a=np.array(a,np.float32);b=np.array(b,np.float32);d=b-a;h=np.clip(((p-a)@d)/max(1e-9,d@d),0,1);return np.sqrt((((p-a)-h[...,None]*d)**2).sum(-1))-(r1+(r2-r1)*h)
def su(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def ss(a,b,k):return -su(-a,b,k)
def skin(fn,lo,hi,res,col):
    ax=[np.arange(lo[i],hi[i]+res,res,dtype=np.float32) for i in range(3)];p=np.stack(np.meshgrid(*ax,indexing='ij'),-1);f=fn(p);V,F,_,_=measure.marching_cubes(f,0,spacing=(res,)*3);V=V+np.array(lo);me=pyd(V,F[:,::-1],True);g=col(V.astype(np.float32));a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');c=(np.clip(g,0,255)/255)**2.2;a.data.foreach_set('color',np.stack([c,c,c,np.ones_like(c)],1).astype(np.float32).ravel());me.materials.append(mat(0,.75,attr=True));return me
def head(sex='m',skin_=196,hair=50,hat=None,beard=0,mous=0,old=0,fat=0,res=.0045,look=0,frown=0,mouth=0,hatv=45,glasses=0,scarfv=110,seed=0,hs='bun'):
    """head centre at 0,0,0"""
    w=1+.12*fat;fem=sex=='f'
    def face(p):
        d=el(p,(0,.012,.03),(.076,.097,.094));d=su(d,el(p,(0,-.028,-.032),(.060*w if not fem else .054,.068,.084 if not fem else .078)),.03);d=su(d,el(p,(0,-.050,-.086),(.036*w if not fem else .030,.036,.028)),.035)
        for s in(-1,1):
            d=su(d,el(p,(s*.043,-.062,-.022),(.022*w,.02,.024)),.02);d=su(d,cap(p,(s*.012,-.094,.034+(-.004*frown)),(s*.046,-.080,.034+.006*frown),.0095 if not fem else .0048),.012)
            d=ss(d,el(p,(s*.031,-.105,.010),(.020,.021,.014)),.012)
            d=np.minimum(d,el(p,(s*.031,-.0755-(.0015 if fem else 0),.010),(.0150,.0150,.0150)));d=su(d,cap(p,(s*.018,-.0895,.0185),(s*.044,-.0835,.0175),.0042),.004);d=su(d,cap(p,(s*.020,-.0880,.0015),(s*.042,-.083,.0025),.0032),.005)
            d=su(d,el(p,(s*.078,.012,.002),(.008,.018,.028)),.008);d=su(d,el(p,(s*.012,-.107,-.030),(.009,.010,.008)) if not fem else el(p,(s*.009,-.100,-.029),(.006,.008,.006)),.006)
        d=su(d,cap(p,(0,-.092,.022),(0,-.119,-.024),.0075,.0125),.012) if not fem else su(d,cap(p,(0,-.090,.018),(0,-.1105,-.024),.0055,.0085),.010)
        z=-.060;q=mouth*.0062
        for s in(-1,1):d=su(d,cap(p,(0,-.0955,z+.004),(s*.021,-.0895,z+.004+q),.0055,.0040),.006);d=su(d,cap(p,(0,-.0945,z-.008),(s*.017,-.0890,z-.007+q*.8),.0065,.0045),.006)
        for s in(-1,1):d=ss(d,cap(p,(0,-.1045,z-.002),(s*.026,-.0945,z-.001+q*1.1),.0034,.0028),.003)
        if old:
            for s in(-1,1):d=ss(d,cap(p,(s*.022,-.105,-.030),(s*.034,-.092,-.066),.003),.008);d=ss(d,cap(p,(s*.022,-.099,-.006),(s*.042,-.089,-.008),.002),.006)
            for q in(.055,.068):d=ss(d,cap(p,(-.035,-.096,q),(.035,-.096,q),.0022),.006)
        d=su(d,cap(p,(0,.012,-.09),(0,.022,-.19),.050*(w if not fem else .85),.056*(w if not fem else .85)),.02);return d
    def hr(p):
        if hair is None:return np.full(p.shape[:-1],9.,np.float32)
        n=.0012*np.sin(p[...,0]*300+4*np.sin(p[...,2]*50));t=.008 if not fem else .014;d=el(p,(0,.018,.036),(.078+t,.100+t,.094+t))+n
        cut=(p[...,1]+.058+.35*np.clip(.055-p[...,2],-.03,1)*1.0) if not fem else (p[...,1]+.088-1.25*np.clip(.088-p[...,2],0,.055)+(.35*np.abs(p[...,0]-.02) if hs in('bob','long') else 0));d=np.maximum(d,-cut);d=np.maximum(d,(-.035 if not fem else -.09)-p[...,2])
        if fem and hs=='bun':d=su(d,el(p,(0,.10,-.035),(.05,.045,.045)),.03)
        if fem and hs=='top':d=su(d,el(p,(0,.03,.150),(.050,.050,.042)),.02)
        if fem and hs in('bob','long'):
            z0=-.085 if hs=='bob' else -.165;q=el(p,(0,.022,.0 if hs=='bob' else -.03),(.105,.112,.125 if hs=='bob' else .165))+n*2;i=el(p,(0,-.10,-.02),(.066,.115,.105 if hs=='bob' else .20));q=np.maximum(np.maximum(q,-i),z0-p[...,2]);d=su(d,np.maximum(q,p[...,2]-.10),.02)
        return d
    def bd(p):
        d=np.full(p.shape[:-1],9.,np.float32);n=.0012*np.sin(p[...,0]*300+3*np.sin(p[...,2]*70))
        if beard:d=np.maximum(el(p,(0,-.048,-.082),(.060,.055,.058))+n,p[...,2]+.030+np.clip(.045-np.abs(p[...,0]),0,1)*.9)
        if mous:
            for s in(-1,1):d=np.minimum(d,cap(p,(s*.003,-.108,-.044),(s*.030,-.094,-.052),.0085,.004)+n)
        return d
    def ht(p):
        x,y,z=p[...,0],p[...,1]-.012,p[...,2];r=np.sqrt((x/.86)**2+y*y);d=np.full(x.shape,9.,np.float32)
        if hat=='fedora':d=np.maximum(np.sqrt((x/.88)**2+y*y)-(.103-.10*np.clip(z-.06,0,1)),np.abs(z-.105)-.052);d=su(d,np.maximum(r-.158,np.abs(z-.057-.35*np.maximum(0,np.abs(x)-.08)+.10*np.maximum(0,-y-.06))-.0045),.008);d=ss(d,cap(p,(0,-.06,.170),(0,.08,.170),.022),.02)
        if hat=='cap':d=np.maximum(el(p,(0,.012,.078),(.112,.128,.040)),-z+.045);d=su(d,np.maximum(el(p,(0,-.10,.056),(.075,.062,.010)),y+.03),.008)
        if hat=='officer':d=np.maximum(np.sqrt((x/.9)**2+y*y)-.100,np.abs(z-.078)-.022);d=su(d,np.maximum(el(p,(0,-.012,.125),(.135,.135,.028)),-9),.022);d=su(d,np.maximum(el(p,(0,-.108,.054),(.072,.052,.008)),y+.05),.006);d=np.minimum(d,el(p,(0,-.128,.118),(.014,.006,.016)))
        if hat=='helmet':d=np.maximum(el(p,(0,.010,.048),(.112,.128,.108)),-z+.045);d=su(d,np.maximum(r-.158,np.abs(z-.046+.28*np.maximum(0,r-.11))-.005),.014)
        if hat=='top':d=np.maximum(np.sqrt((x/.88)**2+y*y)-.098,np.abs(z-.150)-.100);d=np.minimum(d,np.maximum(r-.140,np.abs(z-.055)-.005))
        if hat=='bowler':d=np.maximum(el(p,(0,.012,.062),(.094,.108,.092)),-z+.06);d=np.minimum(d,np.maximum(r-.138,np.abs(z-.060-.5*np.maximum(0,np.abs(x)-.09))-.005))
        if hat=='scarf':
            o=el(p,(0,.018,.008),(.100,.118,.128))+.002*np.sin(p[...,2]*160+p[...,1]*90);i=el(p,(0,-.10,-.012),(.066,.10,.094));d=np.maximum(o,-i);d=su(d,el(p,(0,-.045,-.135),(.028,.026,.03)),.02)
        if hat=='nurse':d=np.maximum(el(p,(0,.02,.06),(.098,.115,.095)),-(z-.075+.5*y*0));d=np.minimum(d,np.maximum(el(p,(0,.10,-.01),(.09,.05,.12)),-9))
        return d
    f=lambda p:np.minimum(np.minimum(face(p),hr(p)),np.minimum(bd(p),ht(p)) )
    def col(V):
        a=np.stack([face(V),hr(V),bd(V),ht(V)],1);k=np.argmin(a,1);x,y,z=V.T;g=np.full(len(V),float(skin_));g-=26*np.exp(-((np.abs(x)-.045)/.02)**2-((z+.03)/.03)**2)*(y<-.03)*.5
        zc=-.062+mouth*.0062*(np.abs(x)/.021)**1.5;lip=(np.exp(-(x/.022)**4-((z-zc)/.0080)**2)*(y<-.078));sl=np.exp(-(x/.027)**6-((z-zc-.0005)/.0022)**2)*(y<-.075);g+=((70 if fem else 135)-g)*lip*(.85 if fem else .5);g+=(40-g)*sl*.8
        for s in(-1,1):
            e=np.sqrt((x-s*.031)**2+(y+.0755+(.0015 if fem else 0))**2+(z-.010)**2);eye=(e<.0157)&(y<-.078);g[eye]=222;r=np.sqrt((x-s*.031-look*.004)**2+(z-.0095)**2);g[eye&(r<(.0078 if fem else .0068))]=22;b_=np.exp(-((x-s*.031)/.019)**4-((z-.0365-.10*frown*(np.abs(x)-.03))/(.0050 if fem else .0072))**2)*(y<-.06);bc=min(110,(hair if hair is not None else 90)) if (hair or 90)<140 else hair-60;g+=(bc-g)*b_*.92;l_=np.exp(-((x-s*.031)/.016)**4-((z-.0180)/.0030)**2)*(y<-.075);g+=(34-g)*l_*.85
        g[k==1]=hair if hair is not None else 0;g[k==2]=(hair if hair is not None else 90);g[k==3]=scarfv if hat=='scarf' else 236 if hat=='nurse' else hatv
        if hat in('fedora','top','bowler'):g[(k==3)&(z>.062)&(z<.085)]*=.45
        if hat=='officer':g[(k==3)&(z>.06)&(z<.098)]*=.6;g[(k==3)&(z<.062)]=16;g[(k==3)&(y<-.118)&(np.abs(x)<.018)&(np.abs(z-.118)<.022)]=225
        return g
    lo=(-.17,-.18,-.17);hi=(.17,.19,.27 if hat=='top' else .19);return skin(f,lo,hi,res,col)
def person(sex='m',h=1.75,coat=60,trous=45,arms='down',step=0,skirt=None,res=.014,seed=0,belt=False,lapel=True,shirt=215,open_=True,tie=True,hd=None,lean=0,fat=0,apron=None,boots=25,cape=0,**kw):
    """arms: down up wave carry pocket fold salute | step 0..1"""
    fem=sex=='f';tie=tie and not fem;rng=np.random.default_rng(seed);skirt=fem if skirt is None else skirt;ph=rng.uniform(0,6);s=h/1.75;W=1+.35*fat
    hem=.42 if skirt else .60;hemw=(.24 if skirt else .20)
    def body(p):
        x,y,z=p[...,0],p[...,1],p[...,2];a=np.interp(z,[hem,.80,1.02,1.25,1.40,1.47],[hemw,.185,.160 if fem else .168,.172 if fem else .190,.150 if fem else .172,.075]).astype(np.float32)*np.where((z<1.3)&(z>.7),W,1);b=np.interp(z,[hem,.80,1.02,1.25,1.40,1.47],[hemw*.80,.135,.118,.128,.105,.08]).astype(np.float32)*np.where((z<1.35)&(z>.7),W**1.5,1)
        th=np.arctan2(y,x);fo=np.clip((1.0-z)/.5,0,1)*.014*np.sin(th*9+ph+2*np.sin(z*5));k=np.sqrt((x/(a+fo))**2+(y/(b+fo))**2);d=(k-1)*np.minimum(a,b);d=np.maximum(d,hem-z);d=np.maximum(d,z-1.49);return d+.0035*np.sin(z*46+3*np.sin(th*2+ph))*np.exp(-((z-1.05)/.14)**2)
    sh=[(-.165,.005,1.372),(.165,.005,1.372)];sw=step*.12
    def A(i):
        s_=1 if i else -1;S=np.array(sh[i]);
        m=arms if isinstance(arms,str) else arms[i]
        if not isinstance(m,str):return S,S+np.array(m[0]),S+np.array(m[1])
        if m=='down':return S,S+[s_*.045,.02-s_*sw*.6,-.29],S+[s_*.05,-.03-s_*sw*1.6,-.55]
        if m=='up':return S,S+[s_*.10,-.05,.24],S+[s_*.06,-.10,.52]
        if m=='wave':return S,S+[s_*.22,-.05,.10],S+[s_*.20,-.10,.37]
        if m=='carry':return S,S+[s_*.05,-.06,-.27],S+[-s_*.02,-.29,-.20]
        if m=='pocket':return S,S+[s_*.085,.05,-.26],S+[s_*.00,-.08,-.46]
        if m=='fold':return S,S+[s_*.06,-.05,-.26],S+[-s_*.13,-.17,-.24]
        if m=='salute':return S,S+[s_*.20,-.10,-.02],S+[-s_*.07,-.13,.245]
        if m=='point':return S,S+[s_*.08,-.24,-.03],S+[s_*.08,-.52,.04]
        if m=='hold':return S,S+[s_*.05,-.10,-.24],S+[-s_*.06,-.26,-.03]
    def arm(p,i):
        a,b,c=A(i);return su(cap(p,a,b,.066,.054),cap(p,b,c,.054,.046),.02)
    def hand(p,i):
        a,b,c=A(i);d=(c-b)/np.linalg.norm(c-b);return su(cap(p,c,c+d*.05,.030,.034),cap(p,c+d*.05,c+d*.11,.030,.018),.02)
    def leg(p):
        d=9.
        for i,q in((0,-1),(1,1)):
            f=q*step*.22;k=(q*.085,-f*.45,.50);t=(q*.088,-f+.02+(.10*step if q<0 else 0),.09+(.05*step if q<0 else 0));d=np.minimum(d,cap(p,(q*.08,0,.88),k,.085,.062));d=np.minimum(d,cap(p,k,t,.060,.046))
        return d
    def shoe(p):
        d=9.
        for q in(-1,1):
            f=q*step*.22;y0=-f+.02+(.10*step if q<0 else 0);z0=.045+(.05*step if q<0 else 0);d=np.minimum(d,cap(p,(q*.09,y0+.04,z0),(q*.10,y0-.14,z0-.01),.045,.038))
        return d
    if belt=='sam':pass
    col_=lambda p:np.maximum(el(p,(0,.012,1.455),(.105,.105,.055)),-el(p,(0,-.03,1.50),(.075,.09,.06)))
    parts=[body,lambda p:arm(p,0),lambda p:arm(p,1),lambda p:np.minimum(hand(p,0),hand(p,1)),leg,shoe]
    def f(p):
        d=body(p);d=su(d,arm(p,0),.05);d=su(d,arm(p,1),.05);d=su(d,col_(p),.012);d=np.minimum(d,np.minimum(hand(p,0),hand(p,1)));return np.minimum(d,np.minimum(leg(p),shoe(p)))
    def col(V):
        a=np.stack([q(V) for q in parts],1);k=np.argmin(a,1);x,y,z=V.T;g=np.full(len(V),float(coat));g[k==3]=kw.get('hand',190);g[k==4]=trous;g[k==5]=boots;fr=(y<-.03)&(k<1)
        if lapel:
            v=fr&(z>1.16)&(np.abs(x)<(z-1.16)*.30);g[v]=shirt;t=fr&(z>1.12)&(np.abs(x)<.016+.02*np.clip((1.40-z),0,.2));g[t&v]=30 if tie else shirt;e=fr&(z>1.10)&(np.abs(np.abs(x)-(z-1.16)*.30)<.010);g[e]*=.55
        if open_:g[fr&(np.abs(x-.012)<.006)&(z<1.16)]*=.4;[g.__setitem__(fr&((x-.035)**2+(z-q)**2<.013**2),min(255,coat*.35+(170 if belt else 0))) for q in(1.10,.98,.86)]
        if belt:g[(k<1)&(np.abs(z-1.0)<.026)]=24;g[fr&(np.abs(z-1.0)<.026)&(np.abs(x)<.03)]=200;g[(k<1)&(np.abs((z-1.2)-(x*1.7))<.030)&(z>1.0)&(y<0)]=26
        if apron is not None:g[fr&(np.abs(x)<.15)&(z<1.12)]=apron
        return g
    key=('p',sex,coat,trous,str(arms),step,skirt,res,seed,belt,lapel,shirt,open_,tie,fat,apron,boots)
    ez=2.05 if ('up' in str(arms) or 'wave' in str(arms)) else 1.56;return _me(key,lambda:skin(f,(-.52,-.62 if ('point' in str(arms)) else -.42,-.02),(.52,.36,ez),res,col))
HEADS={}
def folk(x,y,rot=0,z=0,h=1.75,res=.016,hres=.0075,tilt=0,nod=0,turn=0,lean=0,sex='m',head_={},**kw):
    b=person(sex=sex,res=res,**kw);k=(sex,hres,tuple(sorted(head_.items())));hm=_me(('h',)+k,lambda:head(sex=sex,res=hres,**head_));s=h/1.75;o=ob(b,(x,y,z),(lean,0,rot),s);q=ob(hm,(0,-.016,1.612),(nod,tilt,turn),1.10);q.parent=o;return o
def crowd(pts,seed=0,face=0,jit=.35,signs=0,mix='city',res=.022,hres=.010,arms=('down','pocket','down','fold'),step=0,z=0,signv=225):
    r=random.Random(seed);out=[]
    for i,(x,y) in enumerate(pts):
        fem=r.random()<(.35 if mix!='army' else 0);sd=r.randrange(4)
        if mix=='army':o=folk(x,y,face+r.uniform(-.05,.05),z=z,coat=88,trous=80,belt=True,lapel=False,arms='down',step=step,res=res,hres=hres,head_=dict(hat='helmet',hatv=74,hair=40,skin_=r.choice((180,196))),seed=sd)
        else:
            a=r.choice(arms);sg=signs and r.random()<signs
            if sg:a='hold'
            hd=dict(hat='scarf',scarfv=r.choice((70,130,185)),skin_=200) if fem and r.random()<.6 else dict(hair=r.choice((35,70,120)),skin_=202,hat=None if r.random()<.6 else 'bowler',hatv=60) if fem else dict(hat=r.choice(('cap','cap','fedora','cap',None)),hatv=r.choice((40,70,100)),hair=r.choice((30,60,140)),skin_=r.choice((180,195,205)),mous=int(r.random()<.35))
            o=folk(x,y,face+r.uniform(-jit,jit),z=z,h=r.uniform(1.6,1.84) if not fem else r.uniform(1.55,1.7),sex='f' if fem else 'm',coat=r.choice((34,52,72,96,120)),trous=r.choice((36,50)),arms=a,step=step*r.choice((0.6,1,.8)),res=res,hres=hres,head_=hd,seed=sd,nod=r.uniform(-.1,.12),turn=r.uniform(-.4,.4))
            if sg:sign(x,y,z,r,face,signv)
        out.append(o)
    return out
def sign(x,y,z=0,r=random,face=0,v=225,w=.9,hh=.55):
    e=Vector((0,-.30,0));e.rotate(__import__('mathutils').Euler((0,0,face)));px,py=x+e.x,y+e.y;t=r.uniform(-.08,.08);H=2.25+r.uniform(0,.35);rod((px,py,z+1.1),(px+t,py,z+H+.5),.018,90);o=box(px+t,py,z+H,w,.02,hh,v,rot=face)
    for k in range(3):
        q=box(0,0,0,(.78-.2*(k==2))*w,.012,.075*hh/.55,28);q.parent=o;q.scale=((.78-.22*(k==2)),.9,.13);q.location=(0,-.4,.72-k*.26)
# ---------- town
def ground(v=150,snow=False,cob=False,size=120):
    o=quad([(-size,-size,0),(size,-size,0),(size,size,0),(-size,size,0)],mat(v,.95,noise=.16 if not cob else .28,scale=1.3 if not cob else 5,bump=.6 if snow else .5));return o
def window_(x,y,z,w,h,lit=False,frame=190,glass=18):
    box(x,y-.03,z,w+.14,.08,h+.16,frame);box(x,y-.06,z+.07,w,.07,h,mat(250,emit=2.2) if lit else mat(glass,.12));box(x,y-.105,z+.07,.04,.03,h,frame);box(x,y-.105,z+.07+h*.55,w,.03,.04,frame);box(x,y-.10,z-.04,w+.26,.22,.07,frame-25)
def house(x,y,w=7,d=7,fl=3,v=130,roof=60,rot=0,seed=0,shop=None,lit=.15,snow=False):
    r=random.Random(seed*77+3);h=fl*3.0+.6;n0=set(C.scene.collection.objects);box(x,y+d/2,0,w,d,h,mat(v,.92,noise=.10,scale=2,bump=.25));box(x,y+d/2-.08,h-.25,w+.3,d+.3,.25,v-30);nw=max(2,int(w/1.9))
    for f in range(fl):
        for i in range(nw):
            X=x-w/2+(i+.5)*w/nw
            if f==0 and (shop or i==nw//2):continue
            window_(X,y,f*3.0+1.0,.85,1.45,lit=r.random()<lit,frame=min(230,v+55))
    if shop:
        box(x,y-.05,.5,w*.86,.12,1.9,mat(24,.1));box(x,y-.10,.0,w*.9,.2,.5,45);box(x,y-.14,2.5,w*.92,.2,.55,shop);[box(x-w*.43+i*w*.86/4,y-.12,.5,.07,.1,1.9,40) for i in range(5)]
    else:box(x-w/2+(nw//2+.5)*w/nw,y-.06,0,1.0,.14,2.2,38);box(x-w/2+(nw//2+.5)*w/nw,y-.2,0,1.4,.4,.14,v+20)
    k=r.choice((2.2,2.8,1.8));q=235 if snow else roof;prism([(-w/2-.3,0),(w/2+.3,0),(0,k)] if r.random()<.6 else [(-w/2-.3,0),(w/2+.3,0),(w/2-1,k),(-w/2+1,k)],0,d,q,loc=(x,y,h));box(x+w*.25,y+d*.4,h+.4,.7,.7,k+.7,v-40);box(x+w*.25,y+d*.4,h+k+1.1,.85,.85,.15,v-20)
    if rot:
        p=bpy.data.objects.new('e',None);C.scene.collection.objects.link(p);p.location=(x,y,0)
        for o in set(C.scene.collection.objects)-n0-{p}:
            if o.parent is None:o.parent=p;o.location=(o.location.x-x,o.location.y-y,o.location.z)
        p.rotation_euler=(0,0,rot)
def street(y=8,x0=-24,x1=24,seed=1,fl=(2,4),snow=False,lit=.12,shops=.3):
    r=random.Random(seed);x=x0;i=0
    while x<x1:w=r.uniform(5,8.5);house(x+w/2,y+r.uniform(0,.5),w,7,r.randint(*fl),r.choice((95,120,145,165)),r.choice((45,60,75)),seed=seed*31+i,shop=r.choice((60,180,40)) if r.random()<shops else None,lit=lit,snow=snow);x+=w;i+=1
def palace(x=0,y=20,s=1,v=205,flag=True):
    W=26*s;box(x,y+5*s,0,W,10*s,8*s,mat(v,.9,noise=.06,scale=1));[box(x,y-(3-i)*.5*s,0,W+2*s-(i*.6)*s,2.4*s,.28*s*(i+1),v+15) for i in range(4)]
    for i in range(8):
        X=x-W*.42+i*W*.84/7;cyl(X,y-.8*s,1.1*s,.55*s,6.2*s,v+25,.47*s);box(X,y-.8*s,7.3*s,1.35*s,1.35*s,.3*s,v+25);box(X,y-.8*s,1.0*s,1.35*s,1.35*s,.2*s,v+25)
    for i in range(7):box(x-W*.42+(i+.5)*W*.84/7,y-.05,1.3*s,1.3*s,.2,4.2*s,mat(20,.2))
    box(x,y+.4*s,7.6*s,W+1*s,3.4*s,1.0*s,v+15);prism([(-W/2-.5*s,0),(W/2+.5*s,0),(0,3.6*s)],-1.3*s,2*s,v+10,loc=(x,y,8.6*s));prism([(-W/2+2*s,.4*s),(W/2-2*s,.4*s),(0,3.0*s)],-1.36*s,-1.3*s,v-30,loc=(x,y,8.6*s));cyl(x,y+6*s,8*s,4.6*s,3*s,v);ball(x,y+6*s,11*s,4.6*s,95,(1,1,.95));rod((x,y+6*s,15*s),(x,y+6*s,19*s),.09*s,40)
def lamp(x,y,on=False):
    rod((x,y,0),(x,y,3.6),.06,28);cyl(x,y,0,.16,.5,28);cyl(x,y,3.6,.10,.42,mat(255,emit=14) if on else 200,.2,n=6);cyl(x,y,4.02,.24,.2,28,.03,n=6)
def flag(x,y,z,w=1.2,h=2.6,v=60,seed=0,badge=True,rot=0):
    n,m=24,20;V=[];F=[]
    for j in range(m+1):
        for i in range(n+1):u=i/n;t=j/m;V.append(((u-.5)*w,.10*t*math.sin(u*9+seed+t*2),-t*h))
    for j in range(m):
        for i in range(n):a=j*(n+1)+i;F.append((a,a+1,a+n+2,a+n+1))
    ob(pyd(V,F,True),(x,y,z),rot,1,mat(v,.7));rod((x-w/2-.1,y,z),(x+w/2+.1,y,z),.03,160)
    if badge:q_=min(w,h*1.3)*.27;o=cyl(x,y-.13,z-h*.45,q_,.01,225);o.rotation_euler=(math.pi/2,0,rot);o=cyl(x,y-.142,z-h*.45,q_*.74,.01,v);o.rotation_euler=(math.pi/2,0,rot)
def tram(x,y,rot=0,v=120):
    n0=set(C.scene.collection.objects);L=8.6;box(0,0,.55,L,2.3,1.05,v,bev=.05);box(0,0,1.6,L,2.3,.08,200);box(0,0,2.75,L+.3,2.5,.22,60,bev=.06);box(0,0,2.95,L-1.2,1.7,.3,75,bev=.06);box(0,0,1.65,L-.5,2.0,1.1,mat(26,.1))
    for i in range(9):[box(-L/2+.12+i*(L-.24)/8,q*1.1,1.6,.14,.1,1.2,v+30) for q in(-1,1)]
    for q in(-1,1):box(0,q*1.17,1.05,L*.8,.02,.06,210);[box(q*(L/2-.05),k*.8,1.6,.12,.14,1.2,v+30) for k in(-1,0,1)];o=cyl(q*(L/2+.02),0,1.05,.17,.1,235);o.rotation_euler=(0,q*math.pi/2,0)
    for k in(-2.5,-1.5,1.5,2.5):
        for q in(-.75,.75):o=cyl(k,q+.05,.36,.36,.1,30);o.rotation_euler=(math.pi/2,0,0)
    rod((0,0,3.2),(-1.4,0,5.2),.03,40);_grp(n0,x,y,0,rot)
def _grp(n0,x,y,z,rot,s=1):
    p=bpy.data.objects.new('e',None);C.scene.collection.objects.link(p)
    for o in set(C.scene.collection.objects)-n0-{p}:
        if o.parent is None:o.parent=p
    p.location=(x,y,z);p.rotation_euler=rot if isinstance(rot,tuple) else (0,0,rot);p.scale=(s,s,s);return p
def grp(fn,x=0,y=0,z=0,rot=0,s=1):
    n0=set(C.scene.collection.objects);fn();return _grp(n0,x,y,z,rot,s)
def tank(x,y,rot=0,v=92):
    def f():
        mt=mat(v,.6,noise=.15,scale=3);dk=34
        for q in(-1,1):
            P=[(-2.7,.75),(-2.2,.1),(2.0,.1),(2.7,.7),(2.4,1.05),(-2.4,1.05)];prism(P,-.26,.26,dk,loc=(0,q*1.15,0))
            for i in range(6):o=cyl(-2.0+i*.8,q*1.15-(.31),.42,.34,.62,v-20);o.rotation_euler=(-math.pi/2,0,0)
            for i in range(26):
                t=i/26;X=-2.6+t*5.1;box(X,q*1.15,1.04,.09,.58,.05,50)
            prism([(-2.8,1.1),(2.9,1.1),(2.9,1.18),(-2.8,1.18)],-.36,.36,mt,loc=(0,q*1.15,0))
        prism([(-2.5,.5),(2.2,.4),(2.75,.8),(1.7,1.55),(-2.4,1.55)],-.85,.85,mt);cyl(-.2,0,1.5,1.0,.75,mt,.82,n=20);box(.7,0,1.65,.6,.7,.5,mt,bev=.08);rod((.8,0,1.92),(3.5,0,2.05),.095,v-15,16);rod((3.2,0,2.035),(3.55,0,2.053),.13,v-30,16);cyl(-.45,.3,2.25,.36,.12,v-10);box(1.9,.35,1.05,.5,.35,.2,18);box(-2.0,0,1.55,.9,1.4,.3,v-25)
    return grp(f,x,y,0,rot)
def car(x,y,rot=0,v=24):
    def f():
        g=mat(v,.18);prism([(-2.1,.45),(2.0,.45),(2.05,1.0),(.75,1.12),(.45,1.75),(-1.3,1.78),(-1.85,1.1),(-2.1,1.0)],-.72,.72,g);prism([(-1.2,1.15),(.62,1.15),(.40,1.66),(-1.15,1.68)],-.735,.735,mat(150,.1))
        for i in(-.35,):box(i,0,1.1,.07,1.5,.6,g)
        for X in(-1.35,1.35):
            for q in(-.72,.72):o=cyl(X,q+.1,.42,.42,.2,20);o.rotation_euler=(math.pi/2,0,0);o=cyl(X,q+.12 if q>0 else q-.02,.42,.22,.12,190);o.rotation_euler=(math.pi/2,0,0);prism([(X-.6,.5),(X-.45,.88),(X,1.0),(X+.45,.88),(X+.6,.5),(X+.5,.5),(X,.92),(X-.5,.5)],q-.18,q+.18,g)
        for q in(-.5,.5):ball(2.08,q,.95,.16,235)
        box(2.05,0,.5,.1,.6,.55,190);box(2.25,0,.42,.06,1.7,.12,200)
    return grp(f,x,y,0,rot)
def train(x,y,rot=0,cars=2,smoke=True):
    def f():
        o=cyl(-1.6,0,2.0,.85,5.2,mat(30,.35));o.rotation_euler=(0,math.pi/2,0);o=cyl(3.6,0,2.0,.80,.12,55);o.rotation_euler=(0,math.pi/2,0);cyl(2.8,0,2.7,.24,.9,26,.32);ball(.8,0,2.85,.36,40);cyl(-.4,0,2.7,.2,.5,150);box(-2.6,0,1.2,2.2,2.5,2.4,34);box(-2.7,0,3.6,2.8,2.8,.15,46);box(-2.6,0,2.4,1.1,2.54,.8,mat(140,.2));box(.8,0,1.0,6.6,2.3,.18,50);ball(3.72,0,2.95,.2,mat(255,emit=8))
        for X,r_ in((-2.4,.5),(-1.0,.72),(.6,.72),(2.2,.72),(3.3,.42)):
            for q in(-1.0,1.0):o=cyl(X,q+.08,r_,r_,.16,28);o.rotation_euler=(math.pi/2,0,0);o=cyl(X,-1.12,r_,r_*.8,.02,120);o.rotation_euler=(math.pi/2,0,0)
        rod((-1.0,-1.2,.6),(2.2,-1.2,.6),.07,170);prism([(3.6,.3),(4.4,.2),(3.6,1.0)],-1.1,1.1,40)
        for c in range(cars):
            X=-9.2-c*10.4;box(X,0,.9,9.8,2.6,1.2,95);box(X,0,2.1,9.8,2.6,1.3,110);box(X,0,3.4,10,2.8,.25,60)
            for i in range(9):box(X-4.3+i*1.08,0,2.25,.72,2.66,.85,mat(200,.15,emit=.5))
            for q in(-3.5,3.5):o=cyl(X+q,-1.0,.45,.45,2,30);o.rotation_euler=(-math.pi/2,0,0)
        box(-14,-1,0,80,.08,.14,130);box(-14,1,0,80,.08,.14,130);[box(-40+i*1.0,0,-.02,.25,3,.1,50) for i in range(60)]
    return grp(f,x,y,0,rot)
def smoke(x,y,z,n=14,s=1.,v=110,dx=.5,dens=.9,seed=0,up=1.):
    r=random.Random(seed)
    m=bpy.data.materials.new('s');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');p=nt.nodes.new('ShaderNodeVolumePrincipled');c=(v/255)**2.2;p.inputs['Color'].default_value=(c,c,c,1);t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.7/s;t.inputs['Detail'].default_value=5;mt=nt.nodes.new('ShaderNodeMapRange');mt.inputs[1].default_value=.42;mt.inputs[2].default_value=.62;mt.inputs[3].default_value=0;mt.inputs[4].default_value=dens*2/s;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],t.inputs['Vector']);nt.links.new(t.outputs[0],mt.inputs[0]);nt.links.new(mt.outputs[0],p.inputs['Density']);nt.links.new(p.outputs[0],o.inputs['Volume'])
    mb=bpy.data.metaballs.new('mb');mb.resolution=.35*s;mb.render_resolution=.30*s;ob_=bpy.data.objects.new('mb',mb);C.scene.collection.objects.link(ob_);ob_.location=(x,y,z)
    for i in range(n):
        e=mb.elements.new();q=i/n;e.co=(dx*i*s+r.uniform(-.4,.4)*s*(1+q),r.uniform(-.5,.5)*s*(1+q),i*.62*s*up+r.uniform(-.2,.2)*s);e.radius=(.8+1.9*q)*s*r.uniform(.8,1.2)
    mb.materials.append(m);return ob_
def fire(x,y,z,s=1.,n=9,seed=0,e=9):
    r=random.Random(seed)
    for i in range(n):
        X=r.uniform(-.6,.6)*s;h=r.uniform(.7,1.7)*s*(1-abs(X)/s*.6);P=[];k=16
        for j in range(k+1):t=j/k;w=.24*s*math.sin(math.pi*(t**.6))*(1-t*.55);P.append((X+.10*s*math.sin(t*7+i*2)*t+w,t*h))
        for j in range(k,-1,-1):t=j/k;w=.24*s*math.sin(math.pi*(t**.6))*(1-t*.55);P.append((X+.10*s*math.sin(t*7+i*2)*t-w,t*h))
        prism(P,-.01,.01,mat(255,emit=e*r.uniform(.5,1.2)),loc=(x,y+r.uniform(-.3,.3)*s,z))
def snowfall(n=300,box_=((-8,8),(-1.5,12),(0,8)),s=.02,seed=0):
    r=random.Random(seed);V=[];F=[]
    for i in range(n):
        x,y,z=[r.uniform(*b) for b in box_];k=len(V);q=s*r.uniform(.6,1.6);V+=[(x-q,y,z),(x,y,z-q),(x+q,y,z),(x,y,z+q)];F.append((k,k+1,k+2,k+3))
    ob(pyd(V,F),m=mat(255,emit=1.2))
# ---------- light and camera
def light(kind='SUN',loc=(0,0,5),to=(0,0,0),e=3,size=1,col=1,spot=.8,blend=.5):
    l=bpy.data.lights.new('l',kind);l.energy=e
    if kind=='SUN':l.angle=size*.05
    elif kind=='AREA':l.size=size
    else:l.shadow_soft_size=size
    if kind=='SPOT':l.spot_size=spot;l.spot_blend=blend
    o=bpy.data.objects.new('l',l);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def sky(top=150,bot=215,s=1.):
    w=bpy.data.worlds.new('w');C.scene.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;b=n.get('Background') or n[0];tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],sp.inputs[0]);l.new(sp.outputs[2],r.inputs[0]);f=lambda v:((v/255)**2.2,)*3+(1,);r.color_ramp.elements[0].color=f(bot);r.color_ramp.elements[1].color=f(top);r.color_ramp.elements[1].position=.45;l.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=s
def fog(d=.01,v=200,size=60,y=20):
    m=bpy.data.materials.new('f');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');p=nt.nodes.new('ShaderNodeVolumePrincipled');p.inputs['Density'].default_value=d;c=(v/255)**2.2;p.inputs['Color'].default_value=(c,c,c,1);nt.links.new(p.outputs[0],o.inputs['Volume']);box(0,y,-.5,size*2,size*2,30,m)
def cam(loc,to,lens=35,f=0,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();C.scene.camera=o
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(focus or to)-Vector(loc)).length
def shoot(path,w=640,h=400,spp=48,exp=0):
    s=C.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=5;s.cycles.volume_bounces=1;s.cycles.volume_step_rate=2 if hasattr(s.cycles,'volume_step_rate') else 1;s.cycles.use_adaptive_sampling=True;s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='BW';s.view_settings.view_transform='Filmic';s.view_settings.look='None';s.view_settings.exposure=exp;s.render.filepath=path;s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('TH','2'));bpy.ops.render.render(write_still=True)

# ---------- animals and odds
def beast(kind,res=.02,v=90):
    P={'horse':lambda p:_u(p,[((0,.75,1.25),(0,-.55,1.28),.27,.26),((0,-.60,1.38),(0,-1.05,1.95),.20,.12),((0,-1.05,1.98),(0,-1.45,1.72),.125,.075),((-.05,-.98,2.05),(-.07,-.96,2.20),.035,.012),((.05,-.98,2.05),(.07,-.96,2.20),.035,.012),((0,.98,1.40),(0,1.22,.75),.05,.07)]+[((q*.13,Y,1.1),(q*.13,Y+k,.62),.12,.06) for q,Y,k in((-1,-.55,-.12),(1,-.50,.05),(-1,.70,.10),(1,.74,-.06))]+[((q*.13,Y+k,.62),(q*.13,Y+k2,.08),.055,.055) for q,Y,k,k2 in((-1,-.55,-.12,.0),(1,-.50,.05,.1),(-1,.70,.10,.22),(1,.74,-.06,.05))],.08),
     'eleph':lambda p:np.minimum(_u(p,[((0,.9,2.1),(0,-.5,2.2),.95,.88),((0,-1.2,2.5),(0,-1.5,2.4),.55,.45),((0,-1.85,2.2),(0,-2.25,1.2),.24,.15),((0,-2.25,1.2),(0,-2.65,.75),.15,.09)]+[((q*.5,Y,1.5),(q*.5,Y,.12),.34,.28) for q in(-1,1) for Y in(-.6,.95)],.18),np.minimum(el(p,(-.85,-1.05,2.45),(.42,.09,.60)),el(p,(.85,-1.05,2.45),(.42,.09,.60)))),
     'cat':lambda p:_u(p,[((0,.10,.16),(0,-.02,.30),.10,.075),((0,-.05,.40),(0,-.06,.40),.075,.075),((-.045,-.05,.46),(-.055,-.05,.50),.022,.004),((.045,-.05,.46),(.055,-.05,.50),.022,.004),((-.05,-.10,.26),(-.05,-.12,.02),.03,.025),((.05,-.10,.26),(.05,-.12,.02),.03,.025),((.06,.18,.05),(.20,.02,.03),.03,.022),((0,-.115,.375),(0,-.12,.375),.026,.026)],.03),
     'dog':lambda p:_u(p,[((0,.18,.20),(0,-.06,.44),.13,.11),((0,-.10,.62),(0,-.11,.62),.105,.10),((0,-.18,.58),(0,-.28,.56),.052,.040),((-.09,-.08,.68),(-.14,-.08,.52),.035,.03),((.09,-.08,.68),(.14,-.08,.52),.035,.03),((-.07,-.14,.36),(-.07,-.16,.03),.04,.035),((.07,-.14,.36),(.07,-.16,.03),.04,.035)],.04),
     'fish':lambda p:np.minimum(su(el(p,(0,0,0),(.10,.62,.16)),el(p,(0,-.45,-.01),(.08,.28,.085)),.05),np.minimum(el(p,(0,.72,0),(.015,.12,.18)),el(p,(0,.30,.15),(.012,.16,.09))))}
    B={'horse':((-.35,-1.6,0),(.35,1.35,2.25)),'eleph':((-1.35,-2.8,0),(1.35,2.0,3.2)),'cat':((-.16,-.2,0),(.26,.3,.54)),'dog':((-.25,-.36,0),(.25,.4,.78)),'fish':((-.14,-.8,-.2),(.14,.88,.28))}
    r_={'horse':.03,'eleph':.05,'cat':.0075,'dog':.011,'fish':.013}[kind]
    def col(V):
        x,y,z=V.T;g=np.full(len(V),float(v))
        if kind=='horse':g[(y>.95)|((z>1.5)&(y>-.93)&(np.abs(x)<.05))]=v*.4;g[z<.1]=20
        if kind=='cat':
            g+=22*np.sin(z*85+np.abs(x)*40)*(y>-.09);g[(z<.34)&(np.abs(x)<.05)&(y<-.02)]=225
            for s_ in(-1,1):e=np.sqrt((x-s_*.030)**2+(z-.415)**2);g[(e<.018)&(y<-.07)]=235;g[(e<.0085)&(y<-.07)]=8
            g[(np.abs(x)<.010)&(np.abs(z-.390)<.007)&(y<-.12)]=30
        if kind=='dog':
            g[(z<.40)&(np.abs(x)<.06)&(y<-.05)]=225;g[y<-.300]=12
            for s_ in(-1,1):g[(np.sqrt((x-s_*.042)**2+(z-.645)**2)<.016)&(y<-.15)]=8
        if kind=='fish':g=70+130*np.clip(-z*5+.4,0,1);g+=9*np.sin(y*70+z*40);g[np.sqrt((y+.56)**2+(z-.03)**2)<.018]=10
        return g
    return _me(('b',kind,v),lambda:skin(P[kind],*B[kind],r_,col))
def _u(p,L,k):
    d=None
    for a,b,r1,r2 in L:e=cap(p,a,b,r1,r2);d=e if d is None else su(d,e,k)
    return d
def text(t,x,y,z,s=.5,v=30,rot=0,flat=False):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.size=s;c.align_x='CENTER';c.extrude=.004;f=getattr(text,'f',None)
    if f is None:text.f=f='/home/claude/ml3ds/tools/fnt/league.ttf'
    c.font=bpy.data.fonts.load(f,check_existing=True);o=bpy.data.objects.new('t',c);C.scene.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(0,0,rot) if flat else (math.pi/2,0,rot);c.materials.append(M(v));return o
def sheetp(x,y,z,w,h,v=232,rot=0,curl=.02,lines=0,tilt=0,seed=0,photo=False,title=None):
    n=10;V=[];F=[];r=random.Random(seed);a=r.uniform(0,6)
    for j in range(n+1):
        for i in range(n+1):u=i/n;t=j/n;V.append(((u-.5)*w,(t-.5)*h,curl*(math.sin(u*3+a)*math.cos(t*2.4+a)+1)*(abs(u-.5)+abs(t-.5))))
    for j in range(n):
        for i in range(n):k=j*(n+1)+i;F.append((k,k+1,k+n+2,k+n+1))
    def f():
        ob(pyd(V,F,True),m=v)
        zz=curl*.9+.002
        for i in range(lines):box((-.02 if i%4==3 else 0)*w,h*(.32-i*.70/max(lines,1)),zz*.6,w*(.82-(.25 if i%4==3 else 0)),h*.022,.001,70)
        if title:text(title,0,h*.36,zz,h*.12,30,flat=True)
        if photo:box(0,h*.12,zz*.6,w*.8,h*.3,.002,90)
    return grp(f,x,y,z,(tilt,0,rot))
def table(x=0,y=0,w=3,d=1.4,h=.78,v=62,cloth=None):
    box(x,y,h-.07,w,d,.07,mat(v,.35,noise=.35,scale=3))
    [box(x+a*(w/2-.1),y+b*(d/2-.1),0,.1,.1,h-.07,v) for a in(-1,1) for b in(-1,1)]
    if cloth:box(x,y,h-.45,w+.06,d+.06,.46,cloth)
def room(v=120,floor=70,d=4,panel=True,w=14):
    quad([(-w,-9,0),(w,-9,0),(w,d,0),(-w,d,0)],mat(floor,.5,noise=.25,scale=2));box(0,d+.1,0,w*2,.2,7,mat(v,.9,noise=.05))
    if panel:box(0,d-.03,0,w*2,.08,1.1,v-45);box(0,d-.06,1.1,w*2,.12,.07,v-20);[box(-w+i*1.6,d-.05,0,.08,.1,1.1,v-60) for i in range(int(w*1.25))]
def chair(x,y,rot=0,v=60):
    def f():
        box(0,0,.42,.46,.46,.05,v);[box(a*.2,b*.2,0,.045,.045,.42,v) for a in(-1,1) for b in(-1,1)];[box(a*.2,.21,.45,.045,.045,.55,v) for a in(-1,1)];box(0,.21,.82,.44,.035,.16,v);box(0,.21,.62,.44,.03,.06,v)
    return grp(f,x,y,0,rot)
def loaf(x,y,z,rot=0,s=1,v=150):o=ball(x,y,z+.07*s,1,mat(v,.8,noise=.3,scale=5,bump=.5),(.20*s,.105*s,.085*s));o.rotation_euler=(0,0,rot);return o
def barbed(x0,x1,y,h=1.6,posts=6):
    for i in range(posts):X=x0+(x1-x0)*i/(posts-1);rod((X,y,0),(X,y,h),.05,50)
    for k in range(4):
        z=h*(.25+.23*k);rod((x0,y,z),(x1,y,z),.012,40,6)
        for j in range(int((x1-x0)*4)):X=x0+j/4+.05;rod((X-.05,y,z-.05),(X+.05,y,z+.05),.007,40,4)
def cart(x,y,rot=0,load=None):
    def f():
        box(0,0,.75,3.2,1.6,.1,80);[box(0,q*.8,.85,3.2,.06,.45,95) for q in(-1,1)];[wheel(k,q*.92,.6,.6) for k in(-.9,.9) for q in(-1,1)]
        if load:load()
    return grp(f,x,y,0,rot)
def wheel(x,y,z,r,v=50,spokes=10,rot=0,t=.05):
    def f():
        bpy.ops.mesh.primitive_torus_add(major_radius=r-t,minor_radius=t,major_segments=36,minor_segments=8);o=C.object;o.data.materials.append(M(v));[rod((0,0,0),((r-t)*math.cos(a),(r-t)*math.sin(a),0),t*.45,v,6) for a in [i*2*math.pi/spokes for i in range(spokes)]];cyl(0,0,-.06,t*1.8,.12,v)
    return grp(f,x,y,z,(math.pi/2,0,rot))
def row(n,x0,x1,y,j=.12,seed=0):
    r=random.Random(seed);return [(x0+(x1-x0)*(i+.5)/n+r.uniform(-j,j),y+r.uniform(-j,j)) for i in range(n)]
def rows(k,n,x0,x1,y0,dy,seed=0,j=.18):return [p for i in range(k) for p in row(n,x0+(i%2)*.35,x1+(i%2)*.35,y0+i*dy,j,seed+i)]
def rifle(x,y,z=0,rot=0,back=True):
    def f():rod((.0,0,.75),(.0,0,2.02),.018,30,8);prism([(-.05,.45),(.05,.45),(.03,1.2),(-.03,1.2)],-.03,.03,70);rod((0,0,2.0),(0,0,2.30),.010,190,6)
    return grp(f,x+.20*math.cos(rot)-(.10*math.sin(rot) if back else 0),y+.20*math.sin(rot)+(.13*math.cos(rot) if back else 0),z,(.06,.10,rot))
def key(e=3.2,loc=(-6,-6,7),size=2):return light('SUN',loc,(0,0,0),e,size)
def spotl(loc,to,e=900,spot=.7,size=.3):return light('SPOT',loc,to,e,size,spot=spot)
def day(e=3.2,top=150,bot=215,s=.8,loc=(-6,-6,7)):sky(top,bot,s);key(e,loc)
def dusk(e=1.2,s=.35,loc=(6,-4,3)):sky(40,120,s);key(e,loc,1)
def night(s=.10):sky(12,38,s)
VARGA=dict(hat='officer',hatv=62,mous=1,fat=.8,old=1,hair=60,skin_=190,frown=.6)
CHAN=dict(hat='top',hatv=26,mous=1,old=1,hair=215,skin_=214)
ROTH=dict(hat='cap',hatv=70,beard=1,old=1,hair=205,skin_=188)
RUSK=dict(hat='fedora',hatv=30,hair=30,skin_=218,mouth=.7)
MILA=dict(hair=28,skin_=212)
def varga(x=0,y=0,rot=0,z=0,**k):return folk(x,y,rot,z,res=.010,hres=.0038,coat=66,trous=60,belt=True,lapel=False,fat=.6,h=1.8,head_=dict(VARGA,**k.pop('hd',{})),**k)
def chan(x=0,y=0,rot=0,z=0,**k):return folk(x,y,rot,z,res=.010,hres=.0038,coat=28,trous=40,head_=dict(CHAN,**k.pop('hd',{})),**k)
def man(x=0,y=0,rot=0,z=0,fine=True,**k):
    hd=dict(dict(hat='cap',hair=40),**k.pop('hd',{}));return folk(x,y,rot,z,res=.011 if fine else .018,hres=.0042 if fine else .008,head_=hd,**k)
def woman(x=0,y=0,rot=0,z=0,fine=True,**k):
    hd=dict(dict(hat='scarf',scarfv=130,skin_=208),**k.pop('hd',{}));return folk(x,y,rot,z,sex='f',h=k.pop('h',1.66),res=.011 if fine else .018,hres=.0042 if fine else .008,head_=hd,**k)
def soldier(x=0,y=0,rot=0,z=0,gun=True,fine=True,**k):
    o=folk(x,y,rot,z,res=.011 if fine else .020,hres=.0042 if fine else .009,coat=88,trous=80,belt=True,lapel=False,head_=dict(dict(hat='helmet',hatv=76,hair=40),**k.pop('hd',{})),**k)
    if gun:rifle(x,y,z,rot)
    return o
def kid(x=0,y=0,rot=0,z=0,h=1.2,sex='m',**k):return folk(x,y,rot,z,sex=sex,h=h,res=.013,hres=.0052,coat=k.pop('coat',90),head_=dict(dict(hair=60,skin_=220),**k.pop('hd',{})),**k)
def lying(x,y,z,rot=0,**k):
    o=man(0,0,0,**k);o.rotation_euler=(-math.pi/2,0,rot);o.location=(x,y,z+.16);return o
