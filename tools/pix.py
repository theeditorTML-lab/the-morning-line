"""colour pictures for the 3DS: letters, envelopes, photographs, Pim's drawings, the printing press -> romfs/pix.bin"""
import math
import numpy as np,cv2,struct,base64,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)));Q=3;rng=np.random.default_rng(4);OUT=[]
F=lambda n,s:ImageFont.truetype(f'fnt/{n}.ttf',int(s*Q))
S=lambda *a:[v*Q for v in a]
def blur(a,s):return cv2.GaussianBlur(a,(0,0),s*Q) if s>0 else a
def noise(h,w,s):
    k=max(1,int(s*Q/2));n=rng.normal(size=(h//k+2,w//k+2)).astype(np.float32);n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);return n
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16-.5
def to565(a):
    h,w=a.shape[:2];d=np.tile(BAY,(h//4+1,w//4+1))[:h,:w];a=a.astype(np.float32);r=np.clip(np.round(a[...,0]*31/255+d*.8),0,31).astype(np.uint16);g=np.clip(np.round(a[...,1]*63/255+d*.8),0,63).astype(np.uint16);b=np.clip(np.round(a[...,2]*31/255+d*.8),0,31).astype(np.uint16);return r<<11|g<<5|b
def save(name,rgb,al=None):
    """hi-res in, screen size out"""
    h,w=rgb.shape[0]//Q,rgb.shape[1]//Q
    if al is None:out=cv2.resize(rgb.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA);OUT.append((name,w,h,0,to565(out).tobytes(),out,None));return
    p=cv2.resize((rgb*al[...,None]).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA);a=cv2.resize(al.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA);c=p/np.maximum(a,1e-3)[...,None];v=np.clip(np.round(a*15),0,15).astype(np.uint8).ravel()
    if len(v)&1:v=np.append(v,0).astype(np.uint8)
    OUT.append((name,w,h,1,to565(np.clip(c,0,255)).tobytes()+(v[0::2]|v[1::2]<<4).tobytes(),c,a))
def wood(w,h,base=(92,34,22)):
    H,W=h*Q,w*Q;y,x=np.mgrid[0:H,0:W].astype(np.float32);n=cv2.resize(rng.normal(size=(H//2+1,W//90+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);n2=cv2.resize(rng.normal(size=(H//10+2,W//260+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);v=1+.07*n+.13*n2
    pl=((y/Q+7)%78);v*=1-.55*np.exp(-(pl/1.0)**2)+.10*np.exp(-((pl-2.5)/1.2)**2);l=1.18-.75*(((x/W-.45)*1.1)**2+((y/H-.4))**2)**.75;return np.clip(np.array(base,np.float32)*(v*l)[...,None],0,255)
def mask(w,h,pts=None,rough=.8,seed=0):
    """paper outline with slightly uneven edges; pts in screen px"""
    m=np.zeros((h*Q,w*Q),np.uint8);r=np.random.default_rng(seed);P=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]+pts[:1]):
        n=max(2,int(np.hypot(x1-x0,y1-y0)/3));e=np.convolve(r.normal(size=n+4),[.25,.5,.25],'same')[:n]*rough
        for i in range(n):
            k=i/n;L=np.hypot(x1-x0,y1-y0);P.append((x0+(x1-x0)*k-(y1-y0)/L*e[i],y0+(y1-y0)*k+(x1-x0)/L*e[i]))
    cv2.fillPoly(m,[np.int32(np.array(P)*Q*8)],255,cv2.LINE_AA,3);return m.astype(np.float32)/255
def lay(D,rgb,m,sh=5,k=.6):
    """put something on the desk with a contact shadow and a soft one"""
    H,W=m.shape;s=np.zeros_like(m);d=int(sh*.7*Q);s[d:,d:]=m[:H-d,:W-d];s=blur(s,sh*.6);c=blur(m,1.0);a=np.maximum(s*k,c*.45)[...,None]
    D[:]=D*(1-a*(1-m[...,None]));D[:]=D*(1-m[...,None])+rgb*m[...,None]
def paper(w,h,col,grain=5,crump=0,age=0,seed=1):
    H,W=h*Q,w*Q;a=np.empty((H,W,3),np.float32);a[:]=col;a+=(noise(H,W,.5)*grain*.5+noise(H,W,2)*grain*.35+noise(H,W,26)*grain*.7)[...,None]
    if crump:
        z=np.zeros((H,W),np.float32);r=np.random.default_rng(seed);y,x=np.mgrid[0:H,0:W].astype(np.float32)
        for _ in range(int(26*crump)):
            t=r.uniform(0,np.pi);d=(x-r.uniform(0,W))*np.cos(t)+(y-r.uniform(0,H))*np.sin(t);z+=np.abs(d)*r.uniform(-1,1)*.02
        g=cv2.Sobel(blur(z,.6),cv2.CV_32F,1,1,ksize=3)+cv2.Sobel(blur(z,.6),cv2.CV_32F,1,0,ksize=3);a+=np.clip(g*16*crump,-30,22)[...,None]
    if age:
        n=noise(H,W,34);a-=np.clip(n,0,3)[...,None]*np.array([3,7,16],np.float32)*age
    return a
def edge(a,m,k=.22,s=7):
    """old paper is darker near its edges"""
    e=np.clip(1-blur(m,s),0,1)*2;return a*(1-k*np.clip(e,0,1)[...,None]*np.array([.7,1,1.5],np.float32))
def fold(a,y,x=None):
    H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=(yy/Q-y) if x is None else (xx/Q-x);a*=(1+.055*np.exp(-((d+1.6)/1.3)**2)-.10*np.exp(-((d-.3)/.8)**2)-.035*np.clip(1-d/26,0,1)*(d>0))[...,None]
def draw(a,fn,al=1.,soft=0):
    """vector ink on a picture"""
    im=Image.new('RGBA',(a.shape[1],a.shape[0]),(0,0,0,0));fn(ImageDraw.Draw(im),im);b=np.array(im).astype(np.float32);
    if soft:b=np.dstack([b[...,:3],b[...,3]]);b[...,3]=blur(b[...,3],soft)
    k=b[...,3:]/255*al;a[:]=a*(1-k)+b[...,:3]*k
def seal(d,x,y,r,c=(196,38,28,255),o=(246,240,226,255)):
    k=r/22*Q;x*=Q;y*=Q;R=lambda *a:[(v-22)*k+(x if i%2==0 else y) for i,v in enumerate(a)]
    d.ellipse(R(1,1,43,43),fill=c);d.ellipse(R(3,3,41,41),fill=o);d.ellipse(R(4.5,4.5,39.5,39.5),fill=c)
    for q in(8,12):
        for a in(145,-35):d.arc(R(22-q,15-q,22+q,15+q),a,a+70,fill=o,width=max(1,int(1.7*k)))
    d.polygon(R(22,14,14.5,36,17,36,22,20.5,27,36,29.5,36),fill=o);d.rectangle(R(17.5,28,26.5,29.8),fill=o);d.polygon(R(15.5,14.5,22,9.5,28.5,14.5,22,19.5),fill=o);d.ellipse(R(19.4,11.9,24.6,17.1),fill=c)
def wax(a,x,y,r,col,mark):
    H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);X=(xx/Q-x)/r;Y=(yy/Q-y)/r;t=np.arctan2(Y,X);R=np.hypot(X,Y)/(1+.06*np.sin(t*5+1)+.05*np.sin(t*3)+.03*np.sin(t*9));m=np.clip((1-R)*r*1.5,0,1);z=np.where(R<.72,.55,np.clip(1-((R-.86)/.16)**2,0,1))
    im=Image.new('L',(W,H),0);mark(ImageDraw.Draw(im),x,y,r);mk=np.array(im).astype(np.float32)/255;z=blur(z+mk*.5,.45);gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(z,cv2.CV_32F,0,1,ksize=5);l=np.clip(1-(gx+gy)*.16,.45,1.9);sh=np.zeros_like(m);d=2*Q;sh[d:,d:]=m[:-d,:-d];sh=blur(sh,1.6);a*=(1-.5*sh*(1-m))[...,None];c=np.clip(np.array(col,np.float32)*l[...,None]+np.clip(l-1.35,0,1)[...,None]*120,0,255);a[:]=a*(1-m[...,None])+c*m[...,None]
def feather(a,x,y,L,rot,dark=(30,27,25)):
    H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);t=np.radians(rot);u=((xx/Q-x)*np.cos(t)+(yy/Q-y)*np.sin(t))/L;v=(-(xx/Q-x)*np.sin(t)+(yy/Q-y)*np.cos(t))/L+.05*np.sin(u*3);w=.145*np.clip(np.sin(np.clip((u+.32)/.84,0,1)*np.pi),0,1)**.7*(1-.35*np.clip(u,0,1));bar=.5+.5*np.sin((u*1.0-np.abs(v)*1.6)*L*2.0);gap=((np.sin(u*23)>.93)&(np.abs(v)>w*.45));m=np.clip((w-np.abs(v))*L*2,0,1)*(1-gap);q=np.clip((.009-np.abs(v))*L*2.4,0,1)*((u>-.56)&(u<.5));al=np.maximum(m,q);sh=np.zeros_like(al);d=2*Q;sh[d:,d:]=al[:-d,:-d];a*=(1-.42*blur(sh,1.5)*(1-al))[...,None];c=np.array(dark,np.float32)*(1+.9*bar*np.clip(1-np.abs(v)/np.maximum(w,.01),0,1)*(v<0)+.35*bar)[...,None];c=c*(1-q[...,None])+np.array([205,196,176],np.float32)*q[...,None];a[:]=a*(1-al[...,None])+np.clip(c,0,255)*al[...,None]
def ring(a,x,y,r,k=.30):
    H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);t=np.arctan2(yy/Q-y,xx/Q-x);R=np.hypot(xx/Q-x,yy/Q-y);m=(np.exp(-((R-r)/1.1)**2)*(.6+.4*np.sin(t*2+1))+.16*(R<r))*k;a*=1-m[...,None]*np.array([.45,.75,1.],np.float32)
WHO=['thale','mila','osk','wren','jana','rusk','varga','holt','kett','lene','ada','line'];COL=dict(holt=(238,240,236),kett=(240,233,214),lene=(236,241,240),ada=(247,240,226),line=(236,229,208),thale2=(196,176,140),varga2=(250,244,226),osk2=(238,226,206),thale=(247,243,231),mila=(246,243,230),osk=(233,219,184),wren=(222,208,176),jana=(243,240,228),rusk=(243,234,240),varga=(214,212,186),diary=(248,245,234))
def letter(k):
    w,h=400,240;D=wood(w,h);pts=[(11,7),(390,5),(391,233),(9,235)];r=.35
    if k=='wren':pts=[(13,10),(120,6),(250,10),(388,6),(391,120),(386,232),(230,235),(90,231),(10,235),(8,130)];r=1.6
    if k=='mila':pts=[(11,9),(390,9),(391,234),(10,234)]
    if k=='osk':r=1.0
    m=mask(w,h,pts,r,seed=len(k));a=paper(w,h,COL[k],grain=5 if k!='rusk' else 2.5,crump={'wren':1.2,'osk':.35,'jana':.25}.get(k,.08),age={'osk':1.2,'wren':1.5,'varga':.5}.get(k,.25),seed=len(k)*3);a=edge(a,m,.34 if k in('wren','osk') else .16)
    fold(a,82);fold(a,158)
    if k in('wren','jana'):fold(a,0,200)
    if k=='thale':draw(a,lambda d,i:(seal(d,68,202,22,o=(247,243,231,255)),d.rectangle(S(132,29,380,29.8),fill=(196,38,28,255))));draw(a,lambda d,i:[d.rectangle(S(18+i_*5,13,20+i_*5,17+(i_*7%3)),fill=(120,112,100,255)) for i_ in range(0)])
    if k=='varga':
        def f(d,i):
            for n,c in enumerate(((70,74,48,255),(70,74,48,255))):d.rectangle(S(132,28+n*2.4,380,28.9+n*2.4),fill=c)
            c=(74,78,50,255);x,y=68,203
            for r0,r1,o in((24,10,c),(20,8.2,(214,212,186,255)),(17.5,7,c)):d.polygon([v*Q for q in range(10) for v in(x+(r0 if q%2==0 else r1)*np.sin(q*np.pi/5),y-(r0 if q%2==0 else r1)*np.cos(q*np.pi/5))],fill=o)
            d.rectangle(S(24,226,112,227.4),fill=c)
        draw(a,f,.86)
    if k=='rusk':
        def f(d,i):
            c=(120,70,128,255);d.rectangle(S(17,12,384,228),outline=c,width=int(1.1*Q));d.rectangle(S(20,15,381,225),outline=(170,130,176,255),width=int(.5*Q));f=F('great-vibes',42);d.text((68*Q,200*Q),'OR',font=f,fill=c,anchor='mm');d.rectangle(S(132,29,376,29.6),fill=c)
            for x,y in((17,12),(384,12),(17,228),(384,228)):d.ellipse(S(x-3,y-3,x+3,y+3),fill=c)
        draw(a,f,.8);H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);q=np.exp(-(((xx/Q-342)/30)**2+((yy/Q-198)/20)**2)**2);a*=1-.055*q[...,None]*np.array([.5,1,.3],np.float32)
    if k=='jana':
        ring(a,56,206,0.1,0)
        def f(d,i):# pressed flower
            for dx,dy,q in((0,0,1.),(16,10,.72)):
                x,y=52+dx,190+dy;d.line(S(x,y,x+3,y+16,x-3,y+34*q),fill=(92,110,70,255),width=int(1.3*Q),joint='curve')
                d.ellipse(S(x+2,y+14,x+13,y+20),fill=(112,130,84,255))
                for n in range(7):t=n*np.pi*2/7+.3;d.ellipse(S(x+7*q*np.cos(t)-4.4*q,y+7*q*np.sin(t)-4.4*q,x+7*q*np.cos(t)+4.4*q,y+7*q*np.sin(t)+4.4*q),fill=(126+n%2*18,120+n%2*14,176,255))
                d.ellipse(S(x-3*q,y-3*q,x+3*q,y+3*q),fill=(214,170,70,255))
        draw(a,f,.9,.25)
        def c(d,i):# the censor has read it: a stamp with no words
            j=Image.new('RGBA',i.size,(0,0,0,0));e=ImageDraw.Draw(j);e.ellipse(S(88,186,124,222),outline=(186,48,40,255),width=int(1.6*Q));e.ellipse(S(92,190,120,218),outline=(186,48,40,255),width=int(.7*Q));e.line(S(80,212,132,196),fill=(186,48,40,255),width=int(1.4*Q));e.line(S(81,216,133,200),fill=(186,48,40,255),width=int(1.4*Q));i.paste(j)
        draw(a,c,.55,.2)
    if k=='mila':
        for y in range(36,230,19):draw(a,lambda d,i:d.rectangle(S(12,y,390,y+.6),fill=(150,176,196,255)),.55)
        draw(a,lambda d,i:d.rectangle(S(126,10,126.8,234),fill=(214,120,108,255)),.6);ring(a,64,206,20,.34)
    if k=='osk':
        draw(a,lambda d,i:[d.rectangle(S(20,178+n*7,20+88-(n*37%30),180+n*7),fill=(90,76,56,255)) for n in range(7)],.13,.4);ring(a,86,200,17,.28);ring(a,40,214,13,.18)
        def f(d,i):
            for x,y,r in((30,222,2.4),(36,226,1.1),(27,216,.8),(104,184,1.4)):d.ellipse(S(x-r,y-r,x+r,y+r),fill=(32,44,40,255))
        draw(a,f,.85)
    if k=='wren':feather(a,66,204,70,-28)
    if k=='holt':# the press office: a stripe, a seal and a number
        draw(a,lambda d,i:(d.rectangle(S(132,29,380,30.4),fill=(44,56,86,255)),d.ellipse(S(43,177,93,227),outline=(44,56,86,255),width=int(1.8*Q)),d.ellipse(S(47,181,89,223),outline=(44,56,86,255),width=int(.7*Q)),d.polygon([v*Q for q in range(10) for v in(68+(16 if q%2==0 else 6.5)*np.sin(q*np.pi/5),202-(16 if q%2==0 else 6.5)*np.cos(q*np.pi/5))],fill=(44,56,86,255)),d.rectangle(S(26,196,110,208),fill=(238,240,236,255),outline=(172,44,36,255),width=int(1.2*Q)),[d.rectangle(S(32+n*13,199.4,41+n*13,204.6),fill=(172,44,36,255)) for n in range(6)]),.88,.15)
    if k=='varga2':# the President's own: gold, ribbon and wax
        def f(d,i):
            g=(178,138,52,255);d.rectangle(S(13,8,388,232),outline=g,width=int(2.2*Q));d.rectangle(S(16.6,11.6,384.4,228.4),outline=(210,178,96,255),width=int(.7*Q));d.rectangle(S(132,29,372,30.2),fill=(150,34,26,255))
            for x,y in((20,225),(381,225)):d.polygon([v*Q for q in range(10) for v in(x+(6 if q%2==0 else 2.4)*np.sin(q*np.pi/5),y-(6 if q%2==0 else 2.4)*np.cos(q*np.pi/5))],fill=g)
            d.polygon(S(58,200,50,226,58,221,64,228,70,200),fill=(150,34,26,255));d.polygon(S(70,200,72,228,79,221,87,226,79,200),fill=(176,44,34,255))
        draw(a,f,.92);wax(a,68,196,17,(176,30,24),lambda d,x,y,r:d.polygon([v*Q for q in range(10) for v in(x+(11 if q%2==0 else 4.6)*np.sin(q*np.pi/5),y-(11 if q%2==0 else 4.6)*np.cos(q*np.pi/5))],fill=255))
    if k=='thale2':# the back of a coal sack, and thumbs that have been moving coal
        def f(d,i):
            for y in range(12,234,5):d.rectangle(S(11,y,390,y+.7),fill=(150,128,92,255))
            for x in range(14,390,5):d.rectangle(S(x,9,x+.6,234),fill=(158,136,100,255))
        draw(a,f,.34);r_=np.random.default_rng(9);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32);sm=np.zeros(a.shape[:2],np.float32)
        for x,y,rx,ry,k_ in((40,206,26,12,.5),(96,218,34,9,.38),(372,216,22,10,.4),(20,150,10,22,.3),(384,40,9,16,.3)):sm=np.maximum(sm,k_*np.exp(-(((xx/Q-x)/rx)**2+((yy/Q-y)/ry)**2)))
        a*=(1-sm*(.75+.5*noise(*sm.shape,3)))[...,None]
        def t(d,i):
            for x,y in((350,212),(362,220)):[d.ellipse(S(x-r,y-r*1.3,x+r,y+r*1.3),outline=(40,34,30,255),width=int(.7*Q)) for r in(2,4,6,8)]
            c=(48,40,34,255);d.line(S(56,214,56,186),fill=c,width=int(1.6*Q));[d.ellipse(S(56+q*2-(12 if q<0 else 0),y-4,56+q*2+(12 if q>0 else 0),y+3),fill=c) for q,y in((-1,204),(1,198),(-1,192))];d.ellipse(S(49,174,63,188),fill=c);d.ellipse(S(53,178,59,184),fill=(196,176,140,255))
        draw(a,t,.72,.2)
    if k=='osk2':# the back of a cellar's wallpaper: the roses come through
        def f(d,i):
            for x in range(18,400,42):d.rectangle(S(x,9,x+15,234),fill=(206,170,150,255));d.rectangle(S(x+18,9,x+19,234),fill=(170,150,120,255))
            for n,x in enumerate(range(26,400,42)):
                for y in range(26+(n%2)*28,234,56):[d.ellipse(S(x+6*np.cos(t)-4.5,y+6*np.sin(t)-4.5,x+6*np.cos(t)+4.5,y+6*np.sin(t)+4.5),fill=(186,104,92,255)) for t in np.arange(5)*1.257];d.ellipse(S(x-3,y-3,x+3,y+3),fill=(150,70,64,255));d.ellipse(S(x+6,y+8,x+16,y+13),fill=(120,130,90,255))
        draw(a,f,.17,.5);ring(a,86,204,17,.26);ring(a,42,212,12,.2)
    if k=='kett':# the back of a proof: crop marks, and a thumb
        def f(d,i):
            for x,y,sx,sy in((22,18,1,1),(380,18,-1,1),(22,226,1,-1),(380,226,-1,-1)):d.line(S(x,y,x+12*sx,y),fill=(90,84,76,255),width=int(.7*Q));d.line(S(x,y,x,y+12*sy),fill=(90,84,76,255),width=int(.7*Q))
            for n in range(6):x=30+n*14;d.rectangle(S(x,196,x+9,214),outline=(70,64,58,255),width=int(.8*Q));d.rectangle(S(x+2,199+(n*7)%5,x+7,211),fill=(70,64,58,150))
        draw(a,f,.7,.2);ring(a,352,214,9,.34);ring(a,360,206,7,.22)
    if k=='lene':# a temperature chart, turned over: the grid shows through
        def f(d,i):
            for x in range(20,392,12):d.rectangle(S(x,12,x+.4,232),fill=(120,170,176,255))
            for y in range(14,234,12):d.rectangle(S(12,y,390,y+.4),fill=(120,170,176,255))
        draw(a,f,.32)
        def c(d,i):
            d.rectangle(S(44,184,92,226),fill=(236,241,240,255),outline=(176,50,44,255),width=int(1.3*Q));d.rectangle(S(64,190,72,220),fill=(196,44,36,255));d.rectangle(S(53,201,83,209),fill=(196,44,36,255))
        draw(a,c,.8,.2)
    if k=='ada':# palace paper, with the old monogram cut out
        def f(d,i):d.rectangle(S(18,13,383,227),outline=(176,146,86,255),width=int(.9*Q));d.rectangle(S(21,16,380,224),outline=(206,184,130,255),width=int(.5*Q));d.ellipse(S(48,180,92,224),outline=(176,146,86,255),width=int(1.2*Q))
        draw(a,f,.85);xx_,yy_=np.meshgrid(np.arange(a.shape[1]),np.arange(a.shape[0]));q=np.hypot(xx_/Q-70,yy_/Q-202)<17;a[q]=np.array((52,24,15),np.float32);z=np.hypot(xx_/Q-70,yy_/Q-202);a*=(1-.25*np.exp(-((z-18)/1.3)**2))[...,None]
    if k=='line':# the rival's own paper: page four, corrections
        def f(d,i):
            d.rectangle(S(132,29,380,29.6),fill=(27,24,21,255));d.rectangle(S(132,31,380,31.4),fill=(27,24,21,255));d.rectangle(S(24,186,112,224),outline=(27,24,21,255),width=int(1.2*Q));d.rectangle(S(30,191,106,196),fill=(27,24,21,255));[d.rectangle(S(30,201+n*6,106-(n*17)%30,203+n*6),fill=(90,84,76,255)) for n in range(4)]
        draw(a,f,.8)
    if k=='diary':
        draw(a,lambda d,i:[d.rectangle(S(12,y,390,y+.6),fill=(196,194,180,255)) for y in range(52,232,18)],.8)
        def f(d,i):d.rounded_rectangle(S(44,190,92,224),2*Q,outline=(27,24,21,255),width=int(1.6*Q));d.rectangle(S(49,195,87,201),fill=(27,24,21,255));d.rectangle(S(49,205,66,219),fill=(27,24,21,255));[d.rectangle(S(70,205+n*4.2,87,207+n*4.2),fill=(27,24,21,255)) for n in range(4)]
        draw(a,f,.75)
    if k=='mila':
        for x in range(20,386,14):cv2.circle(m,(int(x*Q),int(14*Q)),int(2.5*Q),0.,-1,cv2.LINE_AA)
    lay(D,a,m,6)
    if k=='mila':
        def f(d,i):
            for x in range(20,386,14):d.arc(S(x-3,2,x+3,17),100,350,fill=(52,50,50,255),width=int(1.4*Q));d.arc(S(x-3.4,1.7,x+2.6,16.7),150,280,fill=(170,168,166,255),width=int(.7*Q))
        draw(D,f)
    save('l_'+k,D)
# ---------- envelopes
ENV=dict(holt=(196,200,196),kett=(214,196,158),lene=(226,234,234),ada=(240,230,210),line=(214,202,170),thale2=(184,162,124),varga2=(244,234,206),osk2=(222,206,180),thale=(226,214,182),mila=(206,176,126),osk=(212,190,146),wren=(214,198,164),jana=(238,234,222),rusk=(226,206,226),varga=(168,170,136),diary=(226,214,182))
def stampy(a,x,y,k):
    def f(d,i):
        d.rectangle(S(x-19,y-23,x+19,y+23),fill=(246,242,230,255))
        for q in range(-23,24,4):
            for sx in(-19,19):d.ellipse(S(x+sx-1.3,y+q-1.3,x+sx+1.3,y+q+1.3),fill=tuple(ENV[k])+(255,))
        for q in range(-19,20,4):
            for sy in(-23,23):d.ellipse(S(x+q-1.3,y+sy-1.3,x+q+1.3,y+sy+1.3),fill=tuple(ENV[k])+(255,))
        c={'jana':(60,96,120,255),'rusk':(110,60,120,255),'varga':(70,74,48,255)}.get(k,(176,44,34,255));d.rectangle(S(x-15,y-19,x+15,y+19),fill=c);w=(244,238,222,255)
        if k=='varga':d.polygon([v*Q for q in range(10) for v in(x+(11 if q%2==0 else 4.6)*np.sin(q*np.pi/5),y-3-(11 if q%2==0 else 4.6)*np.cos(q*np.pi/5))],fill=w)
        else:d.rectangle(S(x-11,y+2,x+11,y+11),fill=w);d.polygon(S(x-13,y+2,x,y-6,x+13,y+2),fill=w);d.pieslice(S(x-5,y-13,x+5,y-3),180,360,fill=w);[d.rectangle(S(x-9+n*5,y+4,x-7+n*5,y+11),fill=c) for n in range(4)]
        d.rectangle(S(x-13,y+13.4,x+13,y+14.6),fill=w)
    draw(a,f)
    def p(d,i):
        for r in(17,12.5):d.ellipse(S(x-24-r,y+8-r,x-24+r,y+8+r),outline=(40,36,34,255),width=int(1.1*Q))
        for n in range(5):
            t=np.linspace(0,1,24);d.line([v*Q for q in t for v in(x-8+q*46,y-4+n*6+2*np.sin(q*11))],fill=(40,36,34,255),width=int(.9*Q))
    draw(a,p,.62,.18)
def envfront(k):
    w,h=400,240;D=wood(w,h,(84,31,20));pts=[(38,34),(364,28),(367,206),(41,212)]
    if k=='wren':pts=[(96,36),(300,30),(306,206),(98,212)]
    m=mask(w,h,pts,1.2 if k=='wren' else .3,seed=5);a=paper(w,h,ENV[k],5,crump={'wren':1,'jana':.3}.get(k,.12),age={'osk':1,'wren':1.4}.get(k,.3),seed=7);a=edge(a,m,.2)
    if k=='thale':
        draw(a,lambda d,i:(seal(d,72,62,17,o=tuple(ENV[k])+(255,)),d.rectangle(S(98,68,230,69),fill=(196,38,28,255))))
    if k=='rusk':draw(a,lambda d,i:(d.rectangle(S(46,40,358,200),outline=(150,104,156,255),width=int(.8*Q)),d.text((72*Q,62*Q),'OR',font=F('great-vibes',26),fill=(120,70,128,255),anchor='mm')),.85)
    if k=='jana':
        for n in range(-2,60):
            c=(186,60,50,255) if n%2 else (60,86,130,255);draw(a,lambda d,i:None,0)
        def f(d,i):
            c=[(186,60,50,255),(60,86,130,255)]
            for n in range(40):
                x=36+n*9;d.polygon(S(x,28,x+4.5,28,x+1.5,37,x-3,37),fill=c[n%2]);d.polygon(S(x,203,x+4.5,203,x+1.5,213,x-3,213),fill=c[n%2])
        draw(a,f,.75)
    if k=='varga':draw(a,lambda d,i:(d.rectangle(S(46,192,210,195),fill=(70,74,48,255)),d.polygon([v*Q for q in range(10) for v in(72+(15 if q%2==0 else 6.2)*np.sin(q*np.pi/5),62-(15 if q%2==0 else 6.2)*np.cos(q*np.pi/5))],fill=(70,74,48,255))),.8)
    if k in('mila','osk','kett','line','thale2','osk2'):# an office envelope, used many times: a column of crossed-out names
        def f(d,i):
            for n in range(4):y=52+n*13;d.rectangle(S(52,y+9,176,y+9.6),fill=(110,84,50,255));d.line([v*Q for q in np.linspace(0,1,30) for v in(58+q*(70+n*11%34),y+4+2.4*np.sin(q*(26+n*5)))],fill=(60,56,60,255),width=int(1.*Q));d.line(S(54,y+6,60+(76+n*11%34),y+2),fill=(150,44,36,255),width=int(1.2*Q))
        draw(a,f,.7)
    if k in('thale','jana','rusk','varga','holt','lene','ada','varga2'):stampy(a,332,64,k)
    lay(D,a,m,7)
    if k=='wren':
        def f(d,i):
            for c,o in(((70,40,22,255),.8),((196,160,110,255),0)):d.line(S(200+o,30+o,202+o,210+o),fill=c,width=int(1.8*Q));d.line(S(97+o,122+o,304+o,118+o),fill=c,width=int(1.8*Q));d.arc(S(184+o,104+o,202+o,120+o),20,340,fill=c,width=int(1.8*Q));d.arc(S(202+o,103+o,220+o,119+o),200,520,fill=c,width=int(1.8*Q))
        draw(D,f);feather(D,226,112,96,-38)
    save('ef_'+k,D)
def envback(k):
    for st in(0,1):
        w,h=320,240;D=wood(w,h,(84,31,20));base=np.array(ENV[k],np.float32);X0,X1,Y0,Y1=22,298,70,226;pts=[(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)];a=paper(w,h,ENV[k],5,crump=.12 if k!='wren' else 1,age=.4,seed=9)
        if st:# flap up
            f_=mask(w,h,[(X0+2,Y0),(150,2),(170,2),(X1-2,Y0)],.2,3);b=paper(w,h,base*.86,4,seed=2);lay(D,b,f_,5);inn=mask(w,h,pts,.2,4);lay(D,np.broadcast_to(base*.42,a.shape).copy(),inn,6)
            low=mask(w,h,[(X0,Y0),(160,152),(X1,Y0),(X1,Y1),(X0,Y1)],.2,5);lay(D,a,low,2.5,.5)
        else:lay(D,a,mask(w,h,pts,.3,4),7)
        lf=mask(w,h,[(X0,Y0),(150,150),(X0,Y1)],.2,6)*0+mask(w,h,[(X0,Y1),(160,138),(X1,Y1)],.2,6);t=a*1.03;sh=blur(lf,2.2);
        body=mask(w,h,pts,.3,4);D*=(1-.28*np.clip(sh-lf,0,1)*body)[...,None];D[:]=D*(1-lf[...,None])+t*lf[...,None]
        if not st:
            fl=mask(w,h,[(X0,Y0),(X1,Y0),(172,160),(148,160)],.25,8);lay(D,a*1.0+4,fl,3,.5)
            if k=='varga2':wax(D,160,152,19,(176,30,24),lambda d,x,y,r:d.polygon([v*Q for q in range(10) for v in(x+(12 if q%2==0 else 5)*np.sin(q*np.pi/5),y-(12 if q%2==0 else 5)*np.cos(q*np.pi/5))],fill=255))
            elif k=='ada':wax(D,160,152,17,(176,140,70),lambda d,x,y,r:d.ellipse(S(x-6,y-6,x+6,y+6),fill=255))
            elif k=='holt':wax(D,160,152,17,(60,66,84),lambda d,x,y,r:(d.rectangle(S(x-8,y-1.4,x+8,y+1.4),fill=255),d.rectangle(S(x-1.4,y-8,x+1.4,y+8),fill=255)))
            elif k in('thale','varga'):wax(D,160,152,17,(176,30,24) if k=='thale' else (74,80,46),lambda d,x,y,r:(d.polygon(S(x,y-8,x-6,y+9,x-3.5,y+9,x,y-1,x+3.5,y+9,x+6,y+9),fill=255) if k=='thale' else d.polygon([v*Q for q in range(10) for v in(x+(10 if q%2==0 else 4.2)*np.sin(q*np.pi/5),y-(10 if q%2==0 else 4.2)*np.cos(q*np.pi/5))],fill=255)))
            elif k=='rusk':wax(D,160,152,18,(116,58,130),lambda d,x,y,r:d.text((x*Q,y*Q),'R',font=F('great-vibes',22),fill=255,anchor='mm'))
            elif k in('mila','osk','kett','line','thale2','osk2'):
                def f(d,i):
                    for y in(140,178):d.ellipse(S(151,y-9+2,171,y+11),fill=(60,40,24,90));d.ellipse(S(150,y-10,170,y+10),fill=(150,56,40,255));d.ellipse(S(157,y-3,163,y+3),fill=(214,196,160,255))
                    d.line(S(152,136,170,170,151,182,168,142,152,174),fill=(236,226,200,255),width=int(1.3*Q))
                draw(D,f)
            elif k=='jana':# opened by the censor and taped shut
                def f(d,i):d.polygon(S(86,146,232,142,233,162,87,166),fill=(232,214,160,255));[d.line(S(90+n*12,146.5-(n*.3),98+n*12,165-(n*.3)),fill=(186,48,40,255),width=int(1.4*Q)) for n in range(12)]
                draw(D,f,.8)
            else:feather(D,160,150,90,-20)
        save(f'eb_{k}{st}',D)
# ---------- photographs
POST=os.environ.get('POSTERS','/home/claude/shoot/k')
def ink(n):# a poster, printed in flat colours on cheap paper: a little uneven, a little worn
    a=cv2.cvtColor(cv2.imread(f'{POST}/{n}.png'),cv2.COLOR_BGR2RGB).astype(np.float32);h,w=a.shape[:2];r=np.random.default_rng(3);g=cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),1.6);b=cv2.GaussianBlur(r.normal(size=(h//16+1,w//16+1)).astype(np.float32),(0,0),2);b=cv2.resize(b,(w,h),interpolation=cv2.INTER_CUBIC);return np.clip(a*(1+.035*g/g.std()*.6+.02*b/b.std())[...,None],0,255)
def photos():
    import photos as PH
    for k in WHO:
        for f in'nwh':
            photo(k,f,cv2.resize(ink(f'{k}_{f}'),(288,372),interpolation=cv2.INTER_AREA))
def photo(k,f,L):
    # light, lens and film: soft shading over the flat drawing, grain, then a sepia print with a white border
    h,w=L.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);c=L*(1.03-.10*(((x/w-.45)*1.15)**2+(y/h-.42)**2))[...,None]
    W_,H_=130,164;bw,bh=108,140;im=np.zeros((H_*Q,W_*Q,3),np.float32);al=np.zeros((H_*Q,W_*Q),np.float32);x0,y0=int((W_-bw)/2*Q),int(18*Q);im[y0:y0+bh*Q,x0:x0+bw*Q]=np.array([246,241,228]);im[y0:y0+bh*Q,x0:x0+bw*Q]+=(noise(bh*Q,bw*Q,2)*2.5)[...,None]
    q=cv2.resize(c,(96*Q,124*Q),interpolation=cv2.INTER_CUBIC);im[y0+6*Q:y0+130*Q,x0+6*Q:x0+102*Q]=q
    al[y0:y0+bh*Q,x0:x0+bw*Q]=1
    # wavy trimmed edge, like old prints
    for n in range(0,bw+1,4):
        for yy in(y0,y0+bh*Q):cv2.circle(al,(x0+n*Q,yy),int(1.2*Q),0.,-1,cv2.LINE_AA)
    for n in range(0,bh+1,4):
        for xx in(x0,x0+bw*Q):cv2.circle(al,(xx,y0+n*Q),int(1.2*Q),0.,-1,cv2.LINE_AA)
    # gloss and a bent corner
    Y,X=np.mgrid[0:H_*Q,0:W_*Q].astype(np.float32);gl=np.clip(1-np.abs((X+Y*.6)/Q-96)/17,0,1)*.10+np.clip(1-np.abs((X+Y*.6)/Q-128)/5,0,1)*.07;im=im+(255-im)*gl[...,None]
    dd=(X/Q-(W_-bw)/2)+(Y/Q-18)-(bw+bh-15);im*=(1-.30*np.exp(-(dd/1.0)**2)+.16*np.exp(-((dd+2)/1.4)**2))[...,None]
    M=cv2.getRotationMatrix2D((W_*Q/2,H_*Q/2),{'n':3.,'w':2.,'h':4.}[f],1);im=cv2.warpAffine(im,M,(W_*Q,H_*Q),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);al=cv2.warpAffine(al,M,(W_*Q,H_*Q))
    sh=np.zeros_like(al);d=4*Q;sh[d:,d-Q:]=al[:-d,:-(d-Q)];sh=blur(sh,2.2)*.5;A=al+(1-al)*sh;im=np.clip(im,0,255)*al[...,None]/np.maximum(A,1e-3)[...,None]
    # the paper clip: over the photograph in front, behind the letter it would continue
    ci=Image.new('RGBA',(W_*Q,H_*Q),(0,0,0,0))
    def wire(d,o,c,wd):
        t=lambda pts:[(v+o)*Q for v in pts];r=lambda x0,y0,x1,y1,a,b:d.arc(t([x0,y0,x1,y1]),a,b,fill=c,width=int(wd*Q));X_=24
        d.line(t([X_,12,X_,38]),fill=c,width=int(wd*Q));r(X_-.9,3,X_+14.9,20,180,360);d.line(t([X_+14,11,X_+14,46]),fill=c,width=int(wd*Q));r(X_+2.1,38,X_+14.9,52,0,180);d.line(t([X_+3,45,X_+3,17]),fill=c,width=int(wd*Q));r(X_+2.1,11,X_+11,22,180,360);d.line(t([X_+10.2,17,X_+10.2,36]),fill=c,width=int(wd*Q))
    s_=Image.new('RGBA',ci.size,(0,0,0,0));wire(ImageDraw.Draw(s_),1.6,(20,14,10,150),2.2);s_=s_.filter(ImageFilter.GaussianBlur(1.1*Q));e=ImageDraw.Draw(ci);wire(e,0,(86,88,94,255),2.1);wire(e,-.25,(176,180,188,255),1.3);wire(e,-.5,(244,246,250,255),.5);ci=Image.alpha_composite(s_,ci).rotate(9,resample=Image.BICUBIC,center=(31*Q,28*Q));C=np.array(ci).astype(np.float32);ca=C[...,3]/255
    na=ca+A*(1-ca);im=(C[...,:3]*ca[...,None]+im*(A*(1-ca))[...,None])/np.maximum(na,1e-3)[...,None];save(f'ph_{k}_{f}',im,na)
def signs():
    I_={'thale':('mrs-saint-delafield','Corvin Thale',40,(26,28,66)),'mila':('homemade-apple','Mila Dray',21,(52,50,54)),'osk':('nothing-you-could-do','Osk Barrent',25,(26,58,48)),'jana':('la-belle-aurore','Jana',30,(34,48,112)),'rusk':('great-vibes','Odile Rusk',33,(98,44,110)),'varga':('mr-dafoe','H. Varga',30,(28,34,30)),'holt':('herr-von-muellerhoff','Ines Holt',28,(40,50,82)),'kett':('covered-by-your-grace','B. Kett',27,(40,36,44)),'lene':('gochi-hand','Lene',30,(30,70,90)),'ada':('la-belle-aurore','Ada Stenn',30,(74,48,72)),'line':('reenie-beanie','T. M. L.',38,(40,36,34))}
    for k,(fn,t,s,c) in I_.items():
        f=F(fn,s);bb=f.getbbox(t);w=(bb[2]-bb[0])//Q+12;h=(bb[3]-bb[1])//Q+8;im=Image.new('L',((w+16)*Q,(h+12)*Q),0);d=ImageDraw.Draw(im);d.text((6*Q-bb[0],7*Q-bb[1]),t,font=f,fill=255)
        X=(w+16)*Q;y=(h+3)*Q
        if k=='thale':d.line([v for q in np.linspace(0,1,50) for v in(X*.16+q*X*.78,y-3*Q+3.5*Q*np.sin(q*5+2.6))],fill=255,width=int(.7*Q))
        if k=='varga':d.line([v for q in np.linspace(0,1,50) for v in(X*.06+q*X*.88,y-1*Q-4*Q*q)],fill=255,width=int(1.6*Q))
        if k=='rusk':d.line([v for q in np.linspace(0,1,60) for v in(X*.2+q*X*.7+7*Q*np.sin(q*9),y-2*Q+3*Q*np.sin(q*9+1.6))],fill=255,width=int(.8*Q))
        a=np.array(im.rotate({'thale':3,'varga':4,'osk':1,'jana':5,'mila':3,'rusk':2}.get(k,3),resample=Image.BICUBIC,expand=False)).astype(np.float32)/255
        a=np.clip(a*(1.25+.25*noise(*a.shape,3)),0,1);a=a[:a.shape[0]//Q*Q,:a.shape[1]//Q*Q];save('sg_'+k,np.broadcast_to(np.array(c,np.float32),a.shape+(3,)).copy(),a)
    # the birds sign with a bird
    im=Image.new('L',(74*Q,40*Q),0);d=ImageDraw.Draw(im);d.ellipse(S(22,12,46,30),fill=255);d.ellipse(S(38,6,53,20),fill=255);d.polygon(S(51,11,60,13,51,16),fill=255);d.polygon(S(26,20,6,8,12,24),fill=255);d.polygon(S(30,16,20,30,42,24),fill=90);d.line(S(34,29,33,36,29,37),fill=255,width=int(1.2*Q));d.line(S(39,29,39,36,43,37),fill=255,width=int(1.2*Q));d.ellipse(S(45,10,47.4,12.4),fill=0);d.line(S(22,37.4,54,36.6),fill=255,width=int(1.2*Q));a=np.array(im).astype(np.float32)/255;a=np.clip(a*(.85+.22*noise(*a.shape,1.2)),0,1);save('sg_wren',np.broadcast_to(np.array((58,38,26),np.float32),a.shape+(3,)).copy(),a)
    # Pim signs too, under his mother
    im=Image.new('L',(44*Q,30*Q),0);d=ImageDraw.Draw(im);d.text((4*Q,0),'PIM',font=F('gochi-hand',21),fill=255);a=np.array(im.rotate(-5,resample=Image.BICUBIC)).astype(np.float32)/255;a*=np.clip(.75+.5*noise(*a.shape,.7),.2,1);save('sg_pim',np.broadcast_to(np.array((196,60,40),np.float32),a.shape+(3,)).copy(),a)
    for n,t in(('sent','SENT'),('spedita','SPEDITA')):
        f=F('league',30);w=int(f.getlength(t)/Q)+26;im=Image.new('L',(w*Q,56*Q),0);d=ImageDraw.Draw(im);d.rounded_rectangle(S(4,8,w-5,46),4*Q,outline=255,width=int(2.6*Q));d.text((w*Q/2,27*Q),t,font=f,fill=255,anchor='mm');a=np.array(im.rotate(6,resample=Image.BICUBIC)).astype(np.float32)/255;a*=np.clip(.86+.35*noise(*a.shape,1)+.2*noise(*a.shape,5),.15,1);save('st_'+n,np.broadcast_to(np.array((196,30,22),np.float32),a.shape+(3,)).copy(),a)
# ---------- Pim's drawings, in wax crayon
class Cr:
    def __init__(s,seed):
        s.w,s.h=400,240;s.r=np.random.default_rng(seed);s.a=paper(400,240,(249,246,236),4,crump=.35,seed=seed);s.t=np.clip(.62+.42*noise(240*Q,400*Q,.5)+.12*noise(240*Q,400*Q,3),0,1)
    def ln(s,c,wd,pts,wob=1.1,closed=False,press=1.):
        P=np.array(pts,np.float32).reshape(-1,2);
        if closed:P=np.vstack([P,P[:1]])
        O=[]
        for a,b in zip(P,P[1:]):
            n=max(2,int(np.hypot(*(b-a))/5));O+=[a+(b-a)*i/n for i in range(n)]
        O.append(P[-1]);O=np.array(O);O+=np.stack([np.convolve(s.r.normal(size=len(O)+2),[.3,.4,.3],'valid')[:len(O)] if len(O)>2 else np.zeros(len(O)) for _ in(0,1)],1)*wob
        m=np.zeros((240*Q,400*Q),np.uint8);cv2.polylines(m,[np.int32(O*Q*8)],False,255,max(1,int(wd*Q)),cv2.LINE_AA,3);s.put(m,c,press)
    def put(s,m,c,press=1.):
        a=np.clip(blur(m.astype(np.float32)/255,.25)*np.clip(s.t*1.25*press,0,1),0,1)[...,None];s.a=s.a*(1-a)+(np.array(c,np.float32)*(.55+.45*s.a/250))*a
    def sc(s,c,pts,wd=2.2,gap=3.,ang=-55,press=.85):
        """colour in by scribbling, going over the edge a little"""
        P=np.array(pts,np.float32).reshape(-1,2);k=np.zeros((240*Q,400*Q),np.uint8);cv2.fillPoly(k,[np.int32(P*Q)],255);t=np.radians(ang);d=np.array([np.cos(t),np.sin(t)]);n=np.array([-d[1],d[0]]);u=P@n;m=np.zeros((240*Q,400*Q),np.uint8);L=[]
        for o in np.arange(u.min()+1,u.max(),gap):
            v=P@d;q=np.arange(v.min()-2,v.max()+2,1.);X=(q[:,None]*d+o*n);ix=np.clip((X*Q).astype(int),0,[400*Q-1,240*Q-1]);ins=k[ix[:,1],ix[:,0]]>0
            if ins.any():a,b=X[ins][0],X[ins][-1];e=s.r.normal(size=4)*1.5;L+=[a+e[:2],b+e[2:]] if len(L)//2%2==0 else [b+e[2:],a+e[:2]]
        if len(L)>1:cv2.polylines(m,[np.int32(np.array(L)*Q*8)],False,255,int(wd*Q),cv2.LINE_AA,3);s.put(m,c,press)
    def ci(s,c,x,y,r,wd=2,ry=None,fill=None):
        t=np.linspace(0,2*np.pi,22);p=np.stack([x+r*np.cos(t),y+(ry or r)*np.sin(t)],1)
        if fill:s.sc(fill,p,2,2.6,ang=s.r.uniform(-70,-20))
        s.ln(c,wd,p,.7)
    def man(s,x,y,h,c,hair=None,smile=True,hat=None,arms=0,dress=False,skin=(236,190,160)):
        """head, body, sticks: feet at x,y"""
        u=h/10;K=(40,36,40);b=[x-u*1.3,y-u*6,x+u*1.3,y-u*6,x+u*(2.3 if dress else 1.5),y-u*2.4,x-u*(2.3 if dress else 1.5),y-u*2.4];s.sc(c,b,2.2,2.6);s.ln(K,1.6,b,.7,True)
        for q in(-1,1):s.ln(K,1.8,[x+q*u*.7,y-u*2.4,x+q*u*.8,y,x+q*u*1.5,y]);s.ln(K,1.8,[x+q*u*1.3,y-u*5.6,x+q*u*3,y-u*(4 if not arms else 5.6+arms)]);[s.ln(K,1.2,[x+q*u*3,y-u*(4 if not arms else 5.6+arms),x+q*u*3+dx*u*.6,y-u*(4 if not arms else 5.6+arms)+dy*u*.6],.2) for dx,dy in((q,-.4),(q,.5),(0,1 if not arms else -1))]
        s.ci(K,x,y-u*8,u*2,1.8,fill=skin)
        for q in(-1,1):s.ci(K,x+q*u*.7,y-u*8.3,max(.8,u*.16),1.6)
        s.ln((196,50,40),1.7,[x-u*.9,y-u*7.2,x-u*.4,y-u*(6.8 if smile else 7.3),x+u*.4,y-u*(6.8 if smile else 7.3),x+u*.9,y-u*7.2],.3)
        if hair:
            for q in np.linspace(-1,1,9):s.ln(hair,1.8,[x+q*u*1.9,y-u*(8.4+1.4*(1-q*q)),x+q*u*2.4,y-u*((6.4 if dress else 8.8)+(3.0 if not dress else 0)*(1-q*q)+(0 if not dress else 4.4*(1-q*q)))],.5)
        if hat:s.ln(hat,3,[x-u*2.4,y-u*9.5,x+u*2.4,y-u*9.5]);s.sc(hat,[x-u*1.5,y-u*9.6,x+u*1.5,y-u*9.6,x+u*1.4,y-u*11.4,x-u*1.4,y-u*11.4],2,2)
    def sun(s,x,y,r):
        s.ci((236,170,30),x,y,r,2.4,fill=(250,205,60))
        for q in range(12):t=q*np.pi/6;s.ln((236,170,30),2.2,[x+np.cos(t)*(r+5),y+np.sin(t)*(r+5),x+np.cos(t)*(r+14),y+np.sin(t)*(r+14)],.6)
    def name(s,x,y):
        im=Image.new('L',(400*Q,240*Q),0);ImageDraw.Draw(im).text((x*Q,y*Q),'PIM',font=F('gochi-hand',22),fill=255);s.put(np.array(im),(60,80,170))
    def done(s,n):
        D=wood(400,240);m=mask(400,240,[(14,8),(387,11),(385,232),(12,229)],.6,3);a=edge(s.a,m,.1);fold(a,120);lay(D,a,m,6);save('dr_'+n,D)
BLU,GRN,BRN,GRY,ROS,YEL=(60,110,190),(70,150,70),(130,84,50),(110,110,118),(206,60,50),(240,190,50)
def drawings():
    # 1. the lake house, with the men at the gate named after his toys
    c=Cr(1);c.sun(350,42,16);c.sc(BLU,[20,176,250,170,262,222,20,222],2.6,4.6,ang=4,press=.8);c.sc(GRN,[180,160,384,150,384,178,190,184],2.6,4,-60);h=[60,88,176,88,176,164,60,164];c.sc((226,170,120),h,2.4,3.4);c.ln((60,44,40),2,h,1,True);c.sc(ROS,[50,90,118,44,186,90],2.4,3);c.ln((60,44,40),2,[50,90,118,44,186,90],1,True)
    for x in(72,136):c.sc(YEL,[x,102,x+26,102,x+26,122,x,122],2,2.6);c.ln((60,44,40),1.8,[x,102,x+26,102,x+26,122,x,122],.6,True);c.ln((60,44,40),1.4,[x+13,102,x+13,122]);c.ln((60,44,40),1.4,[x,112,x+26,112])
    c.sc(BRN,[106,130,128,130,128,164,106,164],2,2.6);c.ln((60,44,40),1.8,[106,130,128,130,128,164,106,164],.6,True)
    for y0 in(30,):c.ln(GRY,2.2,[158,56,160,34,166,28,160,20,170,14])
    for x in range(206,386,15):c.ln(BRN,2.6,[x,120,x,172],.8)
    c.ln(BRN,2.4,[200,134,384,130]);c.ln(BRN,2.4,[200,156,384,152])
    for i,(x,q) in enumerate(((226,(90,110,70)),(270,(90,110,70)),(314,(90,110,70)),(356,(90,110,70)))):c.man(x,206,62,q,smile=i%2==0,hat=(70,80,56));c.ln((40,36,40),2.2,[x+19,206,x+22,150])
    # toys: bear ears, a robot aerial, a duck beak, a drum
    c.ci(BRN,216,150,5,2,fill=BRN);c.ci(BRN,237,150,5,2,fill=BRN);c.ln(GRY,2,[270,138,270,128]);c.ci(ROS,270,125,3,2,fill=ROS);c.sc(YEL,[314,158,328,161,314,165],2,1.6);c.ci(ROS,356,186,9,2,fill=YEL)
    c.man(88,212,44,(200,90,130),hair=(60,44,36),dress=True);c.man(116,212,28,BLU,hair=(60,44,36));c.name(26,16);c.done('lake')
    # 2. Papa at his desk, very large
    c=Cr(2);c.sun(48,42,14);c.man(196,236,212,(70,76,96),hair=(70,50,40),arms=.4);c.sc(BRN,[70,164,338,160,342,192,68,196],2.8,3.4,ang=3);c.ln((60,40,30),2.4,[70,164,338,160,342,192,68,196],1,True);c.ln((60,40,30),3,[84,196,82,230]);c.ln((60,40,30),3,[326,192,330,230])
    for x,y in((96,132),(286,128)):
        p=[x-22,y-14,x+22,y-17,x+24,y+30,x-20,y+32];c.sc((250,248,240),p,3,2);c.ln((40,36,40),1.8,p,.8,True);c.ln((40,36,40),3,[x-15,y-6,x+15,y-8],.5)
        for q in range(4):c.ln((120,120,126),1.4,[x-15,y+3+q*6,x+15-q%2*7,y+2+q*6],.6)
    c.sc(GRY,[60,60],2) if 0 else None
    for i,x in enumerate((346,364,382)):pass
    p=[318,50,386,50,386,104,318,104];c.sc((150,190,226),p,2.4,3.4);c.ln((60,40,30),2,p,.8,True);c.ln((60,40,30),1.6,[352,50,352,104])
    for i in range(5):c.man(30+i*13,226,24,[ROS,GRN,BLU,YEL,(150,90,160)][i])
    c.name(20,80);c.done('desk')
    # 3. Papa holding up everything
    c=Cr(3);c.man(200,234,120,(70,76,96),hair=(70,50,40),arms=4.2,smile=False);c.ln((60,44,40),3,[40,112,362,104])
    for i in range(9):
        x=48+i*34;hh=[34,52,40,66,46,58,38,54,42][i];col=[ROS,YEL,BLU,(150,90,160),GRN,ROS,YEL,GRY,BLU][i];p=[x,108-i*.8,x,108-hh,x+27,108-hh,x+27,108-i*.8];c.sc(col,p,2.4,3.6,ang=-50-i*6);c.ln((60,44,40),1.8,p,.8,True);c.ln((60,44,40),2,[x-3,108-hh,x+13,94-hh,x+30,108-hh],.8)
        for q in range(2):c.ln((60,44,40),1.4,[x+8,100-hh+18+q*14,x+18,100-hh+18+q*14],.4)
    c.man(64,230,46,BLU,hair=(60,44,36));
    for x,y in((104,196),(116,184),(128,170)):c.ln((60,44,40),2,[x,y,x+7,y-6],.3)
    for x,y in((262,150),(292,182),(136,146)):c.ln((90,150,210),2.4,[x,y,x-3,y+9],.3);c.ci((90,150,210),x-3,y+12,2.4,1.6)
    c.name(316,196);c.done('city')
    # 4. packed: a suitcase, a spoon, the train
    c=Cr(4);c.sun(352,40,14);c.ln(BRN,3,[16,214,384,210]);[c.ln(BRN,2.4,[x,208,x-5,222]) for x in range(26,384,20)]
    e=[196,144,262,142,264,198,196,200];c.sc((50,60,70),e,2.6,3);c.ln((40,36,40),2,e,.8,True);e=[262,118,310,116,312,198,264,198];c.sc(ROS,e,2.6,3);c.ln((40,36,40),2,e,.8,True);c.sc(YEL,[272,128,300,127,301,148,273,149],2,2.4);c.ln((40,36,40),2.4,[212,142,210,116,224,116,224,142],.7)
    for i,(x,y,r) in enumerate(((222,104,7),(236,90,10),(256,74,13),(284,58,15))):c.ci(GRY,x,y,r,2.2)
    for x in(318,):e=[318,136,378,134,379,196,319,198];c.sc(GRN,e,2.6,3);c.ln((40,36,40),2,e,.8,True)
    for x in(330,354):c.sc(YEL,[x,146,x+14,146,x+14,164,x,164],2,2.4);c.ln((40,36,40),1.6,[x,146,x+14,146,x+14,164,x,164],.6,True)
    for x in(212,244,284,336,364):c.ci((40,36,40),x,203,9,2.4,fill=GRY)
    c.man(50,204,92,(70,76,96),hair=(70,50,40));c.man(96,204,78,(200,90,130),hair=(60,44,36),dress=True);c.man(134,204,48,BLU,hair=(60,44,36))
    e=[152,184,186,183,187,206,153,207];c.sc(BRN,e,2.4,2.8);c.ln((60,40,30),2,e,.6,True);c.ln((60,40,30),2,[163,184,164,177,175,177,176,184],.4);c.ln(GRY,2.6,[172,176,180,150],.3);c.ci(GRY,182,143,5,2.4,ry=8,fill=(190,194,204));c.name(22,20);c.done('train')
# ---------- the printing press
def metal(w,h,c,ang=0):
    H,W=h*Q,w*Q;n=cv2.resize(rng.normal(size=(H,W//30+2)).astype(np.float32),(W,H));a=np.empty((H,W,3),np.float32);a[:]=c;return a*(1+.028*n+.03*noise(H,W,16))[...,None]
def cyl(D,x0,x1,y,r,c,spec=.55,al=1.):
    """horizontal cylinder, lit from above"""
    H,W=D.shape[:2];Y=(np.arange(H)/Q-y)/r;m=np.clip((1-np.abs(Y))*r*2,0,1);n=np.clip(np.abs(Y),0,1);l=.25+.75*np.sqrt(1-n*n)*np.clip(.62-.62*Y,0,1.3)+spec*np.exp(-((Y+.42)/.10)**2)+.10*np.exp(-((Y-.78)/.10)**2);a,b=int(x0*Q),int(x1*Q);R=D[:,a:b];g=np.array(c,np.float32)*l[:,None]*1.35+np.exp(-((Y+.42)/.07)**2)[:,None]*70*spec;R[:]=R*(1-m[:,None,None])+np.clip(g,0,255)[:,None,:]*m[:,None,None]
def sph(D,x,y,r,c=(150,146,136)):
    H,W=D.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);X=(xx/Q-x)/r;Y=(yy/Q-y)/r;R=np.hypot(X,Y);m=np.clip((1-R)*r*2,0,1);l=.35+.8*np.clip(.5-.45*X-.6*Y,0,1.2)+.8*np.exp(-((X+.35)**2+(Y+.4)**2)*14);sh=np.clip((1-np.hypot(X-.2,Y-.35)/1.35)*2,0,1);D*=(1-.5*sh*(1-m))[...,None];D[:]=D*(1-m[...,None])+np.clip(np.array(c,np.float32)*l[...,None],0,255)*m[...,None]
def bevel(D,x0,y0,x1,y1,c,r=3,up=True):
    w,h=D.shape[1]//Q,D.shape[0]//Q;im=Image.new('L',(D.shape[1],D.shape[0]),0);ImageDraw.Draw(im).rounded_rectangle(S(x0,y0,x1,y1),r*Q,fill=255);m=np.array(im).astype(np.float32)/255;z=blur(m,1.0);g=(cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)*.6+cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3))*(1 if up else -1);a=metal(w,h,c);yy=np.mgrid[0:D.shape[0],0:D.shape[1]][0]/Q;a*=(1.12-.22*np.clip((yy-y0)/(y1-y0),0,1)*(1 if up else -1))[...,None];a=np.clip(a*(1+np.clip(g,-1.6,1.6)*.42)[...,None],0,255)
    if up:s=np.zeros_like(m);d=int(2.5*Q);s[d:,d:]=m[:-d,:-d];D*=(1-.55*blur(s,2)*(1-m))[...,None]
    D[:]=D*(1-m[...,None])+a*m[...,None]
IRON=(66,70,68);IRON2=(46,49,48);BRASS=(186,146,70)
def press():
    # top: the machine from the front. Paper (232 wide, drawn by the game) comes down between two iron frames
    w,h=400,240;D=np.empty((h*Q,w*Q,3),np.float32);yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);xx/=Q;yy/=Q;D[:]=(26,23,22);D*=(1+.8*np.exp(-((xx-200)/150)**2-((yy-10)/90)**2))[...,None]*np.array([1.25,1.05,.85],np.float32)
    for i in range(9):x=i*52-6;D[:,int(max(0,x)*Q):int((x+26)*Q)]*=1.12
    cyl(D,60,340,58,30,(116,118,114));cyl(D,60,340,158,44,(116,118,114));cyl(D,60,340,104,9,(40,38,38),1.);cyl(D,60,340,222,10,(120,96,52),.8)
    for s0,s1 in((0,74),(326,400)):bevel(D,s0-4 if s0==0 else s0,-6,s1 if s0==0 else s1+4,246,IRON,6)
    for s in(-1,1):
        X=lambda v:200+s*v
        for y in(12,108,228):
            for v in(134,190):sph(D,X(v),y,2.8)
        for y,r in((58,15),(158,18)):sph(D,X(140),y,r,BRASS if 0 else (128,130,126));sph(D,X(140),y,r*.42,(196,156,80))
        a,b=sorted((X(172),X(196)));bevel(D,a,20,b,34,BRASS,2)
    D=np.clip(D,0,255);save('pr_top',D)
    # bottom: the delivery side. A slot at the top, a table for the copies, the speed gauge and the lever
    w,h=320,240;D=np.empty((h*Q,w*Q,3),np.float32);yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);xx/=Q;yy/=Q;D[:]=metal(w,h,(40,42,42));bevel(D,-6,-6,212,206,(30,31,31),4,False);D[:,:int(212*Q)]*=(.72+.5*np.exp(-((xx-104)/90)**2-((yy-60)/80)**2))[:,:int(212*Q),None]
    cyl(D,8,202,12,13,(116,118,114));cyl(D,8,202,34,8,(40,38,38),1.);bevel(D,0,0,11,206,IRON,3);bevel(D,199,0,212,206,IRON,3)
    bevel(D,10,190,200,200,(120,74,44),2);bevel(D,216,-6,326,246,IRON,5)
    for x,y in((223,8),(313,8),(223,232),(313,232),(5,10),(5,100),(205,10),(205,100)):sph(D,x,y,2.6)
    # gauge
    X,Y,r=268,48,36;sph(D,X,Y,r+4,BRASS);m=np.clip((r-np.hypot(xx-X,yy-Y))*2,0,1);f=np.array([244,238,220],np.float32)*(1-.16*np.clip((np.hypot(xx-X-6,yy-Y-8)/r),0,1.2)**3)[...,None];D[:]=D*(1-m[...,None])+f*m[...,None]
    # lever slot
    bevel(D,258,100,278,222,(18,18,18),8,False);save('pr_bot',np.clip(D,0,255))
    # lever handle
    H_=np.zeros((34*Q,92*Q,3),np.float32);a=np.zeros((34*Q,92*Q),np.float32);yy,xx=np.mgrid[0:34*Q,0:92*Q].astype(np.float32);xx/=Q;yy/=Q;V=(yy-15)/9.5;bar=np.clip((1-np.abs(V))*19,0,1)*np.clip((xx-9)*2,0,1)*np.clip((83-xx)*2,0,1)
    l=.3+.8*np.sqrt(np.clip(1-V*V,0,1))*np.clip(.62-.62*V,0,1.2)+.75*np.exp(-((V+.42)/.13)**2);H_[:]=np.clip(np.array((206,36,28),np.float32)*l[...,None]*1.2+(np.exp(-((V+.42)/.1)**2)*60)[...,None],0,255);a=bar
    for x in(10,82):R=np.hypot(xx-x,yy-15)/10;m=np.clip((1-R)*20,0,1);q=.35+.9*np.clip(.55-.4*(xx-x)/10-.6*(yy-15)/10,0,1.2)+.8*np.exp(-(((xx-x)/10+.35)**2+((yy-15)/10+.4)**2)*13);H_=H_*(1-m[...,None])+np.clip(np.array((210,40,30),np.float32)*q[...,None],0,255)*m[...,None];a=np.maximum(a,m)
    s=np.zeros_like(a);d=4*Q;s[d:]=a[:-d];s=blur(s,1.8)*.55;A=a+(1-a)*s;save('pr_lev',H_*a[...,None]/np.maximum(A,1e-3)[...,None],A)
    # gears, eight positions of one tooth pitch
    for r,n,nm in((30,18,'a'),(20,12,'b')):
        for i in range(6):
            z=2*r+10;yy,xx=np.mgrid[0:z*Q,0:z*Q].astype(np.float32);X=xx/Q-z/2;Y=yy/Q-z/2;R=np.hypot(X,Y);t=np.arctan2(Y,X)-i/6*2*np.pi/n;tooth=np.clip(np.sin(t*n)*3.2,-1,1)*2.2;m=np.clip((r+tooth-R)*2,0,1);t5=np.arctan2(Y,X)-i/6*2*np.pi/n;hole=np.clip((R-r*.34)*1.5,0,1)*np.clip((r*.72-R)*1.5,0,1)*np.clip((np.cos(t5*n/3 if nm=='a' else t5*4)+.45)*4,0,1);m2=m*(1-hole);z_=blur(m2,.8);gx=cv2.Sobel(z_,cv2.CV_32F,1,0,ksize=3)+cv2.Sobel(z_,cv2.CV_32F,0,1,ksize=3);c=np.array((132,134,128) if nm=='a' else BRASS,np.float32)*(.78+np.clip(gx,-1.2,1.2)*.40+.16*(-X-Y)/r)[...,None];hb=np.clip((r*.2-R)*2,0,1)[...,None];c=c*(1-hb)+np.array((60,62,60),np.float32)*hb;s=np.zeros_like(m2);d=2*Q;s[d:,d:]=m2[:-d,:-d];s=blur(s,1.4)*.5;A=m2+(1-m2)*s;save(f'g{nm}_{i}',np.clip(c,0,255)*m2[...,None]/np.maximum(A,1e-3)[...,None],A)
    # signal lamps
    for i,c in enumerate(((250,180,40),(96,214,84),(255,48,34))):
        z=26;yy,xx=np.mgrid[0:z*Q,0:z*Q].astype(np.float32);X=(xx/Q-z/2);Y=(yy/Q-z/2);R=np.hypot(X,Y);l=np.clip(1.15-R/9,0,1.2)+.9*np.exp(-((X+1.8)**2+(Y+2)**2)/2.2);m=np.clip((6-R)*2,0,1);rim=np.clip((7.4-R)*2,0,1);g_=np.clip(1-R/13,0,1)**1.6*.75;C_=np.array((40,34,28),np.float32)*(1-m[...,None])+np.clip(np.array(c,np.float32)*l[...,None]+np.clip(l-1.1,0,1)[...,None]*160,0,255)*m[...,None];A=rim+(1-rim)*g_;C_=(C_*rim[...,None]+np.array(c,np.float32)*(g_*(1-rim))[...,None])/np.maximum(A,1e-3)[...,None];save(f'lamp_{i}',C_,A)
    # steam
    z=64;yy,xx=np.mgrid[0:z*Q,0:z*Q].astype(np.float32);R=np.hypot(xx/Q-z/2,yy/Q-z/2)/(z/2);a=np.clip(1-R,0,1)**1.5*np.clip(.75+.35*noise(z*Q,z*Q,14),0,1)*.42;save('steam',np.broadcast_to(np.array((226,220,208),np.float32),a.shape+(3,)).copy(),a)
# ---------- the desk you work on
def ui():
    save('wood',wood(320,240,(98,42,27)));save('woodt',wood(400,240,(98,42,27)))
    a=paper(320,240,(240,232,211),6,crump=.15,age=.35,seed=12);save('pap',a)
    # rubber stamps: turned wooden handle, brass collar, block with a paper label
    for on in(0,1,2):
        off=on==2;on=on==1;w,h=43,40;D=np.zeros((h*Q,w*Q,3),np.float32);A=np.zeros((h*Q,w*Q),np.float32);yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);xx=xx/Q-21.5;yy/=Q;o=3 if on else 0
        def turn(hw,c,y0,y1,spec=.5):# a solid of revolution
            nonlocal D,A
            q=np.clip(xx/np.maximum(hw,.1),-1,1);m=np.clip((hw-np.abs(xx))*2,0,1)*np.clip((yy-y0-o)*2,0,1)*np.clip((y1+o-yy)*2,0,1);l=.34+.78*np.sqrt(1-q*q)*np.clip(.66-.45*q,0,1.2)+spec*np.exp(-((q+.42)/.16)**2);C_=np.clip(np.array(c,np.float32)*l[...,None],0,255);D=D*(1-m[...,None])+C_*m[...,None];A=np.maximum(A,m)
        t=np.clip((yy-o-1)/15,0,1);turn(4.2+4.6*np.sqrt(np.clip(1-((yy-o-7)/6.4)**2,0,1)),(150,72,38),1,17);turn(np.full_like(xx,6.6),(206,162,80),15,18.5,.8)
        b=np.clip((20.2-np.abs(xx))*2,0,1)*np.clip((yy-18-o)*2,0,1)*np.clip((36.5+(1.5 if on else 0)-yy)*2,0,1);v=(yy-18-o)/18;C_=np.array((128,62,34),np.float32)*(1.2-.42*v+.05*noise(h*Q,w*Q,1)*0+.10*np.sin(yy*2.2+np.sin(xx*.3)))[...,None];C_*=(1+.5*np.exp(-((yy-19-o)/.7)**2))[...,None]
        lb=np.clip((18.4-np.abs(xx))*2,0,1)*np.clip((yy-20.6-o)*2,0,1)*np.clip((32.6+o*.6-yy)*2,0,1);C_=C_*(1-lb[...,None])+np.array((250,246,234) if on else (222,210,182),np.float32)*lb[...,None];D=D*(1-b[...,None])+np.clip(C_,0,255)*b[...,None];A=np.maximum(A,b)
        r_=np.clip((20.2-np.abs(xx))*2,0,1)*np.clip((yy-33.6-o*.6)*2,0,1)*np.clip((37.2+(1 if on else 0)-yy)*2,0,1);D=D*(1-r_[...,None])+np.array((214,40,30) if on else (60,44,40),np.float32)*r_[...,None];A=np.maximum(A,r_)
        s=np.zeros_like(A);d=(2 if on else 4)*Q;s[d:,Q:]=A[:-d,:-Q];s=blur(s,1.3)*.6;T=A+(1-A)*s
        if on:g_=blur(np.maximum(A,0),1.6)*.75*np.clip((yy-28)/6,0,1);T2=np.maximum(T,g_*(1-A));k=(g_*(1-A)/np.maximum(T2,1e-3))[...,None];D=D*(A/np.maximum(T2,1e-3))[...,None]+np.array((214,40,30),np.float32)*k*.9;T=T2
        else:D=D*(A/np.maximum(T,1e-3))[...,None]
        save('tk_2' if off else f'tk_{int(on)}',D*(.52 if off else 1),T)
    # type blocks for the three sizes
    for on in(0,1):
        w,h=24,40;D=np.zeros((h*Q,w*Q,3),np.float32);bevel(D,1,1+on*2,22,36+on*2,(238,230,210) if on else (116,118,116),2);im=Image.new('L',(w*Q,h*Q),0);ImageDraw.Draw(im).rounded_rectangle(S(1,1+on*2,22,36+on*2),2*Q,fill=255);m=np.array(im).astype(np.float32)/255;s=np.zeros_like(m);d=(1 if on else 3)*Q;s[d:,Q:]=m[:-d,:-Q];s=blur(s,1)*.6;A=m+(1-m)*s;save(f'ty_{on}',D*(m/np.maximum(A,1e-3))[...,None],A)
    # an answer card with the newspaper's mark
    w,h=300,64;m=mask(w,h,[(3,3),(295,2),(296,59),(2,60)],.25,2);a=paper(w,h,(250,247,238),4,crump=.1,age=.12,seed=5);a=edge(a,m,.14,4)
    def f(d,i):
        d.rectangle(S(8,7,291,55),outline=(196,38,28,255),width=int(.6*Q));k=(27,24,21,255);d.rounded_rectangle(S(15,16,43,44),1.6*Q,outline=k,width=int(1.3*Q));d.rectangle(S(19,20,39,24),fill=k);d.rectangle(S(19,27,28,39),fill=k);[d.rectangle(S(30.5,27+n*4,39,28.6+n*4),fill=k) for n in range(4)];d.rectangle(S(51,14,51.6,48),fill=(206,196,170,255))
        for y in(31,48):d.rectangle(S(58,y,284,y+.5),fill=(206,200,184,255))
    draw(a,f,.86);s=np.zeros_like(m);d=3*Q;s[d:,d:]=m[:-d,:-d];s=blur(s,1.5)*.62;A=m+(1-m)*s;save('card',a*(m/np.maximum(A,1e-3))[...,None],A)
    # drawer front
    w,h=122,24;D=np.empty((h*Q,w*Q,3),np.float32);D[:]=(60,26,16);yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);bevel(D,1,1,121,22,(134,66,38),2);n=cv2.resize(rng.normal(size=(h*Q//2,3)).astype(np.float32),(w*Q,h*Q),interpolation=cv2.INTER_CUBIC);D*=(1+.07*n)[...,None]
    for x in(9,112):sph(D,x,11.5,4,(206,162,80))
    save('drawer',np.clip(D,0,255))
    save('drawerh',np.clip(D*np.array((1.7,.5,.4),np.float32),0,255))
def seats():
    """the bottom screen while the newsreel runs: rows of heads, from behind, against the light"""
    w,h=320,240;r=np.random.default_rng(6);yy=np.mgrid[0:h*Q,0:w*Q][0].astype(np.float32)/Q;xx=np.mgrid[0:h*Q,0:w*Q][1].astype(np.float32)/Q;L=118*np.exp(-((yy-6)/64)**2)*np.exp(-((xx-160)/150)**4)+7;D=np.stack([L*1.0,L*.95,L*.84],2)
    for n,(y,s,n_) in enumerate(((64,.62,13),(96,.82,10),(136,1.1,8),(188,1.5,6))):
        im=Image.new('L',(w*Q,h*Q),0);d=ImageDraw.Draw(im)
        for i in range(n_+1):
            x=(i+.5*(n%2))*w/n_+r.uniform(-4,4);a=11*s;yb=y+r.uniform(-3,3);k=r.integers(0,5)
            d.ellipse(S(x-a*.72,yb-a,x+a*.72,yb+a*.95),fill=255);d.rounded_rectangle(S(x-a*1.75,yb+a*.95,x+a*1.75,yb+a*6),int(a*1.1*Q),fill=255);d.rectangle(S(x-a*.34,yb+a*.6,x+a*.34,yb+a*1.3),fill=255)
            if k==0:d.ellipse(S(x-a*1.35,yb-a*.62,x+a*1.35,yb-a*.22),fill=255);d.rounded_rectangle(S(x-a*.78,yb-a*1.42,x+a*.78,yb-a*.4),int(a*.3*Q),fill=255)
            elif k==1:d.rounded_rectangle(S(x-a*.86,yb-a*1.12,x+a*.86,yb-a*.35),int(a*.5*Q),fill=255)
            elif k==2:d.ellipse(S(x-a*.30,yb-a*1.35,x+a*.30,yb-a*.8),fill=255)
        d.rectangle(S(0,y+13*s*1.9,w,h),fill=255);m=blur(np.array(im).astype(np.float32)/255,.5);rim=np.clip(m-np.roll(m,int(1.3*Q),0),0,1);v=14-n*3;D=D*(1-m[...,None])+np.array((v+3,v,v-1.),np.float32).clip(3)*m[...,None]+rim[...,None]*np.array((92,86,72),np.float32)*(1-n*.17)
    save('seats',np.clip(D,0,255))
def mini():
    """reporters, as passport photographs"""
    import photos as PH
    if 1:
        for k,r in(('osk',-4),('mila',3),('third',-2),('kett',3),('fourth',2)):
            c=cv2.resize(ink(('third' if k=='fourth' else k)+'_n')[90:90+1036*24//24,0:864][:1026],(20*Q,24*Q),interpolation=cv2.INTER_AREA)
            if k=='fourth':c=c[:,::-1].astype(np.float32);t=np.clip(1-np.abs(c-c[2*Q,2*Q]).max(2,keepdims=True)/70,0,1);c=c*(1-t)+c*np.array((1.25,.8,.72),np.float32)*t
            w,h=28,33;im=np.zeros((h*Q,w*Q,3),np.float32);al=np.zeros((h*Q,w*Q),np.float32);im[:]=(248,243,230);im[4*Q:28*Q,4*Q:24*Q]=c;al[2*Q:30*Q,2*Q:26*Q]=1;M=cv2.getRotationMatrix2D((w*Q/2,h*Q/2),r,1);im=cv2.warpAffine(im,M,(w*Q,h*Q),borderMode=cv2.BORDER_REPLICATE);al=cv2.warpAffine(al,M,(w*Q,h*Q));s=np.zeros_like(al);d=2*Q;s[d:,Q:]=al[:-d,:-Q];s=blur(s,.9)*.6;A=al+(1-al)*s;save('mp_'+k,im*(al/np.maximum(A,1e-3))[...,None],A)
    for k in 'wnhx':# Lene on the window frame; x: a file photograph from Fort Marrow
        a=ink('lene_'+('h' if k=='x' else k))[60:60+1000,0:864];pw,ph=36,42;c=cv2.resize(a,(pw*Q,ph*Q),interpolation=cv2.INTER_AREA).astype(np.float32)
        if k=='x':
            g=c.mean(2,keepdims=True);c=g*np.array((.86,.84,.80),np.float32)*.82;im=Image.fromarray(c.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(im);[d.rectangle(S(x,0,x+2.2,ph),fill=(24,22,22)) for x in(5,13,21,29)];d.rectangle(S(0,33,pw,ph),fill=(196,38,28));d.text((pw*Q/2,37.5*Q),'F. M. 4013',font=F('special-elite',6),fill=(248,240,226),anchor='mm');c=np.array(im).astype(np.float32)
        w,h=pw+14,ph+14;im=np.zeros((h*Q,w*Q,3),np.float32);al=np.zeros((h*Q,w*Q),np.float32);im[:]=(248,243,230);im[7*Q:(7+ph)*Q,7*Q:(7+pw)*Q]=c;al[4*Q:(10+ph)*Q,4*Q:(10+pw)*Q]=1;M=cv2.getRotationMatrix2D((w*Q/2,h*Q/2),4,1);im=cv2.warpAffine(im,M,(w*Q,h*Q),borderMode=cv2.BORDER_REPLICATE);al=cv2.warpAffine(al,M,(w*Q,h*Q));s=np.zeros_like(al);d=2*Q;s[d:,Q:]=al[:-d,:-Q];s=blur(s,1.2)*.6;A=al+(1-al)*s;save('mpl_'+k,im*(al/np.maximum(A,1e-3))[...,None],A)
def wire():
    """the page for reading one story: the instruments, the sheet that came off the wire, the stamps and the ribbon"""
    from PIL import ImageFont
    # instruments: a dark enamel plate with a brass edge and four windows
    w,h=400,52;D=np.empty((h*Q,w*Q,3),np.float32);yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);yy/=Q;xx/=Q;D[:]=(34,38,40);D*=(1.18-.30*yy/h)[...,None]*(1+.03*noise(h*Q,w*Q,1.2))[...,None];br=np.array((186,146,80),np.float32)
    for y0,y1,k in((48.6,50.6,1.),(47.8,48.6,.35),(50.6,52,.30),(22.6,23.2,.55)):m=((yy>=y0)&(yy<y1))[...,None];D=np.where(m,br*k*(1+.18*np.sin(xx/9)[...,None]),D)
    im=Image.fromarray(np.clip(D,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
    for i in range(4):
        X=3+i*99.3;d.rounded_rectangle(S(X,24.6,X+95.5,46.6),int(2.4*Q),fill=(16,18,20));d.rounded_rectangle(S(X+.8,25.6,X+95.5,46.6),int(2.2*Q),fill=(24,27,29))
        d.rounded_rectangle(S(X+18,38.2,X+58,43.2),int(1.4*Q),fill=(10,11,12))
    P=(236,226,202);A=(214,176,104)
    x,y=12,35.6# a medal, a newspaper, a pair of scales, an eye
    d.polygon(S(x-3.4,y-8.4,x-.6,y-8.4,x+1.2,y-2,x-1.4,y-1.4),fill=(196,44,34));d.polygon(S(x+3.4,y-8.4,x+.6,y-8.4,x-1.2,y-2,x+1.4,y-1.4),fill=(226,206,170));d.ellipse(S(x-4,y-2.6,x+4,y+5.4),fill=A);d.polygon([v*Q for k in range(10) for v in(x+math.sin(k*math.pi/5)*(2.9 if k%2==0 else 1.2),y+1.4-math.cos(k*math.pi/5)*(2.9 if k%2==0 else 1.2))],fill=(120,84,30))
    x=111.4;d.rounded_rectangle(S(x-5.6,y-6.6,x+5.6,y+5.4),int(.8*Q),fill=P);d.rectangle(S(x-4.2,y-5.2,x+4.2,y-3.4),fill=(40,40,42));d.rectangle(S(x-4.2,y-2.2,x-.4,y+2),fill=(120,116,108));[d.rectangle(S(x+.6,y-2.2+k*1.9,x+4.2,y-1.3+k*1.9),fill=(120,116,108)) for k in range(3)];d.rectangle(S(x-4.2,y+3.2,x+4.2,y+4.1),fill=(120,116,108))
    x=210.6;d.rectangle(S(x-.7,y-7.4,x+.7,y+4),fill=A);d.rectangle(S(x-3.4,y+4,x+3.4,y+5.4),fill=A);d.line(S(x-6,y-4.8,x+6,y-6),fill=A,width=int(1.2*Q));d.pieslice(S(x-8.6,y-3.4,x-3.2,y+2),0,180,fill=P);d.pieslice(S(x+3.2,y-4.6,x+8.6,y+.8),0,180,fill=P);[d.line(S(a,b,c_,e),fill=(150,140,120),width=int(.5*Q)) for a,b,c_,e in((x-6,y-4.8,x-8.4,y-.8),(x-6,y-4.8,x-3.4,y-.8),(x+6,y-6,x+3.4,y-2),(x+6,y-6,x+8.4,y-2))]
    x=310;d.chord(S(x-7,y-7.6,x+7,y+6),20,160,fill=P);d.chord(S(x-7,y-6.6,x+7,y+7),200,340,fill=P);d.ellipse(S(x-3,y-3.4,x+3,y+2.6),fill=(168,40,32));d.ellipse(S(x-1.4,y-1.8,x+1.4,y+1),fill=(16,14,14));d.ellipse(S(x+.2,y-1.8,x+1.4,y-.6),fill=(255,255,250))
    save('hd',np.array(im).astype(np.float32))
    im=Image.new('RGBA',(14*Q,14*Q),0);d=ImageDraw.Draw(im);d.ellipse(S(1,2,13,14),fill=(120,84,30,255));d.ellipse(S(1,1,13,13),fill=(226,188,106,255));d.ellipse(S(2.6,2.6,11.4,11.4),outline=(150,108,42,255),width=int(.8*Q));d.polygon(S(4,9.6,4,5.2,5.8,7,7,4.4,8.2,7,10,5.2,10,9.6),fill=(150,108,42,255));b=np.array(im).astype(np.float32);save('coin',b[...,:3],b[...,3]/255)
    im=Image.new('RGBA',(18*Q,18*Q),0);d=ImageDraw.Draw(im);d.ellipse(S(0,0,18,18),fill=(186,146,80,255));d.ellipse(S(1.6,1.6,16.4,16.4),fill=(244,238,220,255));[d.line([v*Q for r in(5.4,6.8) for v in(9+math.sin(k*math.pi/6)*r,9-math.cos(k*math.pi/6)*r)],fill=(40,36,32,255),width=int(.8*Q)) for k in range(12)];b=np.array(im).astype(np.float32);save('dial',b[...,:3],b[...,3]/255)
    # the sheet, on the desk
    w,h=400,190;m=mask(w,h,[(5,5),(394,4),(396,183),(4,185)],.7,31);a=paper(w,h,(243,235,214),9,crump=.34,age=.34,seed=31);yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);yy/=Q;xx/=Q;a*=(1.03-.07*((xx-200)/200)**2-.05*(yy/h))[...,None];a=edge(a,m,.20,5);W_=wood(w,h,(92,40,24))*.86;s=np.zeros_like(m);dd=int(3*Q);s[dd:,dd:]=m[:-dd,:-dd];s=blur(s,3)*.62;D=W_*(1-s[...,None]);D=D*(1-m[...,None])+a*m[...,None];save('sheet',np.clip(D,0,255))
    for n,c in(('ok',(44,96,70)),('no',(188,38,28)),('min',(38,62,112)),('bad',(120,24,22))):# an empty rubber stamp, worn; the words go in later. its middle can be repeated
        w,h=150,20;im=Image.new('L',(w*Q,h*Q),0);d=ImageDraw.Draw(im);d.rounded_rectangle(S(1,1,w-1,h-1),int(3*Q),outline=255,width=int(1.5*Q));d.rounded_rectangle(S(3.4,3.4,w-3.4,h-3.4),int(1.6*Q),outline=255,width=int(.6*Q));a=np.array(im).astype(np.float32)/255*np.clip(1.0+.5*noise(h*Q,w*Q,.9),.35,1);save('sp_'+n,np.broadcast_to(np.array(c,np.float32),a.shape+(3,)).copy(),a)
    for on in(0,1):
        im=Image.new('RGBA',(9*Q,10*Q),0);d=ImageDraw.Draw(im);c=(34,30,28,255) if on else (186,176,154,255);d.rectangle(S(.8,.8,8.2,9.2),outline=c,width=int(.9*Q),fill=(250,246,232,255) if on else (0,0,0,0))
        if on:d.rectangle(S(2.2,2.2,6.8,3.8),fill=(188,38,28,255));[d.rectangle(S(2.2,5+k*1.5,6.8,5.7+k*1.5),fill=c) for k in range(3)]
        b=np.array(im).astype(np.float32);save(f'np{on}',b[...,:3],b[...,3]/255)
    # what the Ministry thinks: a ribbon, and the seal that holds it. why a story exists: a slip of dark paper
    w,h=400,40;yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);yy/=Q;xx/=Q
    for n,c in(('rib',(178,30,26)),('slip',(44,42,40))):D=np.array(c,np.float32)*(1.0+.05*np.sin(yy*9)*(n=='rib')+.10*np.sin(xx/23+np.sin(yy/11))-.10*(yy/h)+.03*noise(h*Q,w*Q,.6))[...,None];D[:int(1.0*Q)]*=1.45;D[int(1.0*Q):int(1.7*Q)]*=.62;save(n,np.clip(D,0,255))
    for n in(0,1):
        w=h=30;im=Image.new('RGBA',(w*Q,h*Q),0);d=ImageDraw.Draw(im);P_=[v*Q for k in range(28) for v in(15+math.sin(k*math.tau/28)*(13.6 if k%2 else 12.4),15-math.cos(k*math.tau/28)*(13.6 if k%2 else 12.4))];d.polygon(P_,fill=(226,188,106,255));d.ellipse(S(4,4,26,26),fill=(250,240,216,255));d.ellipse(S(5,5,25,25),fill=(178,30,26,255))
        if n:K=(250,240,216,255);d.polygon(S(*[v for u,q in((-1,.75),(-.55,.75),(0,-.45),(.55,.75),(1,.75),(.22,-1),(-.22,-1)) for v in(15+u*7,16.6-q*7)]),fill=K);d.polygon(S(*[v for k in range(10) for v in(15+math.sin(k*math.pi/5)*(3 if k%2==0 else 1.3),10-math.cos(k*math.pi/5)*(3 if k%2==0 else 1.3))]),fill=K)
        else:seal(d,15,15,9.4,c=(250,240,216,255),o=(178,30,26,255))
        b=np.array(im).astype(np.float32);al=b[...,3]/255;s=np.zeros_like(al);q=int(1.4*Q);s[q:,q:]=al[:-q,:-q];s=blur(s,1.2)*.6;T=al+(1-al)*s;save(f'sl{n}',b[...,:3]*(al/np.maximum(T,1e-3))[...,None],T)
    # a strip of tape that holds the photograph
    w,h=34,13;im=Image.new('L',(w*Q,h*Q),0);ImageDraw.Draw(im).polygon(S(2,3.5,31,1.5,32,9.5,3,11.5),fill=255);a=np.array(im).astype(np.float32)/255*(.80+.10*noise(h*Q,w*Q,1.5));save('tape',np.broadcast_to(np.array((222,196,120),np.float32),a.shape+(3,)).copy(),np.clip(a,0,1))
def plaza():
    """the square: three plates and everything that can stand on them, from shoot/plaza*.py. all pictures of one movement lie side by side"""
    import json,glob
    P=os.environ.get('SHOOT','/home/claude/shoot');UP=12;H=[]
    for n in('day','gloom','dark'):
        a=np.array(Image.open(f'{P}/pz2/{n}.png').convert('RGB')).astype(np.float32);l=a.mean(2,keepdims=True);a=l+(a-l)*(1.16 if n!='dark' else 1.05);a=np.clip((a-10)*1.07,0,255);a=cv2.resize(a,(400*Q,240*Q),interpolation=cv2.INTER_CUBIC);b=np.zeros_like(a);b[:-UP*Q]=a[UP*Q:];b[-UP*Q:]=a[-1:];save('z_'+n,np.clip(b,0,255))
        if n=='dark':
            # everything that is not sky, down to where the searchlights stand
            H_=100*Q;t=np.clip(b[:H_],0,255);sky=((t[...,2]-t[...,0]>16)&(t[...,1]<34)&(t.max(2)<92)).astype(np.uint8);sky=cv2.morphologyEx(sky,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));_,lb=cv2.connectedComponents(sky);keep=np.isin(lb,[v for v in np.unique(lb[13*Q:16*Q]) if v]);print('sky',keep.mean());save('z_roof',t,1-cv2.GaussianBlur(keep.astype(np.float32),(0,0),1))
    f=np.array(Image.open(f'{P}/pz2/frame.png').convert('RGBA')).astype(np.float32);f=cv2.resize(f,(400*Q,240*Q),interpolation=cv2.INTER_AREA);al=f[...,3]/255;c=f[...,:3].copy();bl=np.clip((c[...,2]-c[...,0]-2)/8,0,1)[...,None];c=c*(1-bl)+c.mean(2,keepdims=True)*bl;w=wood(400,240,(84,46,28));yy=np.mgrid[0:240*Q,0:400*Q][0].astype(np.float32)/Q;m=np.clip((yy-207.5)*3,0,1)[...,None];sh=np.clip(1.16-.30*np.clip((yy-207)/33,0,1)-.55*np.exp(-((yy-208)/1.6)**2),0,2)[...,None];c=c*(1-m)+w*sh*m;al=np.maximum(al,m[...,0])
    # frost in the corners of the glass
    xx=np.mgrid[0:240*Q,0:400*Q][1].astype(np.float32)/Q;r=np.minimum(np.hypot((xx-46)/70,(yy-206)/46),np.hypot((xx-354)/70,(yy-206)/46));fr=np.clip((1.0-r)*1.1+noise(240*Q,400*Q,3)*.16+noise(240*Q,400*Q,.8)*.12,0,1)**1.3*.62*(yy<207);T=al+(1-al)*fr;c=(c*al[...,None]+np.array((236,234,228),np.float32)*((1-al)*fr)[...,None])/np.maximum(T,1e-3)[...,None];save('z_frame',np.clip(c,0,255),T)
    for j in sorted(glob.glob(P+'/pt2/*.json')):
        n=os.path.basename(j)[:-5];M=json.load(open(j));w,h=M['w'],M['h'];S_=[]
        for i in range(M['n']):
            a=cv2.imread(f'{P}/pt2/{n}_{i}.png',cv2.IMREAD_UNCHANGED).astype(np.float32)[...,[2,1,0,3]];a=cv2.resize(a,(w*Q,h*Q),interpolation=cv2.INTER_AREA);A=a[...,3]/255;y,x=np.mgrid[0:h*Q,0:w*Q].astype(np.float32)/Q;e=np.clip(np.minimum(np.minimum(x,w-x),np.minimum(y+9 if M['y']<=0 else y,h-y+(9 if M['y']+h>=240 else 0)))/3.,0,1);A=np.clip((A-.07)/.90,0,1)*e;S_.append((a[...,:3],A))
        # nothing is kept that is empty in every picture
        U=np.max([q[1] for q in S_],0);ys,xs=np.where(U>.08);x0,x1=xs.min()//Q,min(w,xs.max()//Q+1);y0,y1=ys.min()//Q,min(h,ys.max()//Q+1);C=np.concatenate([q[0][y0*Q:y1*Q,x0*Q:x1*Q] for q in S_],1);A=np.concatenate([q[1][y0*Q:y1*Q,x0*Q:x1*Q] for q in S_],1)
        if n=='blaze':
            # white at the heart, orange, then red at the edge and the tips
            d=cv2.distanceTransform((A>.35).astype(np.uint8),cv2.DIST_L2,5)/Q;yy=np.linspace(0,1,A.shape[0],dtype=np.float32)[:,None];v=np.clip(d/7.5*.75+yy*.42-.10+(noise(*A.shape,4)-.0)*.05,0,1);R=np.array([[196,38,14],[236,92,18],[252,158,34],[255,214,86],[255,246,196]],np.float32);C=np.stack([np.interp(v,[0,.22,.45,.72,1],R[:,q]) for q in range(3)],-1).astype(np.float32);C=(C/1.10+8);C=np.clip(C,0,255)
        l=C.mean(2,keepdims=True);C=np.clip((l+(C-l)*1.18-8)*1.10,0,255);save('z_'+n,C,A);H.append((n,M['x']+x0,M['y']+y0-UP,x1-x0,M['n'],M['ppm']))
    open('../source/plaza.h','w').write('/* where the pieces of the square stand, made by tools/pix.py: name, x from the middle, y, width, pictures, pixels in a metre */\nenum{'+','.join('Z_'+h[0] for h in H)+',Z_N};\nstatic const struct{const char*k;int16_t x,y,w,n;float m;}PZ[Z_N]={'+','.join('{"%s",%d,%d,%d,%d,%.1ff}'%h for h in H)+'};\n')
def films():
    """a piece of each film, for the shelf"""
    P=os.environ.get('SHOOT','/home/claude/shoot')
    for i,f in enumerate((P+'/al/you_23.png',P+'/reel/square_06.png')):
        a=cv2.imread(f,0).astype(np.float32);p,q=np.percentile(a,2),np.percentile(a,98.5);a=np.clip((a-p)/(q-p),0,1);a=a*a*(3-2*a)*.5+a*.5;a=cv2.resize(a,(148*Q,111*Q),interpolation=cv2.INTER_AREA);h,w=150*Q,176*Q;D=np.full((h,w,3),(26,22,20),np.float32)
        D[19*Q:130*Q,14*Q:162*Q]=np.array((8,6,4),np.float32)+a[...,None]*np.array((240,232,212),np.float32)
        for y in range(-3,150,14):
            for x in(4,165):D[max(0,y*Q):(y+7)*Q,x*Q:(x+7)*Q]=(206,198,178)
        D[:6*Q,14*Q:162*Q]=(92,86,76);D[-6*Q:,14*Q:162*Q]=(104,98,86);D+=noise(h,w,1)[...,None]*5;save(f'flm{i}',np.clip(D,0,255))
# ---------- title: the city at night
def title():
    import city as Y
    def dots(L,cell=3.1):
        h,w=L.shape;y,x=np.mgrid[0:h,0:w].astype(np.float32);C=cell*Q;u=(x+y)*.7071/C;v=(y-x)*.7071/C;d=np.sqrt((u-np.round(u))**2+(v-np.round(v))**2)*C;l=np.clip(L,0,255)/255;ink=np.clip(.75*C*np.power(1-l,.62)+.5-d,0,1);t=np.clip(((1-ink*.45)*(.3+.7*l)-.12)/.88,0,1);return np.array([24,21,19],np.float32)+(np.array([241,233,212],np.float32)-np.array([24,21,19],np.float32))*t[...,None]
    R=lambda a,h=240:cv2.resize(a,(600*Q,h*Q),interpolation=cv2.INTER_AREA)
    y=np.mgrid[0:240*Q,0:600*Q][0].astype(np.float32)/(240*Q);sky=np.clip(34+150*np.power(y,1.6),0,190);L,A=Y.layer(Y.f1,1.6);L,A=R(L),R(A);dy=50*Q;L2=np.zeros_like(L);A2=np.zeros_like(A);L2[dy:]=L[:-dy];A2[dy:]=A[:-dy];save('c1',dots(sky*(1-A2)+L2*1.05+12*A2))
    for n,fn,bl,y0,y1 in(('c2',Y.f2,.5,30,206),('c3',Y.f3,2.0,100,240),('c4',Y.folk,2.4,150,240)):
        L,A=Y.layer(fn,bl);L,A=R(L),R(A);e=dots(L*(1.35 if n=='c2' else 1)+(16 if n=='c2' else 4));save(n,e[y0*Q:y1*Q],A[y0*Q:y1*Q])
    f=F('frak',10);s=10*Q*372*Q/f.getlength('The Morning Line');f=ImageFont.truetype('fnt/frak.ttf',int(s));im=Image.new('L',(388*Q,74*Q),0);ImageDraw.Draw(im).text((194*Q,36*Q),'The Morning Line',font=f,fill=255,anchor='mm');a=np.array(im).astype(np.float32)/255;s=np.zeros_like(a);d=int(1.6*Q);s[d:,d:]=a[:-d,:-d];s=blur(np.maximum(s,a),1.4)*.8;A=a+(1-a)*s;save('logo',np.broadcast_to(np.array([244,237,218],np.float32),a.shape+(3,))*(a/np.maximum(A,1e-3))[...,None],A)
# ---------- the inspection
def thing(name,w,h,fn,rot=0,sh=3):
    """an object lying on the desk: drawn on its own, turned, with a shadow"""
    W,H=w+16,h+16;a=np.zeros((h*Q,w*Q,3),np.float32);m=np.zeros((h*Q,w*Q),np.float32);a,m=fn(a,m);A=np.zeros((H*Q,W*Q),np.float32);D=np.zeros((H*Q,W*Q,3),np.float32);D[8*Q:(8+h)*Q,8*Q:(8+w)*Q]=a;A[8*Q:(8+h)*Q,8*Q:(8+w)*Q]=m;M=cv2.getRotationMatrix2D((W*Q/2,H*Q/2),rot,1);D=cv2.warpAffine(D,M,(W*Q,H*Q),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);A=np.clip(cv2.warpAffine(A,M,(W*Q,H*Q)),0,1);s=np.zeros_like(A);d=int(sh*.9*Q);s[d:,d:]=A[:-d,:-d];s=blur(s,sh*.55)*.6;T=A+(1-A)*s;save(name,np.clip(D,0,255)*(A/np.maximum(T,1e-3))[...,None],T)
def raidart():
    def sheet_(w,h,col,fn,age=.4,cr=.3):
        def f(a,m):
            p=paper(w,h,col,5,crump=cr,age=age,seed=w);mm=mask(w,h,[(1,1),(w-1,1),(w-1,h-1),(1,h-1)],.35,w);draw(p,fn);return edge(p,mm,.2,4),mm
        return f
    K=(34,30,26,255);RD=(196,38,28,255)
    def leaf(d,i):
        d.ellipse(S(17,9,33,21),fill=K);d.ellipse(S(28,5,38,14),fill=K);d.polygon(S(37,8,43,9.6,37,11.6),fill=K);d.polygon(S(19,14,6,6,10,17),fill=K);[d.rectangle(S(7,27+n*4.4,43-(n%2)*8,29+n*4.4),fill=(70,60,50,255)) for n in range(6)]
    thing('i_leaf',50,56,sheet_(50,56,(232,216,176),leaf),-9)
    def fea(a,m):
        bg=np.full_like(a,255.);feather(bg,33,20,58,-14);k=np.clip((255-bg.min(2))/120,0,1);return bg,k*(bg.min(2)<232)
    thing('i_feather',66,40,fea,0,2)
    def note_(a,m):
        w,h=46,58;mm=mask(w,h,[(2,2),(w-1,1),(w-1,h-2),(2,h-1)],.1,3);p=paper(w,h,(52,48,46),5,seed=5);y=np.mgrid[0:h*Q,0:w*Q][0]/Q;p*=(1.25-.5*y/h)[...,None]
        def f(d,i):d.rectangle(S(35,1,38.4,57),fill=(150,40,32,255));d.rounded_rectangle(S(9,12,30,27),Q,fill=(236,226,200,255));d.text((19.5*Q,19.5*Q),'M.D.',font=F('typew' if os.path.exists('fnt/typew.ttf') else 'special-elite',8),fill=K,anchor='mm');[d.rectangle(S(1,6+n*6,5,8+n*6),fill=(170,166,160,255)) for n in range(9)]
        draw(p,f);return p,mm
    thing('i_note',46,58,note_,7)
    def log(d,i):
        d.rectangle(S(5,5,53,11),fill=(96,84,60,255));[d.rectangle(S(5,15+n*5,53,15.6+n*5),fill=(120,110,90,255)) for n in range(6)];[d.rectangle(S(x,13,x+.6,42),fill=(120,110,90,255)) for x in(20,36)];[d.rectangle(S(7+c*16,16.8+n*5,7+c*16+6+(n*5+c*3)%6,18.4+n*5),fill=K) for n in range(5) for c in range(3)];d.ellipse(S(38,26,56,44),outline=RD,width=int(1.5*Q));d.line(S(42,35,46,39,53,30),fill=RD,width=int(1.8*Q))
    thing('i_log',60,48,sheet_(60,48,(222,214,186),log,.8),5)
    def pg(d,i):
        d.text((27*Q,6*Q),'The Morning Line',font=F('frak',7.6),fill=K,anchor='mm');d.rectangle(S(3,11,51,11.8),fill=K);[d.rectangle(S(4,15+n*7,50-n*9,20+n*7),fill=K) for n in range(2)];d.rectangle(S(4,31,26,48),fill=(110,102,88,255));[d.rectangle(S(29,31+n*3.6,50,32.6+n*3.6),fill=(110,102,88,255)) for n in range(8)];d.line(S(3,13,51,58),fill=RD,width=int(2.2*Q));d.line(S(51,13,3,58),fill=RD,width=int(2.2*Q))
    thing('i_page',54,62,sheet_(54,62,(240,232,210),pg,.2),-5)
    def film(a,m):
        w,h=64,26;mm=mask(w,h,[(1,1),(w-1,1),(w-1,h-1),(1,h-1)],.05,1);p=paper(w,h,(40,30,26),2)
        def f(d,i):
            for x in range(3,62,5):d.rounded_rectangle(S(x,2.4,x+2.6,5),Q//2,fill=(150,128,100,255));d.rounded_rectangle(S(x,21,x+2.6,23.6),Q//2,fill=(150,128,100,255))
            for n in range(3):x=3+n*20;d.rectangle(S(x,7,x+18,19),fill=(172,140,104,255));d.rectangle(S(x,14,x+18,19),fill=(96,70,50,255));[d.ellipse(S(x+1+q*3.4,11+q%2,x+3.6+q*3.4,15+q%2),fill=(232,214,180,255)) for q in range(5)]
        draw(p,f);yy,xx=np.mgrid[0:h*Q,0:w*Q];p+=(np.clip(1-np.abs((xx/Q+yy/Q)-34)/9,0,1)*46)[...,None];return p,mm
    thing('i_film',64,26,film,-12)
    def mug(a,m):
        w,h=52,46;yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);xx/=Q;yy/=Q;R=np.hypot(xx-22,yy-23);H_=np.hypot((xx-42)/1.0,yy-23);hd=np.clip((8.5-H_)*2,0,1)*np.clip((H_-4.6)*2,0,1);b=np.clip((20-R)*2,0,1);mm=np.maximum(b,hd);l=1.08-.35*((xx-10)/w)-.2*(yy/h);p=np.array((226,218,200),np.float32)*l[...,None];ins=np.clip((16.6-R)*2,0,1);c=np.array((58,32,18),np.float32)*(1+.9*np.exp(-(((xx-16)/5)**2+((yy-16)/3)**2)))[...,None];p=p*(1-ins[...,None])+c*ins[...,None];rg=np.exp(-((R-18.2)/1.0)**2)*np.clip(.5-(xx-22)/40-(yy-23)/40,0,1);p+=rg[...,None]*60;return p,mm
    thing('i_mug',52,46,mug,0,4)
    def fw(d,i):
        d.rectangle(S(0,0,60,14),fill=RD);[d.rectangle(S(4+n*8,4,9+n*8,10),fill=(248,240,226,255)) for n in range(4)];d.rectangle(S(4,18,56,23),fill=K);d.rectangle(S(4,27,28,43),fill=(150,142,128,255));[d.rectangle(S(32,27+n*4,56,28.8+n*4),fill=(130,122,108,255)) for n in range(4)]
    thing('i_fwd',60,47,sheet_(60,47,(232,230,222),fw,.1),8)
    def fo(a,m):
        w,h=64,50;mm=mask(w,h,[(1,6),(20,6),(24,1),(44,1),(47,6),(w-1,6),(w-1,h-1),(1,h-1)],.1,2);p=paper(w,h,(206,172,120),5,age=.4,seed=8);draw(p,lambda d,i:(d.rectangle(S(1,9,63,9.8),fill=(150,116,70,255)),seal(d,32,29,13,o=(214,180,128,255))));return p,mm
    thing('i_fold',64,50,fo,-4)
    # what lies about in the second story, and Roth's things in the first
    H_=lambda k,s:F(k,s);ln=lambda d,x,y,n,w,g=4,c=(70,60,50,255):[d.rectangle(S(x,y+q*g,x+w-(q*7%5)*w/16,y+q*g+1.1),fill=c) for q in range(n)]
    def scr(d,x,y,n,w,g=5,c=(40,50,84,255)):
        for q in range(n):
            W=w-(q*11%7)*w/22;d.line([v for t in range(int(W*2)) for v in((x+t/2)*Q,(y+q*g+math.sin(t*1.9+q)*1.1+math.sin(t*.7+q*2)*.7)*Q)],fill=c,width=int(.7*Q))
    def case(a,m):
        w,h=64,50;mm=np.maximum(mask(w,h,[(1,10),(w-1,10),(w-1,h-1),(1,h-1)],.1,3),mask(w,h,[(23,2),(41,2),(41,12),(37,12),(37,6),(27,6),(27,12),(23,12)],.05,3));p=paper(w,h,(128,78,42),5,age=.5,seed=4)
        def f(d,i):
            d.rectangle(S(1,27,63,28),fill=(78,44,24,255));[d.rectangle(S(x,10,x+4,49),fill=(92,52,28,255)) for x in(11,49)];[d.rectangle(S(x,25,x+6,31),fill=(214,178,96,255)) for x in(10,48)];d.rectangle(S(24,33,41,43),fill=(236,226,200,255));d.text((32.5*Q,38*Q),'E. R.',font=F('special-elite',7),fill=K,anchor='mm')
        draw(p,f);return p,mm
    thing('i_case',64,50,case,-5,4)
    def names(d,i):scr(d,6,11,3,40,11);[d.line(S(47,8+n*11,49,11+n*11,53,5+n*11),fill=RD,width=int(1.2*Q)) for n in range(3)]
    thing('i_names',56,48,sheet_(56,48,(244,238,216),names,.3),6)
    def tests(d,i):
        d.rectangle(S(5,5,43,10),fill=(60,96,92,255));[d.rectangle(S(6+n*9,40-v,12+n*9,40),fill=RD if v>16 else (110,130,126,255)) for n,v in enumerate((6,9,14,24))];d.rectangle(S(4,40,44,41),fill=K);ln(d,6,44,3,36,3.4);d.line(S(4,26,44,26),fill=K,width=int(.6*Q))
    thing('i_tests',48,56,sheet_(48,56,(226,234,228),tests,.2),-6)
    def ballot(d,i):
        d.text((28*Q,8*Q),'VARGA',font=F('oswald' if os.path.exists('fnt/oswald.ttf') else 'special-elite',9),fill=K,anchor='mm');d.rectangle(S(5,14,51,14.8),fill=K)
        for x in(9,33):d.rectangle(S(x,20,x+14,34),outline=K,width=int(1.3*Q));d.rectangle(S(x+1,38,x+13,40),fill=K)
        d.line(S(11,22,21,32),fill=RD,width=int(2.2*Q));d.line(S(21,22,11,32),fill=RD,width=int(2.2*Q))
    thing('i_ballot',56,46,sheet_(56,46,(240,234,214),ballot,.2,.6),-7)
    def specs(a,m):
        w,h=60,30;im=Image.new('L',(w*Q,h*Q),0);d=ImageDraw.Draw(im)
        for x in(4,34):d.ellipse(S(x,6,x+22,28),outline=255,width=int(2.4*Q))
        d.arc(S(24,10,36,22),190,350,fill=255,width=int(2.2*Q));d.line(S(5,14,1,3,10,1),fill=255,width=int(2*Q));d.line(S(55,14,59,3,50,1),fill=255,width=int(2*Q));A=np.array(im).astype(np.float32)/255;g=Image.new('L',(w*Q,h*Q),0);d=ImageDraw.Draw(g);[d.ellipse(S(x+1,7,x+21,27),fill=165) for x in(4,34)];[d.polygon(S(x+6,23,x+13,9,x+16,9,x+9,25),fill=190) for x in(4,34)];G=np.array(g).astype(np.float32)/255;T=np.maximum(A,G*(1-A));p=np.where((A>.3)[...,None],np.array((34,30,28),np.float32),np.array((236,240,236),np.float32));return p,T
    thing('i_specs',60,30,specs,8,2)
    def lines(d,i):scr(d,7,8,11,37,4.3,(70,44,84,255));d.rectangle(S(1,29,51,29.6),fill=(196,176,160,255))
    thing('i_lines',52,58,sheet_(52,58,(250,240,226),lines,.2,.5),5)
    def sten(d,i):
        d.rectangle(S(0,0,50,7),fill=(34,40,60,255));[d.ellipse(S(5+n*9,2,8+n*9,5),fill=(210,206,190,255)) for n in range(5)];d.text((25*Q,14*Q),'The Morning Line',font=F('frak',5.8),fill=(236,238,240,255),anchor='mm');ln(d,6,21,9,38,3.8,(226,230,236,255))
    thing('i_stencil',50,58,sheet_(50,58,(76,90,132),sten,.1,.2),-8)
    def figs(d,i):
        d.text((26*Q,8*Q),'19',font=F('special-elite',13),fill=RD,anchor='mm');d.rectangle(S(5,15,47,15.7),fill=K);ln(d,6,19,8,28,4);[d.rectangle(S(39,19+n*4,46,20.1+n*4),fill=K) for n in range(8)]
    thing('i_figures',52,56,sheet_(52,56,(222,228,234),figs,.2),4)
    def tml(d,i):
        d.text((28*Q,8*Q),'The Morning Line',font=F('frak',8),fill=K,anchor='mm');d.rectangle(S(4,14,52,14.9),fill=K);[d.rectangle(S(4,18+n*7,52-n*8,23+n*7),fill=K) for n in range(2)];ln(d,4,34,7,22,3.8);ln(d,30,34,7,22,3.8);d.ellipse(S(37,47,49,62),outline=(60,54,48,120),width=int(1.2*Q));d.ellipse(S(40,50,46,59),outline=(60,54,48,120),width=int(Q))
    thing('i_tml',56,64,sheet_(56,64,(216,196,158),tml,.8,.5),7)
    def pg2(d,i):
        d.rectangle(S(0,0,54,10),fill=RD);d.text((27*Q,5*Q),'FORWARD',font=F('special-elite',7.6),fill=(248,240,226,255),anchor='mm');[d.rectangle(S(4,15+n*7,50-n*9,20+n*7),fill=K) for n in range(2)];d.rectangle(S(4,31,26,48),fill=(110,102,88,255));ln(d,29,31,8,21,3.6,(110,102,88,255));d.line(S(3,13,51,58),fill=RD,width=int(2.2*Q));d.line(S(51,13,3,58),fill=RD,width=int(2.2*Q))
    thing('i_page2',54,62,sheet_(54,62,(240,232,210),pg2,.2),-5)
    def face_(d,i):
        d.rectangle(S(0,0,48,60),fill=(120,78,40,255));d.rectangle(S(2,2,46,58),outline=(206,166,92,255),width=int(1.2*Q));d.rectangle(S(6,6,42,54),fill=(126,146,140,255));d.polygon(S(8,54,12,42,24,38,36,42,40,54),fill=(44,48,58,255));d.polygon(S(20,39,28,39,24,48),fill=(236,230,214,255));d.ellipse(S(16,14,32,38),fill=(228,200,166,255));d.pieslice(S(15,11,33,30),180,360,fill=(226,224,216,255));d.rectangle(S(18,31,30,33),fill=(226,224,216,255));[d.ellipse(S(x,23,x+2,25),fill=K) for x in(20,26)]
    thing('i_face',48,60,sheet_(48,60,(120,78,40),face_,.1,.1),-7,4)
    def slips(d,i):
        for n in range(6):scr(d,6,9+n*8,1,17);scr(d,30,9+n*8,1,12,5,RD);d.line(S(25,9+n*8,28,9+n*8),fill=K,width=int(.8*Q))
        d.line(S(5,9,22,9),fill=RD,width=int(Q))
    thing('i_slips',48,58,sheet_(48,58,(246,240,220),slips,.4,.4),6)
    def pell(a,m):
        w,h=44,54;mm=mask(w,h,[(2,2),(w-1,1),(w-1,h-2),(2,h-1)],.1,3);p=paper(w,h,(58,86,66),5,seed=6)
        def f(d,i):d.rectangle(S(2,1,8,53),fill=(150,122,70,255));d.rounded_rectangle(S(13,11,37,25),Q,fill=(236,226,200,255));d.text((25*Q,18*Q),'A. Pell',font=F('special-elite',6),fill=K,anchor='mm');[d.rectangle(S(40,6+n*7,44,11+n*7),fill=((214,190,140,255),(196,120,90,255))[n%2]) for n in range(6)]
        draw(p,f);return p,mm
    thing('i_pell',44,54,pell,-6)
    def lene(a,m):
        w,h=62,46;mm=mask(w,h,[(1,4),(w-1,1),(w-1,h-4),(3,h-1)],.1,2);p=paper(w,h,(214,228,232),5,age=.2,seed=9)
        def f(d,i):d.line(S(3,5,32,27,60,3),fill=(150,170,178,255),width=int(Q));scr(d,16,33,2,28,5);d.rectangle(S(48,6,57,17),fill=RD);d.rectangle(S(51.6,8,53.4,15),fill=(248,240,226,255));d.rectangle(S(49,10.6,56,12.4),fill=(248,240,226,255));d.line(S(1,23,62,21),fill=(168,60,50,255),width=int(1.4*Q));d.line(S(30,1,31,46),fill=(168,60,50,255),width=int(1.4*Q))
        draw(p,f);return p,mm
    thing('i_lene',62,46,lene,5)
    # the office floor and desk with three places to hide things
    w,h=320,240;D=wood(w,h,(98,42,27));yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);xx/=Q;yy/=Q;wall=wood(320,76,(120,84,52));D[:76*Q]=wall*.62;D[74*Q:78*Q]*=.45
    def hole(x0,y0,x1,y1,c=(14,10,8),r=2):bevel(D,x0,y0,x1,y1,c,r,False)
    bevel(D,6,8,102,70,(104,66,38),2);[D.__setitem__((slice(int((8+n*12)*Q),int((8.8+n*12)*Q)),slice(6*Q,102*Q)),D[int((8+n*12)*Q):int((8.8+n*12)*Q),6*Q:102*Q]*.5) for n in range(1,5)];hole(14,20,94,60);bevel(D,8,2,72,14,(128,82,46),1);sph(D,14,8,1.6);sph(D,66,8,1.6)
    bevel(D,114,4,206,72,(52,54,54),7);hole(124,22,196,58,(10,8,8),5);[sph(D,x,y,2,(120,122,118)) for x in(119,201) for y in(10,66)];bevel(D,136,-6,184,8,(44,46,46),2);g=np.exp(-(((xx-160)/34)**2+((yy-56)/9)**2))*np.clip((57-yy)*.5,0,1)*(yy>23);D+=g[...,None]*np.array((120,46,14),np.float32)
    bevel(D,218,4,314,72,(112,84,52),2);hole(226,20,306,62);bevel(D,222,56,310,72,(134,100,62),2);bevel(D,250,60,282,69,(236,226,200),1);draw(D,lambda d,i:d.text((266*Q,64.6*Q),'1908–11',font=F('special-elite',6.6),fill=K,anchor='mm'))
    save('rd_bot',np.clip(D,0,255))
    # the corridor: the door of the newspaper from inside, and hats coming nearer behind the glass
    def man(d,x,y,s,c):
        d.ellipse(S(x-9*s,y-13*s,x+9*s,y+11*s),fill=c);d.rounded_rectangle(S(x-19*s,y-14*s,x+19*s,y-10*s),int(2*s*Q),fill=c);d.polygon(S(x-11*s,y-11*s,x-9.5*s,y-25*s,x-3*s,y-22.5*s,x+3*s,y-22.5*s,x+9.5*s,y-25*s,x+11*s,y-11*s),fill=c);d.polygon(S(x-30*s,y+90*s,x-27*s,y+22*s,x-10*s,y+12*s,x+10*s,y+12*s,x+27*s,y+22*s,x+30*s,y+90*s),fill=c)
    base=np.empty((240*Q,400*Q,3),np.float32);yy,xx=np.mgrid[0:240*Q,0:400*Q].astype(np.float32);xx/=Q;yy/=Q;base[:]=paper(400,240,(74,62,48),7,seed=3)*(1-.5*np.clip(np.abs(xx-200)/200,0,1)**1.4)[...,None];base[176*Q:]*=np.array((.62,.45,.36));base[174*Q:177*Q]*=.5
    DX0,DX1=112,288
    for nm,st in [('rd',q) for q in range(6)]+[('rf',q) for q in range(5)]:# rf: the other newspaper, whose name is written on the glass by the game
        E=base.copy();bevel(E,DX0-10,-8,DX1+10,250,(92,54,30),2);bevel(E,DX0,-6,DX1,246,(116,70,40),2)
        gl=np.zeros((240*Q,400*Q),np.float32);gl[14*Q:150*Q,(DX0+16)*Q:(DX1-16)*Q]=1;G_=np.empty_like(E);G_[:]=np.array((232,206,150),np.float32)*(1.05-.35*((xx-200)/90)**2-.25*((yy-60)/90)**2)[...,None]
        if st<5:
            L_=Image.new('L',(400*Q,240*Q),0);d=ImageDraw.Draw(L_);z=(0,.62,.92,1.3,1.8)[st]
            if st:
                for x,o in((0,0),(-34,4),(36,6)) if st>1 else ((6,0),):man(d,200+x*z*.95,(96,92,88,84)[st-1]+o,z,255)
            sh=blur(np.array(L_).astype(np.float32)/255,(1,5,3.4,2.2,1.2)[st]);G_*=(1-(0,.55,.68,.8,.9)[st]*sh)[...,None];G_*=(.94+.06*noise(240*Q,400*Q,.8))[...,None]
            if nm=='rd':draw(G_,lambda d,i:[d.text((200*Q,(30 if n==0 else 54)*Q),t,font=F('frak',21),fill=(70,30,18,255),anchor='mm') for n,t in enumerate(('The Morning','Line'))],.72)
            E=E*(1-gl[...,None])+G_*gl[...,None];bevel(E,DX0+14,150,DX1-14,154,(92,54,30),1);bevel(E,DX0+20,166,DX1-20,232,(100,60,34),2,False);sph(E,DX1-9,160,5,(206,162,80))
            E+=(np.exp(-(((xx-200)/110)**2+((yy-206)/26)**2))*(yy>177))[...,None]*np.array((44,34,18),np.float32)
        else:# the door is open
            E[:,DX0*Q:DX1*Q]=np.array((244,222,170),np.float32)*(1.08-.5*np.clip(np.abs(xx-200)/120,0,1)**2)[:,DX0*Q:DX1*Q,None];L_=Image.new('L',(400*Q,240*Q),0);d=ImageDraw.Draw(L_);[man(d,x,y,z,255) for x,y,z in((150,86,1.75),(250,90,1.75),(200,78,2.1))];sh=np.array(L_).astype(np.float32)/255;rim=np.clip(blur(sh,1.6)-sh*.0,0,1);E=E*(1-sh[...,None])+np.array((22,18,17),np.float32)*sh[...,None];E+=(np.clip(blur(1-sh,2.4),0,1)*sh)[...,None]*np.array((120,92,46),np.float32)*.6;bevel(E,DX0-26,-8,DX0+4,250,(120,72,40),2)
            draw(E,lambda d,i:seal(d,200,150,11),1.)
        save(f'{nm}_{st}',np.clip(E,0,255))
def phone():
    def tel(a,m):
        w,h=132,112;yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);xx/=Q;yy/=Q;im=Image.new('L',(w*Q,h*Q),0);d=ImageDraw.Draw(im);d.polygon(S(30,44,102,44,122,104,10,104),fill=255);d.rounded_rectangle(S(8,96,124,110),5*Q,fill=255);body=np.array(im).astype(np.float32)/255
        im=Image.new('L',(w*Q,h*Q),0);d=ImageDraw.Draw(im);d.rounded_rectangle(S(20,14,112,30),8*Q,fill=255);d.rounded_rectangle(S(6,8,36,40),9*Q,fill=255);d.rounded_rectangle(S(96,8,126,40),9*Q,fill=255);hs_=np.array(im).astype(np.float32)/255
        im=Image.new('L',(w*Q,h*Q),0);d=ImageDraw.Draw(im);d.rectangle(S(40,30,52,46),fill=255);d.rectangle(S(80,30,92,46),fill=255);cr=np.array(im).astype(np.float32)/255
        def sol(m_,z,c):
            b=blur(m_,z);gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=5);l=np.clip(.62+(gx*.5+gy)*.10*z/2,0,3);sp=np.clip((gx*.45+gy)*.22*z/2-.8,0,1.2);return np.clip(np.array(c,np.float32)*l[...,None]+sp[...,None]*np.array((190,186,180)),0,255)
        a=sol(body,4,(58,54,54));a=a*(1-cr[...,None])+sol(cr,1.5,(150,146,140))*cr[...,None];a=a*(1-hs_[...,None])+sol(hs_,3.4,(56,52,52))*hs_[...,None]
        D=a;sph(D,66,74,24,(170,164,154));f=np.clip((21-np.hypot(xx-66,yy-74))*2,0,1);D=D*(1-f[...,None])+np.array((34,31,31),np.float32)*(1.1-.3*((yy-60)/40))[...,None]*f[...,None]
        for n in range(10):
            t=.55+n*2*np.pi/12;x,y=66+15*np.cos(t),74+15*np.sin(t);q=np.clip((3.5-np.hypot(xx-x,yy-y))*2,0,1);D=D*(1-q[...,None])+np.array((232,224,204),np.float32)*q[...,None]
        q=np.clip((7.5-np.hypot(xx-66,yy-74))*2,0,1);D=D*(1-q[...,None])+np.array((196,38,28),np.float32)*(1.1-.02*(yy-66))[...,None]*q[...,None];return np.clip(D,0,255),np.maximum(np.maximum(body,hs_),cr)
    thing('tel',132,112,tel,0,6)
    n=next(q for q in OUT if q[0]=='tel');_,w,h,_,_,c,al=n;c2=cv2.resize((c*al[...,None]).astype(np.float32),(54*Q,47*Q),interpolation=cv2.INTER_AREA);a2=cv2.resize(al,(54*Q,47*Q),interpolation=cv2.INTER_AREA);save('tels',c2/np.maximum(a2,1e-3)[...,None],a2)
# ---------- the window over Orrin: one square, many mornings
def dots_(L,cell=3.0,ink=.45,lo=(24,21,19),hi=(241,233,212)):
    h,w=L.shape;y,x=np.mgrid[0:h,0:w].astype(np.float32);C=cell*Q;u=(x+y)*.7071/C;v=(y-x)*.7071/C;d=np.sqrt((u-np.round(u))**2+(v-np.round(v))**2)*C;l=np.clip(L,0,255)/255;k=np.clip(.75*C*np.power(1-l,.62)+.5-d,0,1);t=np.clip(((1-k*ink)*(.3+.7*l)-.12)/.88,0,1);return np.array(lo,np.float32)+(np.array(hi,np.float32)-np.array(lo,np.float32))*t[...,None]
def window():
    import city as Y
    z=400*Q/1800;GY=152
    def R(a,y0=0):# the middle of the wide city, palace in the centre
        b=cv2.resize(a[:,450:2250],(400*Q,int(1080*z)),interpolation=cv2.INTER_AREA);o=np.zeros((240*Q,400*Q),np.float32);s=int(y0*Q)
        ys=max(0,-s);yd=max(0,s);n=min(b.shape[0]-ys,240*Q-yd);o[yd:yd+n]=b[ys:ys+n];return o
    yy,xx=np.mgrid[0:240*Q,0:400*Q].astype(np.float32);yy/=Q;xx/=Q
    l1,a1=Y.layer(Y.f1,1.4);l2,a2=Y.layer(Y.f2,.4);l1,a1=R(l1,-34),R(a1,-34);l2,a2=R(l2,-38),R(a2,-38)
    r=np.random.default_rng(6);tr_=np.zeros((240*Q,400*Q),np.float32)
    for _ in range(46):# tracks in the snow
        x0=r.uniform(-60,460);y0=GY+4+r.uniform(0,1)**1.3*66;n=int(r.integers(7,20));sl=r.uniform(-.10,.10)
        for i in range(n):cv2.ellipse(tr_,(int((x0+i*7.5)*Q),int((y0+i*7.5*sl+(i%2)*1.3)*Q)),(int(1.5*Q),int(.7*Q)),0,0,360,1.,-1,cv2.LINE_AA)
    for k in range(-3,4):cv2.line(tr_,(int((200+k*3)*Q),int((GY)*Q)),(int((200+k*10)*Q),240*Q),.0,1)
    for n,sky0,sky1,mul,add,wl,g0,g1 in(('day',168,238,.75,96,1,206,246),('gloom',112,176,.8,56,1,150,196),('dark',30,84,.72,20,0,78,116)):
        S0=sky0+(sky1-sky0)*np.clip(yy/150,0,1)**1.2+(noise(240*Q,400*Q,40)*9)*(1 if n!='dark' else .4)
        A=l1*mul*1.05+add*1.18;B=l2*mul+add*.72
        if n=='dark':B=np.where(l2>200,l2*.24+add,B);A=np.where(l1>150,l1*.25+add,A)
        L=S0*(1-a1)+A*a1;L=L*(1-a2)+B*a2
        G_=g0+(g1-g0)*np.clip((yy-GY)/80,0,1)-tr_*(34 if n!='dark' else 12)+noise(240*Q,400*Q,9)*4;edge_=np.clip((yy-GY)*.8,0,1);L=L*(1-edge_)+G_*edge_
        sh=np.exp(-((yy-GY-2)/5)**2)*(yy>GY)*30;L-=sh;o=dots_(L,2.7,.34 if n!='dark' else .45)
        # snow lies on ledges by day
        save('v_'+n,o)
    # the frame you look through, with a sill
    D=np.zeros((240*Q,400*Q,3),np.float32);m=np.zeros((240*Q,400*Q),np.float32);W_=wood(400,240,(74,44,28))
    def bar(x0,y0,x1,y1):
        nonlocal D,m
        e=np.zeros_like(D);bevel(e,x0,y0,x1,y1,(92,56,34),1);im=Image.new('L',(400*Q,240*Q),0);ImageDraw.Draw(im).rectangle(S(x0,y0,x1,y1),fill=255);k=np.array(im).astype(np.float32)/255;D=D*(1-k[...,None])+e*k[...,None];m=np.maximum(m,k)
    bar(-4,-4,404,7);bar(-4,-4,8,244);bar(392,-4,404,244);bar(-4,48,404,52);bar(-4,206,404,246)
    n=noise(240*Q,400*Q,.6);
    c=np.clip(1-np.abs(xx-14)/(20+5*np.sin(yy*.06)),0,1)*(yy<206)+np.clip(1-np.abs(xx-386)/(20+5*np.sin(yy*.06+1)),0,1)*(yy<206);k=np.clip(c*3,0,1);cu=np.array((128,34,28),np.float32)*(.55+.4*np.sin(xx*1.1+np.sin(yy*.03)*2))[...,None];D=D*(1-k[...,None])+cu*k[...,None];m=np.maximum(m,k)
    s=np.zeros_like(m);d=3*Q;s[d:,d:]=m[:-d,:-d];s=blur(s,2)*.45;T=m+(1-m)*s;save('v_frame',np.clip(D,0,255)*(m/np.maximum(T,1e-3))[...,None],T)
    # people and things, cut from the same drawings as the stories
    from playwright.sync_api import sync_playwright
    def spr(name,w,h,js,tone=1.):
        d=g.evaluate("""([w,h,js])=>{const a=document.createElement('canvas');a.width=w*4;a.height=h*4;X=a.getContext('2d');X.setTransform(4,0,0,4,0,0);eval(js);return a.toDataURL()}""",[w,h,js]).split(',')[1];b=np.array(Image.open(__import__('io').BytesIO(base64.b64decode(d)))).astype(np.float32);b=cv2.resize(b,(w*Q,h*Q),interpolation=cv2.INTER_AREA);l=np.clip(b[...,:1]*tone/255,0,1);save(name,np.array((24,21,19),np.float32)+(np.array((241,233,212),np.float32)-np.array((24,21,19),np.float32))*l,b[...,3]/255)
    legs="const legs=(x,y,h,v,f)=>{const u=h/10;X.clearRect(x-u*2.2,y-u*(DR?2.0:3.1),u*4.4,u*4);const a=f?u*1.3:-u*.2;Ln(v,u*.95,x-u*.5,y-u*3.2,x-u*.6-a,y-u*.3);Ln(v,u*.95,x+u*.5,y-u*3.2,x+u*.6+a,y-u*.3)};"
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.getcwd()+'/bake.html')
        T_=[('cap:1',44,0),('dress:1,hair:60',86,1),('hat:1',30,0),('dress:1,hair:190',58,1),('cap:1',98,0)]
        for i,(o,v,dr) in enumerate(T_):
            for f in(0,1):spr(f'w{i}{f}',22,38,f"const DR={dr};{legs}Man(11,37,34,{v},{{{o}}});legs(11,37,34,{v},{f})")
        for i,(o,v,dr) in enumerate(T_[:3]):
            for f in(0,1):spr(f'p{i}{f}',38,62,f"const DR={dr};{legs}Man(13,61,34,{v},{{{o},sign:1}});legs(13,61,34,{v},{f})")
        for f in(0,1):spr(f's{f}',22,46,f"const DR=0;{legs}Man(10,45,36,58,{{helmet:1,rifle:1}});legs(10,45,36,58,{f})")
        spr('tank',122,54,"Tank(50,53,1,66)")
        spr('tram',118,56,"R(8,14,100,32,70);R(8,14,100,4,120);R(6,10,104,5,45);for(let i=0;i<7;i++)R(13+i*13.4,20,10,12,225);R(8,36,100,3,190);R(12,46,92,4,30);for(const x of[24,40,78,94])C(x,50,5,25);Ln(40,1.6,58,10,70,0);Ln(40,1.2,60,0,82,0)")
        spr('barr',70,34,"for(const x of[10,60]){Ln(50,2.4,x-5,33,x,10);Ln(50,2.4,x+5,33,x,10)}R(2,10,66,9,240);for(let i=0;i<6;i++)P(60,4+i*11,10,9+i*11,10,5+i*11,19,i*11,19);R(27,1,16,16,245);R(33,3,4,12,20);R(29,7,12,4,20)")
        spr('kiosk',52,58,"R(6,18,40,40,60);P(40,0,18,6,6,46,6,52,18);R(10,24,32,14,200);for(let i=0;i<4;i++)R(12+i*7.6,26,6,10,245);for(let i=0;i<4;i++)R(13+i*7.6,27,4,2,30);R(6,40,40,3,110)")
    # fire, six frames
    for f in range(6):
        w,h=64,76;y,x=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);x/=Q;y/=Q;q=np.random.default_rng(40);n1=cv2.resize(q.normal(size=(18,14)).astype(np.float32),(w*Q,h*Q*2),interpolation=cv2.INTER_CUBIC);o=int(f/6*h*Q);n1=np.vstack([n1,n1])[o:o+h*Q];k=(h-y)/h;a=np.clip((n1*.34+.95-k*1.25-np.abs((x-w/2)/(w*.46))**2*.8)*3.4,0,1);c=np.array((255,120,34),np.float32)+(np.array((255,232,150),np.float32)-np.array((255,120,34),np.float32))*np.clip((a-.55)*2.2,0,1)[...,None];save(f'fl{f}',c,a*.95)
    # drapes for a palace that is feeling sure of itself, and a bird on a wall
    def drape(a,m):
        w,h=16,50;yy,xx=np.mgrid[0:h*Q,0:w*Q].astype(np.float32);xx/=Q;yy/=Q;m_=np.clip((w/2-1-np.abs(xx-w/2))*2,0,1)*np.clip((h-4+3*np.cos((xx-w/2)*.8)-yy)*2,0,1);p=np.array((204,36,28),np.float32)*(.86+.2*np.sin(xx*1.5+yy*.05))[...,None];p=p*np.ones((h*Q,w*Q,1));draw(p,lambda d,i:seal(d,8,17,6,c=(246,240,226,255),o=(204,36,28,255)));return p,m_
    thing('drape',16,50,drape,0,1)
    def drape2(a,m):# the sign of the new state on the same cloth
        p,mm=drape(a,m);K=(246,236,216,255);r=p[4*Q:9*Q,3*Q:13*Q].mean((0,1));f=p[36*Q:44*Q].mean(0,keepdims=True)
        p=p.copy();p[8*Q:36*Q]=np.broadcast_to(f,p[8*Q:36*Q].shape)
        draw(p,lambda d,i:(d.polygon(S(*[v for u,w_ in((-1,.75),(-.55,.75),(0,-.45),(.55,.75),(1,.75),(.22,-1),(-.22,-1)) for v in(8+u*5.6,24-w_*6.6)]),fill=K),d.polygon(S(*[v for k in range(10) for v in(8+math.sin(k*math.pi/5)*(2.6 if k%2==0 else 1.1),17.4-math.cos(k*math.pi/5)*(2.6 if k%2==0 else 1.1))]),fill=K)));return p,mm
    thing('drape2',16,50,drape2,0,1)
    im=Image.new('L',(40*Q,30*Q),0);d=ImageDraw.Draw(im);d.ellipse(S(9,9,25,21),fill=255);d.ellipse(S(21,4,31,14),fill=255);d.polygon(S(30,7,37,9,30,11),fill=255);d.polygon(S(12,15,1,6,4,18),fill=255);d.line(S(5,26,34,25),fill=255,width=int(1.5*Q));a=blur(np.array(im).astype(np.float32)/255,.3);save('grbird',np.broadcast_to(np.array((22,18,16),np.float32),a.shape+(3,)).copy(),np.clip(a*(.75+.3*noise(*a.shape,1)),0,1))
# ---------- the opening
def opening():
    f=F('league',118);t='VELDMARK';w=int(sum(f.getlength(c)/Q+4 for c in t))+6;im=Image.new('L',(w*Q,112*Q),0);d=ImageDraw.Draw(im);x=3*Q
    b=f.getbbox('V')
    for c in t:d.text((x,2*Q-b[1]),c,font=f,fill=255);x+=f.getlength(c)+4*Q
    a=np.array(im).astype(np.float32)/255;y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]/a.shape[0];save('veld',dots_(np.full(a.shape,206.,np.float32)-70*y,3.1),a)
    # the Ministry's letter, before anybody has typed on it
    w,h=344,226;m=mask(w,h,[(3,4),(338,2),(340,219),(2,221)],.3,8);a=paper(w,h,(247,243,231),5,crump=.08,age=.25,seed=15);a=edge(a,m,.14);fold(a,76);fold(a,148);draw(a,lambda d,i:(seal(d,32,32,18,o=(247,243,231,255)),d.rectangle(S(14,58,328,59),fill=(196,38,28,255))));s=np.zeros_like(m);d=4*Q;s[d:,d:]=m[:-d,:-d];s=blur(s,2.4)*.6;T=m+(1-m)*s;save('let0',a*(m/np.maximum(T,1e-3))[...,None],T)
    import photos as PH
    for nm in('fam','fam2'):
        c=cv2.resize(ink(nm),(178*Q,128*Q),interpolation=cv2.INTER_AREA);h_,w_=c.shape[:2]
        def ph(a,m):
            W_,H_=194,156;p=np.empty((H_*Q,W_*Q,3),np.float32);p[:]=(246,241,228);p[8*Q:8*Q+h_,8*Q:8*Q+w_]=c;Y_,X_=np.mgrid[0:H_*Q,0:W_*Q];g=np.clip(1-np.abs((X_+Y_*.6)/Q-120)/22,0,1)*.10;p+=(255-p)*g[...,None];mm=mask(W_,H_,[(1,1),(W_-1,1),(W_-1,H_-1),(1,H_-1)],.05,4)
            for n in range(0,W_+1,4):
                for yq in(Q,(H_-1)*Q):cv2.circle(mm,(n*Q,yq),int(1.2*Q),0.,-1,cv2.LINE_AA)
            for n in range(0,H_+1,4):
                for xq in(Q,(W_-1)*Q):cv2.circle(mm,(xq,n*Q),int(1.2*Q),0.,-1,cv2.LINE_AA)
            return p,mm
        thing(nm,194,156,ph,-5 if nm=='fam' else 4,5)
def logos():
    import glob
    for f in sorted(glob.glob(POST+'/fw_*.png')+[POST+'/mlu.png']):
        n=os.path.basename(f)[:-4];a=cv2.cvtColor(cv2.imread(f,cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA).astype(np.float32);h,w=a.shape[0]//4,a.shape[1]//4;a=cv2.resize(a,(w*Q,h*Q),interpolation=cv2.INTER_AREA)
        if n=='mlu':save(n,np.broadcast_to(np.array((27,24,21),np.float32),a.shape[:2]+(3,)).copy(),a[...,3]/255)
        else:save(n.replace('fw_','fw'),a[...,:3])
if __name__=='__main__':
    for k in WHO+['diary','thale2','varga2','osk2']:letter(k)
    for k in WHO+['thale2','varga2','osk2']:envfront(k);envback(k)
    photos();signs();drawings();press();ui();mini();seats();wire();plaza();films();title();raidart();phone();window();opening();logos()
    with open('../romfs/pix.bin','wb') as f:
        f.write(struct.pack('<I',len(OUT)));o=4+len(OUT)*32
        for n,w,h,t,b,_,_2 in OUT:f.write(struct.pack('<20sHHII',n.encode(),w,h,o,t));o+=len(b)
        for e in OUT:f.write(e[4])
    print(len(OUT),'pictures',o//1024,'KB')
    def sheet(fn,names,W):
        im=Image.new('RGB',(W,2400),(90,60,60));x=y=rh=0
        for n in names:
            e=next(q for q in OUT if q[0]==n);c=np.clip(e[5],0,255);bg=np.full_like(c,200.);c=c if e[6] is None else bg*(1-e[6][...,None])+c*e[6][...,None];i=Image.fromarray(c.astype(np.uint8))
            if x+i.width>W:x=0;y+=rh+4;rh=0
            im.paste(i,(x,y));x+=i.width+4;rh=max(rh,i.height)
        im.crop((0,0,W,y+rh)).save(fn)
    N=[q[0] for q in OUT];sheet('/tmp/p6.png',['v_day','v_gloom','v_dark','v_frame','veld','let0','fam']+[n for n in N if n[0] in 'wps' and n[1:].isdigit()]+['tank','tram','barr','kiosk','drape','grbird']+[f'fl{i}' for i in range(6)],1212);sheet('/tmp/p5.png',['rd_0','rd_1','rd_2','rd_3','rd_4','rd_5','rd_bot']+[n for n in N if n[:2]=='i_']+['tel','tels'],1212);sheet('/tmp/p4.png',['c1','c2','c3','c4','logo','wood','pap','card','drawer','drawerh','tk_0','tk_1','ty_0','ty_1','mp_osk','mp_mila','mp_third'],1616);sheet('/tmp/p1.png',[n for n in N if n[:2] in('l_','ef')],1616);sheet('/tmp/p2.png',[n for n in N if n[:3] in('ph_','sg_','st_')],1616);sheet('/tmp/p3.png',[n for n in N if n[:3] in('dr_','pr_','ga_','gb_','ste')]+['eb_thale0','eb_thale1','eb_rusk0','eb_jana0','eb_mila0','eb_wren0'],1616)
