"""the films of the endings (shoot/ends.py) into romfs/ends.bin. Cameras stand still, so only the squares of 8x8 that change are kept: see rlRead in source/reel.h"""
src=open('reel_pack.py').read();exec(src[:src.index('def star(')].replace("sys.argv[1] if len(sys.argv)>1 else '/home/claude/shoot/reel'","'/home/claude/shoot/en'"))
def grade(a,lo=8,hi=228,g=.92,p=None):
    a=a.astype(np.float32);p,q=p or (np.percentile(a,1.0),np.percentile(a,99.0));a=np.clip((a-p)/max(q-p,40),0,1)**g;a=a*a*(3-2*a)*.5+a*.5;b=cv2.GaussianBlur(np.maximum(a-.74,0),(0,0),7)*.6;a=np.clip(cv2.GaussianBlur(a,(0,0),.5)+b,0,1);return np.clip(lo+a*(hi-lo),0,239)
def load(n,**k):
    L=sorted(glob.glob(f'{SRC}/{n}_*.png'));assert L,n
    A=[cv2.resize(cv2.imread(q,0),(W,H),interpolation=cv2.INTER_AREA) for q in L];s=np.stack(A);p=(np.percentile(s,1.0),np.percentile(s,99.0));return [grade(a,p=p,**k) for a in A]
def photo7():
    """the picture the photographer took, on the desk, with one of the nine scratched out; the feather lies on the note"""
    a=grade(cv2.imread(f'{SRC}/ninep_00.png',0),hi=214);S_=4;o=np.full((H*S_,W*S_),30,np.float32);yy,xx=np.mgrid[0:H*S_,0:W*S_].astype(np.float32)/S_;o+=7*np.sin(xx*.05+np.sin(yy*.6)*.6)+4*np.sin(yy*.9+np.sin(xx*.03)*3);o*=1.5-1.2*np.clip(np.hypot(xx-110,yy-90)/260,0,1)
    def put(o,img,cx,cy,ang,v=255):
        h,w=img.shape;M=cv2.getRotationMatrix2D((w/2,h/2),ang,1);M[:,2]+=(cx*S_-w/2,cy*S_-h/2);q=cv2.warpAffine(img,M,(W*S_,H*S_),flags=cv2.INTER_AREA);m=cv2.warpAffine(np.ones_like(img),M,(W*S_,H*S_));sh=cv2.GaussianBlur(np.roll(m,(5*S_,4*S_),(0,1)),(0,0),4*S_);return (o*(1-.65*sh))*(1-m)+q*m
    c=np.full((176*S_,226*S_),226,np.float32);s=cv2.resize(a[8:228,20:300],(208*S_,158*S_),interpolation=cv2.INTER_CUBIC);sx,sy=FACE;fx,fy=(sx-20)*208/280,(sy-8)*158/220;r=np.random.default_rng(3);R=11
    t=s.copy()
    for _ in range(34):
        q=r.uniform(-.9,.9);l=r.uniform(7,R+3);x0,y0=fx+r.uniform(-6,6),fy+r.uniform(-7,7);d=(math.cos(q)*l,math.sin(q)*l*.8);cv2.line(t,(int((x0-d[0])*S_),int((y0-d[1])*S_)),(int((x0+d[0])*S_),int((y0+d[1])*S_)),float(r.uniform(205,238)),int(r.integers(2,6)),cv2.LINE_AA)
    c[9*S_:167*S_,9*S_:217*S_]=t;o=put(o,c,122,96,3)
    n=np.full((96*S_,104*S_),222,np.float32)
    for i in range(3):cv2.line(n,(12*S_,(30+i*15)*S_),((92-(i==2)*34)*S_,(30+i*15)*S_),70.,2*S_//2,cv2.LINE_AA)
    # the mark of the new government: a small bird
    P=lambda L:np.array([[int(x*S_),int(y*S_)] for x,y in L],np.int32);cv2.fillPoly(n,[P([(40,14),(47,8),(57,9),(64,14),(56,16),(50,20),(43,19)])],50.);cv2.circle(n,(int(42*S_),int(12*S_)),int(4*S_),50.,-1);cv2.fillPoly(n,[P([(39,11),(33,13),(39,14)])],50.);o=put(o,n,258,134,-7)
    # the feather
    f=np.zeros((40*S_,130*S_),np.float32);g=np.zeros_like(f);U=[];D=[]
    for i in range(41):u=i/40;w=11*math.sin(min(1,u*1.1)**.75*math.pi)**.7 if .16<u<.99 else .6;y=20+7*math.sin(u*2.6)-3;U.append((4+u*120,y-w*.62));D.append((4+u*120,y+w*.45))
    cv2.fillPoly(g,[P(U+D[::-1])],1.);f[:]=16
    for i in range(3,40):cv2.line(f,tuple(P([U[i]])[0]),tuple(P([((U[i-2][0]+D[i-2][0])/2,(U[i-2][1]+D[i-2][1])/2)])[0]),34.,S_//2,cv2.LINE_AA)
    cv2.polylines(f,[P([((a_[0]+b_[0])/2,(a_[1]+b_[1])/2) for a_,b_ in zip(U,D)])],False,120.,S_,cv2.LINE_AA)
    M=cv2.getRotationMatrix2D((65*S_,20*S_),24,1);M[:,2]+=((250-65)*S_,(176-20)*S_);q=cv2.warpAffine(f,M,(W*S_,H*S_));m=cv2.warpAffine(g,M,(W*S_,H*S_));sh=cv2.GaussianBlur(np.roll(m,(3*S_,2*S_),(0,1)),(0,0),2*S_);o=(o*(1-.5*sh))*(1-m)+q*m
    return [np.clip(cv2.GaussianBlur(cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA),(0,0),.5),0,232)]
FACE=(158,102)
K=dict(under=dict(g=.8),opened=dict(g=.9),cell=dict(g=.72),fknock={},day1=dict(g=1.15,hi=220),day2=dict(g=1.15,hi=220),day3=dict(g=1.15,hi=220),wrap=dict(g=1.1),freaders=dict(g=1.2),signd=dict(g=1.1,hi=222),signu=dict(g=1.1,hi=222),rdesk=dict(g=.85),frusk={},phone=dict(g=.72),depart=dict(g=.8),window=dict(g=.9,hi=222),phonew=dict(g=.66),ftrain={},balcf=dict(g=1.25,hi=220),balco=dict(g=1.2,hi=222),wave=dict(g=1.15,hi=220),fpen={},tanksd=dict(g=1.0,hi=216),swap=dict(g=.9),fix=dict(g=.9),fnew={},quill=dict(g=.9),towin=dict(g=1.05,hi=222),nine=dict(g=1.15,hi=220),photo7=None,fbird={},rack=dict(g=.95,hi=224),queue=dict(g=.72,hi=224),argue=dict(g=.68,hi=222),fpaper={},court=dict(g=1.25,hi=214),candleb=dict(g=.85),dock=dict(g=1.15,hi=214),frecord={},asks=dict(g=.85),leaf=dict(g=1.9,hi=206),waits=dict(g=.85),fgrey=dict(g=1.1,hi=214),grate=dict(g=.75),bolt=dict(g=.8),pull=dict(g=.8),slip=dict(g=.8),fcellar={},hall=dict(g=.95,hi=220),bigdesk=dict(g=.58),approve=dict(g=1.0,hi=222),fyes={},type=dict(g=.85),wallp=dict(g=1.2,hi=218),guard=dict(g=1.1,hi=220),leave=dict(g=1.1,hi=220),fmis={},stairs=dict(g=.72),shake=dict(g=.95),press=dict(g=1.0,hi=216),ftwo={},hq=dict(g=.72),barge=dict(g=.62),river=dict(g=.95,hi=214),fbarge={},cutp=dict(g=1.2,hi=218),tin=dict(g=1.0,hi=222),hide=dict(g=.75),ferr={},cab=dict(g=1.0,hi=220),drawer=dict(g=.95),lbox=dict(g=.95,hi=220),ffarm={},mat=dict(g=1.0),stove=dict(g=.8),aden=None,adit=None,adfr=None,ades=None,lasten=None,lastit=None,lastfr=None,lastes=None)
from PIL import Image as I_,ImageDraw,ImageFont
AD=dict(en=("“Reporter seeks work.","Truthful, when possible.”"),it=("“Cronista cerca lavoro.","Sincero, quando può.”"),fr=("« Journaliste cherche emploi.","Sincère, si possible. »"),es=("«Periodista busca trabajo.","Sincero, si se puede.»"))
def pburn(base,n,C,keep=None,seed=3):
    """paper on fire: a black edge, embers, and nothing behind it. over 239 it glows. keep: a strip that will not burn"""
    r=np.random.default_rng(seed);b=base.astype(np.float32);N=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),11);N/=np.abs(N).max();M=cv2.GaussianBlur(r.normal(size=(H,W)).astype(np.float32),(0,0),2.2);M/=np.abs(M).max();yy,xx=np.mgrid[0:H,0:W].astype(np.float32);F=[]
    for k in range(n):
        d=np.full((H,W),999,np.float32)
        for x,y,t0,v in C:
            q=k-t0
            if q>0:d=np.minimum(d,np.hypot(xx-x,yy-y)-v*q**1.45*2.4)
        d=d+N*24*min(1,k/5)+M*8
        if keep:x0,y0,x1,y1=keep;e=np.maximum(np.maximum(x0-xx,xx-x1),np.maximum(y0-yy,yy-y1));d=np.maximum(d,-e+N*7+M*5)
        o=b*(1-np.clip(1-d/30,0,1)**1.4*.93);o=np.clip(o,0,232);e=(d<3.2)&(d>=0);o[e]=(240+(3.2-d)/3.2*13)[e];w=d<0;s_=np.clip(1+d/9,0,1);o[w]=(8+26*s_*(M>.25))[w];sp=(d<0)&(d>-26)&(r.random((H,W))>.9975);o[sp]=246;F.append(o)
    return F
def ad(l):
    a=load('adv',g=1.1,hi=214)[0];S_=4;i=I_.new('L',(W*S_,H*S_),0);d=ImageDraw.Draw(i);z=22;f=ImageFont.truetype('fnt/fell.ttf',z*S_)
    while max(f.getlength(t) for t in AD[l])>234*S_:z-=.5;f=ImageFont.truetype('fnt/fell.ttf',int(z*S_))
    for j,t in enumerate(AD[l]):d.text((160*S_,(107+j*25)*S_),t,font=f,fill=255,anchor='mm')
    m=np.asarray(i.resize((W,H),I_.LANCZOS),np.float32)/255;a=a*(1-m*.88)
    return [a]*2+pburn(a,30,((320,240,0,.6),(20,250,3,.57),(300,-10,8,.57),(0,30,11,.54),(160,120,17,.8)))+[np.full((H,W),8.)]
def last(l):
    a=load('fmer',hi=220)[0];q=cv2.imread(f'/home/claude/shoot/k/fw_{l}260.png',0).astype(np.float32);q=cv2.resize(q,(260,60),interpolation=cv2.INTER_AREA);a=a.copy();a[16:76,30:290]=8+q*.84
    return [a]*13+pburn(a,24,((300,250,0,.8),(20,235,2,.75),(290,10,5,.75),(25,20,8,.75)),(34,84,286,142),9)
SP=dict(photo7=photo7,aden=lambda:ad('en'),adit=lambda:ad('it'),lasten=lambda:last('en'),lastit=lambda:last('it'),adfr=lambda:ad('fr'),lastfr=lambda:last('fr'),ades=lambda:ad('es'),lastes=lambda:last('es'))
if __name__=='__main__':
    data=[];tot=0
    for n,k in K.items():
        F=SP[n]() if n in SP else load(n,**k);prev=np.zeros((H,W),np.uint8);b=b''
        for a in F:
            a=a.round().astype(np.uint8);d=np.abs(a.astype(int)-prev.astype(int)).reshape(30,8,40,8).transpose(0,2,1,3).reshape(1200,64);m=(d.max(1)>7)|(d.mean(1)>2.2)
            if prev.max()==0:m[:]=True
            A=a.reshape(30,8,40,8).transpose(0,2,1,3).reshape(1200,64);P_=prev.reshape(30,8,40,8).transpose(0,2,1,3).reshape(1200,64).copy();P_[m]=A[m];prev=P_.reshape(30,40,8,8).transpose(0,2,1,3).reshape(H,W);b+=struct.pack('<H',int(m.sum()))+np.packbits(m,bitorder='little').tobytes()+A[m].tobytes()
        data.append((n,len(F),b,prev));tot+=len(F)
    o=4+8*len(data)
    with open('../romfs/ends.bin','wb') as f:
        f.write(struct.pack('<I',len(data)))
        for n,c,b,_ in data:f.write(struct.pack('<II',o,c));o+=len(b)
        for n,c,b,_ in data:f.write(b)
    open('../source/ends.h','w').write('/* made by tools/ends_pack.py */\nenum{'+','.join('ES_'+d[0] for d in data)+'};\n');print(len(data),'shots',tot,'pictures',o//1024,'KB instead of',tot*75)
