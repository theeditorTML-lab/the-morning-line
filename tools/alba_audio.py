"""music and noises of the documentary "How a Newspaper Is Made": cheerful until the film breaks. a beat is half a second"""
import numpy as np
src=open('audio.py').read();exec(src[:src.index("save('key'")]);exec(src[src.index('hz=lambda'):src.index('# the desk')])
rng=np.random.default_rng(23);LEN=62;L=int(LEN*R);o=np.zeros(L+R*4);fx=np.zeros(L+R*4)
def put(b,x,g=1,to=None):to=o if to is None else to;i=int(b*.5*R);n=min(len(x),len(to)-i);to[i:i+n]+=g*x[:n]
def sec(s,x,g=1):put(s*2,x,g,fx)
def tone(n,d,v,H,att=.03,vib=.004,rel=.10):
    f=hz(n);T=t(d+rel);e=np.minimum(1,T/att)*np.minimum(1,np.maximum(0,(d+rel-T)/rel));P=2*np.pi*f*np.cumsum(1+vib*np.sin(2*np.pi*5.2*T)*np.minimum(1,T/.3))/R;return v*e*sum(a*np.sin(k*P) for k,a in H if k*f<9500)
clar=lambda n,d,v:tone(n,d,v,((1,1),(3,.42),(5,.22),(7,.10),(2,.05)),.025,.0025)
flute=lambda n,d,v:tone(n,d,v,((1,1),(2,.28),(3,.08)),.04,.006)
strg=lambda n,d,v:tone(n,d,v,[(k,1/k**1.15) for k in range(1,11)],.09,.005,.18)
def horn(n,d,v,br=1.):
    T=t(d+.12);e=np.minimum(1,T/.035)*(.78+.22*np.exp(-T*7))*np.minimum(1,np.maximum(0,(d+.10-T)/.10));P=2*np.pi*hz(n)*np.cumsum(1+.004*np.sin(2*np.pi*5.4*T)*np.minimum(1,T/.4))/R;return v*sum(np.sin(k*P+.2*k)*np.exp(-(k-1)*(.42/br)*(1.35-.35*e))*e for k in range(1,14) if k*hz(n)<9500)
def pizz(n,v):T=t(.5);return v*sum(np.sin(2*np.pi*hz(n)*k*T)*np.exp(-T*(9+4*k))/k for k in range(1,6))*np.minimum(1,T/.003)
def cym(v,l=.7):return v*env(bp(N(2.),2800,9500),.002,l)
def bell(n,v,l=.9):return v*env(sum(a*np.sin(2*np.pi*hz(n)*k*t(2)) for k,a in((1,1),(2.76,.4),(5.4,.2))),.001,l)
# ---- leader
for b in(0,2,4):put(b,.16*np.sin(2*np.pi*1000*t(.09))*np.hanning(int(.09*R)))
# ---- the emblem, 3-7.5 s: a sunrise. strings climb, then the call
for i,n in enumerate((48,55,60,64,67,72,76)):put(6+i*.42,strg(n,4.6-i*.21,.045+.006*i))
for b,ns,d in((9,(67,),.2),(9.5,(72,),.2),(10,(76,),.42),(11,(74,),.2),(11.5,(76,),.2),(12,(79,72,76,64),1.35)):
    for n in ns:put(b,horn(n,d,.17 if n==ns[0] else .10,1.2))
put(12,bell(84,.10));put(12,cym(.14,.9))
# ---- the title, 7.5-10 s
for i,n in enumerate((79,76,72,76,79,84,83,81,79,77)):put(15+i*.5,clar(n,.18,.09))
for i,n in enumerate((48,43,48,43,50)):put(15+i,pizz(n,.34))
# ---- the tune, 10-44 s: 17 bars of four in C, light, a little pleased with itself
A=[(0,67,.5),(.5,72,.5),(1,76,.75),(1.75,74,.25),(2,72,.5),(2.5,69,.5),(3,67,1),(4,69,.5),(4.5,74,.5),(5,77,.75),(5.75,76,.25),(6,74,.5),(6.5,71,.5),(7,67,1),
   (8,67,.5),(8.5,72,.5),(9,76,.5),(9.5,79,.5),(10,81,.75),(10.75,79,.25),(11,77,.5),(11.5,76,.5),(12,74,.5),(12.5,76,.25),(12.75,74,.25),(13,71,.5),(13.5,74,.5),(14,72,1.5)]
B=[(0,76,.5),(.5,75,.5),(1,76,.5),(1.5,72,.5),(2,69,1),(3,71,.5),(3.5,72,.5),(4,74,.5),(4.5,73,.5),(5,74,.5),(5.5,71,.5),(6,67,1.6),(8,76,.5),(8.5,77,.5),(9,78,.5),(9.5,79,.5),(10,81,.5),(10.5,79,.5),(11,76,1),(12,74,.25),(12.25,76,.25),(12.5,74,.5),(13,72,.5),(13.5,71,.5),(14,74,1),(15,67,.5),(15.5,71,.5)]
CA=[(48,(60,64,67)),(45,(60,64,69)),(50,(62,65,69)),(43,(59,65,67)),(48,(60,64,67)),(53,(60,65,69)),(43,(59,62,65)),(48,(60,64,67))]
CB_=[(45,(60,64,69)),(45,(60,64,69)),(50,(62,66,69)),(43,(59,62,67)),(48,(60,64,67)),(53,(60,65,69)),(50,(60,62,66)),(43,(59,62,65))]
def comp(b0,C,v=1,n=16):
    for i,(r_,c) in enumerate(C):
        for q in(0,1):
            b=i*2+q
            if b>=n:continue
            put(b0+b,pizz(r_ if q==0 else r_-5 if r_>47 else r_+7,.36*v))
            for m in c:put(b0+b+.5,pizz(m,.13*v))
def mel(b0,P,ins,v,tr=0,leg=.86):
    for b,m,d in P:put(b0+b,ins(m+tr,d*.5*leg,v))
comp(20,CA);mel(20,A,clar,.13)
comp(36,CB_);mel(36,B,strg,.055,0,1.);mel(36,[(b,m-8 if m in(76,79) else m-7,d) for b,m,d in B if d>=.5],clar,.05)
comp(52,CA,.8);mel(52,A,flute,.12,12);[put(52+i*2,strg(c[1],.95,.035)) for i,c in enumerate((x[0],x[1][0],x[1][1]) for x in CA)]
comp(68,CB_[:4]+CA[4:],1.1);mel(68,B[:12],horn,.12,-12,.9);mel(68,[q for q in A if q[0]>=8],horn,.13,0,.9);mel(68,[q for q in A if q[0]>=8],strg,.045,12,1)
for i in range(16):put(68+i,.10*env(bp(N(.2),900,6500),.001,.05))
for i in range(9):put(84+i*.5,strg((60,64,67,72,76,79,84,88,91)[i],.5,.05))
for n in(48,60,64,67,72):put(88,strg(n,2.2,.06))
# ---- the noises
crw=bp(rng.normal(size=int(4.6*R)),300,1500);crw/=np.abs(crw).max()
sec(10,crw*np.hanning(len(crw))**.4,.10);sec(11.2,bell(86,.14,.35));sec(11.55,bell(86,.14,.35));sec(14.5,crw[:int(4*R)]*np.hanning(int(4*R))**.4,.17)
for i in range(9):sec(15+i*.33+rng.random()*.08,env(bp(N(.12),1800,6000),.03,.035),.06)# the pencil
sec(18.55,env(bp(N(.1),600,3500),.001,.018),.5);sec(18.6,cym(.05,.2))# the photograph
T0=23.5
while T0<27.4:# typewriters
    sec(T0,env(bp(N(.07),900,5000),.001,.012),rng.uniform(.10,.26));T0+=rng.choice((.07,.09,.13,.2))
sec(25.1,bell(93,.10,.3));sec(26.9,bell(93,.08,.3))
sec(28.4,env(np.sin(2*np.pi*(70-60*t(.28))*t(.28)),.002,.07)*1.4,.55);sec(28.4,env(bp(N(.2),150,1200),.001,.03),.7);sec(30.1,env(bp(N(.4),1500,7000),.12,.10),.25)
for i in range(3):sec(32.0+i*1.2,env(bp(N(.22),1500,7000),.04,.06),.16)
for i in range(27):sec(35.5+i*.15,env(bp(N(.14),60,500),.004,.05)*2+env(np.sin(2*np.pi*88*t(.14)),.002,.05),.17);sec(35.57+i*.15,env(bp(N(.06),1200,4000),.001,.012),.10)
sec(39.5,crw[:int(4*R)]*np.hanning(int(4*R))**.4,.15)
for q in(39.9,41.4,42.9):# the boy who sells it, too far to understand
    x=t(.5);f=520+90*np.sin(2*np.pi*1.6*x);sec(q,bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/R))*np.hanning(len(x))**.6,500,1700),.10)
# ---- all of it on old film
def old(o,hiss=1.):
    w=np.arange(L)+R*.0011*np.sin(2*np.pi*.55*np.arange(L)/R)+R*.00025*np.sin(2*np.pi*6.1*np.arange(L)/R);o=np.interp(w,np.arange(L),o[:L]);rv=o+.18*np.roll(o,int(.043*R))+.11*np.roll(o,int(.071*R));return np.tanh(1.7*bp(rv,150,4300)/np.abs(rv).max()*1.4)
m=o[:L]/np.abs(o[:L]).max()+fx[:L]*1.25
# at 46 s the film stops in the gate: the sound runs down with it
a=int(45.7*R);b=int(47.3*R);k=np.arange(b-a)/(b-a);pos=a+np.cumsum(np.maximum(0,1-k)**1.4);m[a:b]=np.interp(pos,np.arange(L),m)*(1-k)**.5;m[b:]=0
m=old(m);h=bp(rng.normal(size=L),900,4200);h/=np.abs(h).max();run=np.ones(L);run[a:b]=1-k;run[b:]=0
m=m*.9+.030*h*(.25+.75*run)
for _ in range(330):
    i=rng.integers(0,L-60)
    if run[i]>.5 or rng.random()<.12:m[i:i+rng.integers(4,30)]+=rng.choice((-1,1))*rng.uniform(.03,.12)
cl=env(bp(N(.03),500,3000),.001,.006);ph=np.cumsum(run*24/R);last=-1
for i in range(0,L-len(cl)):
    q=int(ph[i])
    if q!=last:m[i:i+len(cl)]+=.085*cl;last=q
# it burns
z=np.zeros(L)
def zs(s,x,g=1):i=int(s*R);n=min(len(x),L-i);z[i:i+n]+=g*x[:n]
for _ in range(120):s=45.95+rng.random()**1.4*2.1;zs(s,env(bp(N(.05),1200,8000),.001,rng.uniform(.003,.012)),rng.uniform(.10,.5))
n=int(2.4*R);zs(45.9,bp(rng.normal(size=n),300,2600)/4*np.hanning(n)**.7,.22);zs(47.2,env(np.sin(2*np.pi*52*t(1.6)),.02,.35),.35)
# today: a room, a clock, somebody turns a page. three notes that do not finish
n=int(12*R);w_=bp(rng.normal(size=n),120,520);w_/=np.abs(w_).max();e=np.minimum(1,np.arange(n)/R/1.5);zs(50,w_*e*(.75+.25*np.sin(2*np.pi*.17*np.arange(n)/R)),.10)
for i in range(11):zs(50.3+i,env(bp(N(.05),1400,4800),.001,.008),.17 if i%2 else .12)
for s,nn,v in((51.0,57,.12),(52.3,64,.10),(53.6,60,.10),(55.4,57,.12),(55.45,53,.12),(57.6,64,.10),(58.4,71,.12),(58.45,52,.13)):zs(s,piano(nn,1.6,v))
zs(54.6,env(bp(N(.7),90,700),.2,.25),.35);zs(57.3,env(bp(N(.35),1500,7000)*(1+.7*np.sin(2*np.pi*19*t(.35))),.05,.10),.30)
f=np.ones(L);f[-int(1.2*R):]=np.linspace(1,0,int(1.2*R))**1.4;f[:200]=np.linspace(0,1,200);x=(m+z*1.15)*f;x=np.tanh(x*1.1);save('film',x,.74)
if __name__=='__main__':
    import wave;x=np.fromfile('../romfs/film.pcm','<i2');q=wave.open('/tmp/film.wav','wb');q.setparams((1,2,R,0,'NONE',''));q.writeframes(x.tobytes());q.close();print(len(x)/R,'s');print([int(np.sqrt((x[i:i+R].astype(float)**2).mean())) for i in range(0,len(x)-R+1,R)])
