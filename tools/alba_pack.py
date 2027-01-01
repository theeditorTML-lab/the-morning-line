"""the documentary before the first story (shoot/alba.py) into romfs/film.bin, with the emblem of the Daybreak Film Institute and the burning of the film"""
src=open('reel_pack.py').read();exec(src[:src.index("SHOTS=[('leader'")].replace("sys.argv[1] if len(sys.argv)>1 else '/home/claude/shoot/reel'","'/home/claude/shoot/al'"))
def smooth(q):q=max(0,min(1,q));return q*q*(3-2*q)
def ident(n=36):
    F=[]
    for k in range(n):
        i,d=im();d.rectangle(S(0,0,W,H),fill=20);up=smooth(k/20);cy=196-up*92;cx=160;R=56;a0=k*.028
        for j in range(20):
            a=a0+j*2*math.pi/20;b=a+math.pi/20;L=60+260*up;d.polygon(S(cx,cy,cx+math.sin(a)*L,cy-math.cos(a)*L,cx+math.sin(b)*L,cy-math.cos(b)*L),fill=int(20+52*up))
        d.ellipse(S(cx-R-5,cy-R-5,cx+R+5,cy+R+5),fill=20);d.ellipse(S(cx-R,cy-R,cx+R,cy+R),fill=236);d.ellipse(S(cx-R+4,cy-R+4,cx+R-4,cy+R-4),fill=60);d.ellipse(S(cx-R+6,cy-R+6,cx+R-6,cy+R-6),fill=236)
        for j in range(5):
            a=-a0*2.2+j*2*math.pi/5;x,y=cx+math.sin(a)*R*.56,cy-math.cos(a)*R*.56;d.ellipse(S(x-13,y-13,x+13,y+13),fill=24)
        d.ellipse(S(cx-8,cy-8,cx+8,cy+8),fill=24);d.ellipse(S(cx-3,cy-3,cx+3,cy+3),fill=236)
        # the roofs of the town, and the river
        d.rectangle(S(0,150,W,H),fill=14);r=np.random.default_rng(5);x=0
        while x<W:
            w=int(r.integers(12,30));h=int(r.integers(5,19));d.rectangle(S(x,150-h,x+w,151),fill=14)
            if r.random()<.5:d.polygon(S(x,150-h,x+w/2,150-h-7,x+w,150-h),fill=14)
            if r.random()<.4:d.rectangle(S(x+w*.7,150-h-9,x+w*.7+3,150-h),fill=14)
            x+=w
        d.rectangle(S(66,112,72,151),fill=14);d.polygon(S(63,112,69,94,75,112),fill=14)
        for j in range(3):
            w=(70-j*18)*up;y=156+j*5;o=3*math.sin(k*.5+j*2)
            if w>2:d.rectangle(S(cx-w+o,y,cx+w+o,y+1.3),fill=150-j*34)
        F.append(grade(fin(i),12,230,1))
    return F
def title():
    i,d=im();d.rectangle(S(0,0,W,H),fill=18)
    for k,w in((10,2),(15,.8)):d.rectangle(S(k,k,W-k,H-k),outline=214,width=int(w*Q))
    for q in(-1,1):# corners like the ends of a galley of type
        for y in(10,H-10):x=160+q*150;d.rectangle(S(x-9,y-9,x+9,y+9),fill=18);d.ellipse(S(x-6,y-6,x+6,y+6),outline=214,width=int(1.6*Q));d.ellipse(S(x-2,y-2,x+2,y+2),fill=214)
    d.rectangle(S(76,152,244,152.8),fill=190);cx,cy=160,152;d.rectangle(S(cx-15,cy-3,cx+15,cy+3),fill=18);d.polygon(S(cx-9,cy,cx,cy-5,cx+9,cy,cx,cy+5),fill=214);return [grade(fin(i),12,230,1)]
def photo(n):
    a=load(n,hi=205,g=1.35)[0];o=np.full((H,W),34,np.float32);yy,xx=np.mgrid[0:H,0:W];o+=6*np.sin(xx*.05+np.sin(yy*.6)*.6)+rng.normal(size=(H,W))*2
    s=cv2.resize(a,(268,201),interpolation=cv2.INTER_AREA);c=np.full((221,288),228,np.float32);c[9:210,10:278]=s
    M=cv2.getRotationMatrix2D((144,110),1.6,1);M[:,2]+=(160-144,120-110);w=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpAffine(np.ones_like(c),M,(W,H));sh=cv2.GaussianBlur(np.roll(m,(5,4),(0,1)),(0,0),5);o=o*(1-.6*sh);o=o*(1-m)+w*m
    # the corners that hold it to the album
    return [np.clip(o+cv2.GaussianBlur(rng.normal(size=o.shape).astype(np.float32),(0,0),.7)*4,0,235).astype(np.uint8)]
def burn(base,n=20):
    """the film stops in the gate, bubbles, and burns through: over 239 is fire"""
    b=base.astype(np.float32);N=cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),9);N/=np.abs(N).max();N2=cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),2.5);N2/=np.abs(N2).max();yy,xx=np.mgrid[0:H,0:W].astype(np.float32);F=[]
    C=((176,104,0,1.),(92,160,5,.8),(262,70,7,.9),(236,196,9,.8),(60,44,10,.8))
    for k in range(n):
        d=np.full((H,W),999,np.float32)
        for x,y,t0,v in C:
            q=max(0,k-t0);R=v*(q**1.62)*2.3;d=np.minimum(d,np.hypot(xx-x,(yy-y)*1.05)-R if q>0 else 999)
        d=d+N*26*min(1,k/5)+N2*9;o=b*(1+.35*smooth(k/6))
        dark=np.clip(1-d/34,0,1)**1.5;o=o*(1-dark);bub=(np.sin(xx*.9+N*30)*np.sin(yy*.9+N2*20)>.75)&(d<30)&(d>4);o[bub]+=60
        o=np.clip(o,0,232);e=(d<5)&(d>=0);o[e]=(240+np.clip(5-d,0,5)/5*8)[e];w=d<0;o[w]=np.clip(248+np.clip(-d/5,0,1)*7,0,255)[w];F.append(o.astype(np.uint8))
    return F
T=load('turn',g=.72);BK=[np.full((H,W),255,np.uint8)]
SHOTS=[('leader',leader()),('ident',ident()),('title',title()),('city',load('city',g=1.2,hi=222)),('notes',load('notes',g=1.15,hi=222)),('hollin',photo('hollin')),('newsroom',load('newsroom',g=.90,hi=212)),('visa',load('visa',g=.85,hi=226)),('editor',load('editor',g=.72)),('press',load('press',g=1.12,hi=214)),('dawn',load('dawn',g=1.1,hi=226)),('turn',T),('burn',burn(T[-1])),('white',BK),('gone',load('gone',g=.85)),('you',load('you',g=.85))]
with open('../romfs/film.bin','wb') as f:
    f.write(struct.pack('<I',len(SHOTS)));o=4+len(SHOTS)*8
    for n,F in SHOTS:f.write(struct.pack('<II',o,len(F)));o+=len(F)*W*H
    for n,F in SHOTS:
        for a in F:assert a.shape==(H,W) and a.dtype==np.uint8,n;f.write(a.tobytes())
print(' '.join(f'{n}:{len(F)}' for n,F in SHOTS),o//1024,'KB')
def pick(n,q):F=dict(SHOTS)[n];return F[min(len(F)-1,q)]
G=[('ident',4),('ident',35),('title',0),('hollin',0),('city',20),('notes',2),('newsroom',2),('visa',18),('editor',3),('press',1),('dawn',9),('turn',15),('burn',6),('burn',12),('you',14),('you',23)]
cv2.imwrite('/tmp/alba_sheet.png',np.concatenate([np.concatenate([pick(*g) for g in G[a:a+4]],1) for a in range(0,16,4)],0))
