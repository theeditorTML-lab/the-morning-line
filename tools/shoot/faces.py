import sys;from kit import *
P={'thale':dict(head=dict(sex='m',hair=36,skin_=206),coat=30,glasses=1),'mila':dict(head=dict(sex='f',hair=26,skin_=214,hs='bob'),coat=110,sex='f'),'osk':dict(head=dict(sex='m',hat='fedora',hatv=62,beard=1,old=1,hair=150,skin_=192),coat=84),'wren':dict(head=dict(sex='m',hat='fedora',hatv=16,hair=20,skin_=26),coat=14),'jana':dict(head=dict(sex='f',hair=40,skin_=216,hs='long'),coat=150,sex='f'),'rusk':dict(head=dict(sex='f',hair=44,skin_=220,hs='top'),coat=26,sex='f',pearls=1),'third':dict(head=dict(sex='m',hat='cap',hatv=70,hair=70,mous=1,skin_=198),coat=96),'holt':dict(head=dict(sex='f',hat='officer',hatv=58,hair=34,skin_=214,hs='bun'),coat=60,sex='f',belt=True),'kett':dict(head=dict(sex='m',hat='cap',hatv=88,mous=1,old=1,hair=205,skin_=194),coat=128),'lene':dict(head=dict(sex='f',hat='scarf',scarfv=238,hair=62,skin_=216,hs='bun'),coat=172,sex='f'),'ada':dict(head=dict(sex='f',hair=128,skin_=226,hs='long'),coat=20,sex='f',pearls=1),'line':dict(head=dict(sex='m',hat='bowler',hatv=40,hair=60,skin_=200),coat=70,paper=1),'varga':dict(head=dict(VARGA:=dict(hat='officer',hatv=62,mous=1,fat=.8,old=1,hair=60,skin_=190)),coat=62,fat=.6,belt=True)}
MO={'n':(0,.1,0),'w':(1.7,-.25,0),'h':(-1.7,1.1,.3)}
def bust(k,f,x=0,y=0,rot=0,res=.0024):
    c=P[k];mo,fr,lk=MO[f]
    if k in('jana','mila','lene','ada') and f=='h':fr=-.7
    if k=='varga':fr+=.4
    fem=c.get('sex')=='f';b=person(sex='f' if fem else 'm',coat=c['coat'],res=.0042,fat=c.get('fat',0),belt=c.get('belt',False),lapel=k!='varga',open_=False,shirt=60 if k=='wren' else 220);o=ob(b,(x,y,0),rot);h=ob(head(res=res,mouth=mo,frown=fr,look=lk,**c['head']),(0,-.016,1.612),(.02,.03 if f=='w' else 0,-.12 if f!='h' else .10),1.10);h.parent=o
    def add(q):q.parent=h
    if c.get('glasses'):
        for s in(-1,1):bpy.ops.mesh.primitive_torus_add(major_radius=.0215,minor_radius=.0022,major_segments=40,minor_segments=8,location=(s*.031,-.108,.008),rotation=(math.pi/2,0,s*.12));q=C.object;q.data.materials.append(mat(24,.25,.6));add(q);add(rod((s*.052,-.103,.012),(s*.080,.0,.010),.0018,24))
        add(rod((-.010,-.111,.012),(.010,-.111,.012),.002,24))
    if c.get('pearls'):
        for i in range(15):a=(i-7)/7*1.25;q=ball(.078*math.sin(a),-.016-.098*math.cos(a)*.92-.012,1.462-.040*math.cos(a)*1.0,.0098,mat(236,.2));q.parent=o
        for s in(-1,1):add(ball(s*.086,.0,-.030,.008,mat(236,.2)))
    if k=='varga':
        for i in range(6):q=box(.085+(i%3)*.040,-.178,1.31-(i//3)*.034,.034,.02,.020,(225,120,200,90,215,140)[i]);q.parent=o
    if c.get('paper'):# never quite seen: the newspaper is in the way
        z={'n':1.36,'w':1.22,'h':1.47}[f]
        for s in(-1,1):
            V=[(0,-.30,z-.30),(s*.34,-.24,z-.30),(s*.34,-.24,z+.18),(0,-.30,z+.18)];q=quad(V if s>0 else V[::-1],238);q.parent=o
            for j in range(9):
                q=quad([(s*.03,-.3020+.005,z+.06-j*.034),(s*.31,-.2525+.005,z+.06-j*.034),(s*.31,-.2525+.005,z+.048-j*.034),(s*.03,-.3020+.005,z+.048-j*.034)],120);q.location=(0,-.006,0);q.parent=o
            q=quad([(s*.03,-.303,z+.14),(s*.31,-.2535,z+.14),(s*.31,-.2535,z+.09),(s*.03,-.303,z+.09)],35);q.location=(0,-.002,0);q.parent=o
            q=ball(s*.345,-.235,z-.10,.034,190,(.7,1.1,1.5));q.parent=o
    if k=='wren' and f!='n':
        for s in(-1,1):add(ball(s*.031,-.0965,.0095,.0052,mat(255,emit=2.2 if f=='w' else 1.1),(1,.5,1 if f=='w' else .45)))
    return o
def one(k,f,p):
    reset();sky(70,110,.5);box(0,1.1,0,6,.1,4,mat(120 if k!='wren' else 150,.95,noise=.12,scale=1.4));bust(k,f);light('AREA',(-1.0,-1.5,2.2),(0,0,1.56),(30 if k!='wren' else 5),.35);light('AREA',(1.3,-.8,1.7),(0,0,1.56),3,.5);light('AREA',(.8,.75,2.1),(0,0,1.6),22,.3);light('AREA',(-.4,.3,.9),(0,1.1,1.5),14,.5);cam((.03,-1.42,1.60),(0,0,1.575),76,3.5,(0,-.12,1.6));shoot(p,432,558,26)
def fam(p):
    import scenes as Z
    reset();sky(150,215,.8);key=light('SUN',(-6,-6,7),(0,0,0),2.6,2);ground(185,snow=True);house(1.2,9,8,6,2,170,60,seed=5,snow=True);r=random.Random(6)
    for i in range(16):
        X,Y=(r.uniform(-12,-4) if i%2 else r.uniform(6.5,14)),r.uniform(9,16);[cyl(X,Y,.6+k*1.3,1.7-k*.42,1.9,46,.1,n=9) for k in range(4)]
    Z.soldier(-1.9,4.2,.3);bust('jana','n',-.24,.1,.12,.003);folk(.33,.0,-.12,sex='m',h=1.28,res=.008,hres=.0032,coat=70,head_=dict(hair=36,skin_=218,mouth=-.3));cam((.0,-1.75,1.42),(.02,.5,1.28),40,4.5,(-.1,0,1.45));shoot(p,712,512,56)
def fam2(p):
    import scenes as Z
    reset();sky(120,190,.6);light('SUN',(-5,-6,6),(0,0,0),2.4,2);ground(185,snow=True);box(0,5,0,16,.6,7,150);[window_(-6+i*2.4,4.65,1.2+k*2.6,1.1,1.7,frame=205) for i in range(6) for k in range(2)];box(-.0,4.6,0,1.5,.1,2.5,40)
    bust('lene','w',.10,.1,-.05,.003);Z.woman(-.62,.45,.25,coat=172,arms='fold',hd=dict(hat='scarf',scarfv=238,hair=40,mouth=.8));Z.woman(.95,.75,-.25,coat=172,arms='fold',hd=dict(hat='scarf',scarfv=238,hair=120,mouth=.5));Z.man(-1.35,1.0,.3,coat=205,arms='pocket',hd=dict(hat=None,hair=170,old=1));cam((.0,-1.75,1.5),(.02,.5,1.38),40,4.5,(.1,0,1.55));shoot(p,712,512,48)
if __name__=='__main__':
    os.makedirs('f',exist_ok=True)
    for a in sys.argv[1:] or ['fam','fam2']+[k+'_'+f for k in P for f in 'nwh']:
        q=f'f/{a}.png'
        if os.path.exists(q):continue
        fam(q) if a=='fam' else fam2(q) if a=='fam2' else one(*a.split('_'),q);print('@',a,flush=True)
