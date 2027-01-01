"""the sound of the seven endings, 25 seconds each. python3 ends_audio.py [name]"""
import numpy as np,sys,wave
s_=open('alba_audio.py').read();src=open('audio.py').read()
exec(src[:src.index("save('key'")]);exec(src[src.index('hz=lambda'):src.index('# the desk')])
i=s_.index('def tone(');exec(s_[i:s_.index('# ---- leader')])
A=eval(s_[s_.index('A=[')+2:s_.index('\nB=[')]);LEN=25;L=int(LEN*R)
def seq(*p):return p
class T:
    def __init__(s,name,seed):s.n=name;s.o=np.zeros(L+R*5);s.f=np.zeros(L+R*5);globals()['rng']=np.random.default_rng(seed)
    def m(s,t0,x,g=1):i=int(t0*R);n=min(len(x),len(s.o)-i);s.o[i:i+n]+=g*x[:n]
    def x(s,t0,x,g=1):i=int(t0*R);n=min(len(x),len(s.f)-i);s.f[i:i+n]+=g*x[:n]
    def done(s,hum=1.,m=1.):
        # the page: the press comes down on the headline
        for q in(20.05,):s.x(q,env(bp(N(.3),1500,7000),.03,.07),.25)
        s.x(20.9,env(np.sin(2*np.pi*(74-50*t(.5))*t(.5)),.002,.12)*1.5+env(bp(N(.5),90,900),.001,.05),.95);s.x(20.96,env(bp(N(.1),1500,5000),.001,.02),.25)
        o=s.o[:L];o=o/max(1e-6,np.abs(o).max())*m+s.f[:L]*1.0
        w=np.arange(L)+R*.0011*np.sin(2*np.pi*.55*np.arange(L)/R)+R*.00025*np.sin(2*np.pi*6.1*np.arange(L)/R);o=np.interp(w,np.arange(L),o);rv=o+.18*np.roll(o,int(.043*R))+.11*np.roll(o,int(.071*R));o=np.tanh(1.5*bp(rv,90,4300)/max(1,np.abs(rv).max())*1.35)
        h=bp(rng.normal(size=L),900,4200);h/=np.abs(h).max();o=o*.92+.026*hum*h
        for _ in range(int(120*hum)):i=rng.integers(0,L-60);o[i:i+rng.integers(4,30)]+=rng.choice((-1,1))*rng.uniform(.02,.09)
        c=env(bp(N(.03),500,3000),.001,.006)
        for i in range(int(LEN*24)-2):j=int(i*R/24);o[j:j+len(c)]+=.055*hum*c
        f=np.ones(L);f[-int(1.*R):]=np.linspace(1,0,int(1.*R))**1.4;f[:200]=np.linspace(0,1,200);save('e_'+s.n,o*f,.74);x=np.fromfile(f'../romfs/e_{s.n}.pcm','<i2');q=wave.open(f'/tmp/e_{s.n}.wav','wb');q.setparams((1,2,R,0,'NONE',''));q.writeframes(x.tobytes());q.close();print(s.n,[int(np.sqrt((x[i:i+R].astype(float)**2).mean()))//10 for i in range(0,len(x)-R+1,R)])
step=lambda v=1:v*(env(np.sin(2*np.pi*(95-40*t(.2))*t(.2)),.002,.03)+.5*env(bp(N(.2),200,1800),.001,.02))
def crowd(d,lo=300,hi=1500):k=int(d*R);x=bp(rng.normal(size=k),lo,hi)*(1+.35*np.sin(2*np.pi*.7*np.arange(k)/R)+.2*np.sin(2*np.pi*1.9*np.arange(k)/R));return x/np.abs(x).max()*np.minimum(1,np.arange(k)/R/.8)*np.minimum(1,(k-np.arange(k))/R/.8)
def wind(d):k=int(d*R);x=bp(rng.normal(size=k),150,650);return x/np.abs(x).max()*(.6+.4*np.sin(2*np.pi*.19*np.arange(k)/R))*np.minimum(1,np.arange(k)/R)*np.minimum(1,(k-np.arange(k))/R)
def voice(d,f0,seed):# a man on the other side of a wall: words without words
    r=np.random.default_rng(seed);o=np.zeros(int(d*R));p=0
    while p<d-.3:
        l=r.uniform(.09,.24);T_=t(l);f=f0*(1+.12*r.normal())*(1-.15*T_/l);ph=2*np.pi*np.cumsum(f)/R;x=sum(np.sin(k*ph)/k for k in range(1,14));F=r.uniform(330,720);x=bp(x,F*.7,F*1.5)+.5*bp(x,F*2,F*2.7);x=x/np.abs(x).max()*np.hanning(len(x))**.6*r.uniform(.5,1);i=int(p*R);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n];p+=l+(r.uniform(.25,.5) if r.random()<.16 else r.uniform(0,.04))
    return bp(o,80,650)
def ring(d):T_=t(d);return sum(a*np.sin(2*np.pi*f*T_) for f,a in((1420,1),(1780,.9),(2860,.4)))*(.55+.45*np.sign(np.sin(2*np.pi*21*T_)))*np.minimum(1,T_/.01)*np.minimum(1,(d-T_)/.06)
def knock():
    a=T('arrest',31);n=int(12.2*R);h=np.sin(2*np.pi*50*t(12.2))*.5+np.sin(2*np.pi*100*t(12.2))*.3;a.x(0,h*np.minimum(1,np.arange(len(h))/R),.030)
    for i in range(6):a.x(.25+i*.46,step(),.16+.07*i);a.x(.43+i*.46,step(),.08+.05*i)
    for q in(3.7,4.15,4.6,5.75,6.02,6.29):a.x(q,env(np.sin(2*np.pi*(150-60*t(.25))*t(.25)),.001,.045)*1.3+env(bp(N(.25),250,1600),.001,.025),1.05 if q<5 else 1.25)
    a.x(7.0,env(bp(N(.12),500,2600),.001,.02),.6);T_=t(1.3);a.x(7.1,bp(np.sign(np.sin(2*np.pi*np.cumsum(70+45*np.sin(2.4*T_))/R)),500,2300)*np.hanning(len(T_)),.13)
    for i in range(5):a.x(8.6+i*.37,step(),.7)
    a.x(8.3,voice(3.6,105,5),1.0);a.x(9.5,voice(2.5,150,8),.62);a.x(12.2,env(bp(N(.08),900,4000),.001,.010),1.1)
    a.x(12.5,env(np.sin(2*np.pi*(60-20*t(1.2))*t(1.2)),.002,.30),.55)
    for q in(15.2,16.2,17.2,18.2,19.2):a.x(q,env(np.sin(2*np.pi*48*t(.3)),.005,.06),.5);a.x(q+.24,env(np.sin(2*np.pi*44*t(.3)),.005,.05),.32)
    for i in range(9):a.x(14.9+i*.55,step(),.12)
    a.x(17.1,sum(np.sin(2*np.pi*f*t(1))*np.exp(-t(1)*9) for f in(2100,3170,4400)),.05);a.x(19.6,env(bp(N(.5),900,5000),.05,.1),.5)
    for n,v in((33,.5),(40,.4),(45,.3)):a.m(21.0,piano(n,2.6,v))
    a.done(.55,.5)
def closed():
    a=T('closed',32);a.x(0,wind(20),.13);bs=.56
    def tune(t0,P,ins,v,n,slow=1.):
        for b,m,d in P:
            if b<n:a.m(t0+b*bs*slow,ins(m,d*bs*slow*.9,v))
    tune(.2,A,clar,.16,7);[a.m(.2+i*bs*2,pizz(n,.3)) for i,n in enumerate((48,45,50,43))];[a.m(.2+i*bs*2+bs,pizz(n+16,.18)) for i,n in enumerate((48,45,50,43))]
    a.x(0,crowd(4,300,1400),.16);tune(4.2,A,clar,.12,6);[a.m(4.2+i*bs*2,pizz(n,.22)) for i,n in enumerate((48,45,50))];a.x(4,crowd(3.6,300,1400),.06)
    tune(8.5,[(0,67,1),(1.5,72,1),(3,76,2)],lambda n,d,v:piano(n,d,v),.20,9)
    for i in range(3):a.x([.6,4.8,9.2][i],env(bp(N(.12),150,1200),.001,.02),.35)
    a.x(13.6,env(bp(N(.12),120,900),.001,.05),.5)
    for q in(14.4,15.0,15.6,16.3,16.9):a.x(q,env(bp(N(.45),1300,7000)*(1+.7*np.sin(2*np.pi*23*t(.45))),.06,.12),.42)
    for i,(n,d) in enumerate(((64,1.2),(62,1.2),(60,2.6))):a.m(16.4+i*1.15,piano(n,d,.17));a.m(16.4+i*1.15,piano(n-24,d,.15))
    for n in(45,52,57,60):a.m(21.0,strg(n,3.2,.06))
    a.done()
def broke():
    a=T('broke',33);P=[(0,72),(.5,71),(1,72),(1.5,68),(2,67),(3,63),(4,65),(4.5,67),(5,68),(5.5,65),(6,62),(7,67)];b=.40
    for r_ in range(4):
        for q,n in P:a.m(.3+(r_*8+q)*b,pizz(n+(12 if r_%2 else 0),.30));r_%2 and a.m(.3+(r_*8+q)*b,clar(n,.20,.07))
        for q in range(8):a.m(.3+(r_*8+q)*b,tone((36,43,36,43,41,36,43,43)[q],.20,.22,((1,1),(2,.5),(3,.3)),.02,0))
    for q in(.4,1.5,2.6,3.7,4.6):T_=t(.5);a.x(q,bp(np.sign(np.sin(2*np.pi*np.cumsum(150+60*np.sin(9*T_))/R)),500,1900)*np.hanning(len(T_)),.10)
    a.x(5.3,env(np.sin(2*np.pi*(80-40*t(.5))*t(.5)),.002,.10)+env(bp(N(.5),150,1800),.001,.05),1.1)
    for q in(7.0,8.1,9.2):T_=t(.5);a.x(q,bp(np.sign(np.sin(2*np.pi*np.cumsum(170+80*np.sin(8*T_))/R)),500,1900)*np.hanning(len(T_)),.08)
    for i in range(6):a.x(11.1+i*.13,env(bp(N(.1),300,2400),.001,.018),.6)
    for i,n in enumerate((84,88,91,96)):a.m(12.0+i*.09,bell(n,.10,.5))
    P2=[(0,79,1),(1,84,.5),(1.5,83,.5),(2,84,1),(3,80,1),(4,79,1.5),(5.5,77,.5),(6,75,1),(7,74,1),(8,72,2)]
    for q,n,d in P2:a.m(13.0+q*.62,flute(n,d*.55,.13))
    for i in range(6):
        for j,n in enumerate(((48,63,67),(43,62,65),(48,63,67))[i%3]):a.m(13.0+i*1.24+j*.41,pizz(n,.26 if j==0 else .15))
    for i in range(4):a.x(14.0+i*1.5,env(bp(N(.35),2000,7000),.08,.12),.10)
    a.x(19.3,bell(96,.14,.5));a.x(19.42,bell(103,.12,.6))
    for i,n in enumerate((60,63,67,72,75)):a.m(21.0+i*.05,pizz(n,.4));a.m(21.0,strg(n-12,1.0,.05))
    a.m(22.3,pizz(36,.5));a.done()
def train():
    a=T('train',34)
    for q,v in((.5,.42),(2.4,.42),(4.0,.42),(15.2,.24),(16.7,.24)):a.x(q,ring(1.15),v*.34)
    for i in range(20):a.x(.2+i,env(bp(N(.05),1400,4800),.001,.008),.10 if (i<5 or i>=15) else 0)
    T_=t(1.5);a.x(5.05,sum(np.sin(2*np.pi*f*T_*(1-.012*T_)) for f in(587,740,880))*np.minimum(1,T_/.08)*np.minimum(1,(1.5-T_)/.3),.10)
    q=5.6;d=.62
    while q<15:a.x(q,env(bp(N(.4),120,1500),.03,.10),.34 if q<10 else .16);q+=d;d=max(.21,d*.93)
    q=10.0
    while q<15:a.x(q,env(bp(N(.1),200,1600),.001,.02),.30);a.x(q+.13,env(bp(N(.1),200,1600),.001,.02),.24);q+=.62
    for s,ns,d in((8.2,(48,55,64,67),2.4),(10.4,(53,57,65,72),2.4),(12.6,(48,55,67,76),2.6)):
        for n in ns:a.m(s,strg(n,d,.10))
    for s,n,d in((9.8,72,.6),(10.4,76,.9),(11.3,77,.45),(11.8,79,.9),(12.7,84,1.6)):a.m(s,flute(n,d,.12))
    a.x(5,crowd(4.5,250,900),.07)
    for n in(41,48,57,60,64,72):a.m(21.0,strg(n,3.3,.07))
    a.m(21.0,piano(84,2,.10));a.done()
def loyal():
    a=T('loyal',35);a.x(0,crowd(20),.25)
    for q in(3.6,9.4,11.6,14):a.x(q,crowd(2.6,500,2600),.30)
    M=[(0,65,1),(1,70,1.5),(2.5,70,.5),(3,74,1),(4,72,.75),(4.75,70,.25),(5,72,1),(6,77,2),(8,75,1),(9,74,1),(10,72,1),(11,70,1),(12,74,1.5),(13.5,72,.5),(14,70,2)];b=.50
    for r_ in range(2):
        for q,n,d in M:
            for k,g in((0,1),(-12,.5),(-5,.22)):a.m(.3+(r_*16+q)*b,horn(n+k,d*b*.9,.16*g,1.2))
        for q in range(16):a.m(.3+(r_*16+q)*b,horn((34,41)[q%2]+(5 if 8<=q<12 else 0),.28,.26,.75));a.x(.3+(r_*16+q)*b,env(np.sin(2*np.pi*(62-24*t(.4))*t(.4)),.002,.10),.32);a.x(.3+(r_*16+q+.5)*b,env(bp(N(.15),900,6500),.001,.04),.10)
    a.x(.3,cym(.14));a.x(8.3,cym(.14))
    for n,v in((46,.2),(53,.13),(58,.12),(61,.12),(64,.10)):a.m(16.4,horn(n,3.2,v,.8))
    for n in(34,41,46,49,52):a.m(21.0,strg(n,3.2,.09))
    a.done()
def general():
    a=T('general',36);n=int(8*R);r_=bp(rng.normal(size=n),35,170);r_/=np.abs(r_).max();a.x(0,r_*(.7+.3*np.sign(np.sin(2*np.pi*11*np.arange(n)/R)))*np.minimum(1,np.arange(n)/R/2)*np.minimum(1,(n-np.arange(n))/R/2),.75)
    for i in range(28):a.x(.4+i*.21,env(bp(N(.08),900,3600),.001,.012),.09)
    for i in range(10):
        q=.5+i*2.0;a.x(q,env(np.sin(2*np.pi*(55-18*t(.8))*t(.8)),.002,.22),.75)
        for j in(1.0,1.25,1.5,1.75):a.x(q+j,env(bp(N(.15),900,6000),.001,.045),.16)
    for s,ns,d in((.5,(36,43),3.6),(4.5,(36,42),3.6),(8.5,(34,41),3.6),(12.5,(36,43,48),3.6)):
        for m_ in ns:a.m(s,horn(m_,d,.24,.6))
    a.x(6.4,env(bp(N(1.2),250,1500),.3,.5),.30);a.x(9.9,env(bp(N(1.4),250,1500),.3,.5),.30);a.x(12.0,env(np.sin(2*np.pi*(110-50*t(.3))*t(.3)),.001,.05)+env(bp(N(.3),200,1500),.001,.04),.9)
    T_=t(1.2);a.x(14.0,bp(np.sign(np.sin(2*np.pi*np.cumsum(190+50*np.sin(5*T_))/R)),500,1700)*np.hanning(len(T_)),.10)
    for q in(16.6,17.0):a.x(q,step(),.8)
    for m_ in(36,43,48,51,55):a.m(21.0,horn(m_,2.8,.14,.8))
    a.done()
def wren():
    a=T('wren',37)
    q=.3
    while q<4.2:a.x(q,env(bp(N(.12),1800,6000),.03,.035),.17);q+=.2+rng.random()*.12
    for s,n,d in((.4,69,.8),(1.2,72,.8),(2.0,76,1.4),(3.4,74,.7),(4.1,72,1.5)):a.m(s,piano(n,d,.20))
    for s,n in((.4,45),(2.0,41),(4.1,48)):a.m(s,piano(n,2,.20))
    a.x(4.0,env(bp(N(.25),1800,6000),.05,.06),.16)
    a.x(6.2,crowd(7.4),.22);a.x(9.6,crowd(3.8,500,2600),.24)
    for i,(n,d) in enumerate(((60,.4),(64,.4),(67,.4),(72,.8),(71,.4),(72,.4),(76,1.2))):
        s=6.4+sum(x[1] for x in ((60,.4),(64,.4),(67,.4),(72,.8),(71,.4),(72,.4),(76,1.2))[:i])*1.35;a.m(s,strg(n+12,d*1.3,.08));a.m(s,clar(n,d*1.25,.12))
    for s in(6.4,7.5,8.6,9.7,10.8,11.8):a.m(s,pizz(48 if s<9 else 43,.35));a.m(s+.54,pizz(60,.2))
    a.x(12.9,env(bp(N(.7),600,8000),.001,.12),1.0)
    for n in(45,51,57,60):a.m(14.2,strg(n,5.4,.055))
    for s,n in((15.6,69),(16.6,68),(18.2,63)):a.m(s,piano(n,2,.20))
    for i in range(5):a.x(14.8+i*.16,env(bp(N(.12),1800,6500),.02,.03),.34)
    for n in(33,40,45,48,51):a.m(21.0,piano(n,2.6,.17))
    a.done()
def paper():
    a=T('paper',38);b=.5
    for r_,(t0,bars) in enumerate(((.3,16),(8.3,16),(16.3,8))):
        for q,m,d in A:
            if q>=bars:continue
            if r_==0:a.m(t0+q*b,clar(m,d*b*.86,.14))
            else:a.m(t0+q*b,strg(m,d*b,.06));a.m(t0+q*b,flute(m+12,d*b*.86,.10));r_==1 and a.m(t0+q*b,horn(m-12,d*b*.9,.10))
        for i,(rt,ch) in enumerate(((48,(60,64,67)),(45,(60,64,69)),(50,(62,65,69)),(43,(59,65,67)),(48,(60,64,67)),(53,(60,65,69)),(43,(59,62,65)),(48,(60,64,67)))):
            for q in(0,1):
                if i*2+q<bars:a.m(t0+(i*2+q)*b,pizz(rt if q==0 else rt-5 if rt>47 else rt+7,.36));[a.m(t0+(i*2+q+.5)*b,pizz(c,.13)) for c in ch]
    for i in range(10):a.x(.7+i*.54,env(bp(N(.18),1500,7000),.03,.04),.30);a.x(.86+i*.54,env(bp(N(.08),200,1500),.001,.015),.42)
    a.x(6.3,crowd(13.6,300,1600),.20);[a.x(q,crowd(1.6,600,2600),.20) for q in(12.2,14.6,17)]
    for q,f,s_ in((11.9,190,3),(13.2,250,4),(14.6,180,5),(15.9,260,6),(17.2,200,7)):a.x(q,voice(1.3,f,s_),.45)
    [a.x(q,bell(91,.12,.4)) for q in(7.2,9.6)]
    for n in(48,55,60,64,67,72,76):a.m(21.0,strg(n,3.2,.07))
    a.m(21.0,horn(60,2.6,.14));a.m(21.0,cym(.12,.9));a.done()
def record():
    a=T('record',39);n=int(7*R);r_=bp(rng.normal(size=n),200,900);a.x(0,r_/np.abs(r_).max()*np.minimum(1,(n-np.arange(n))/R),.03)
    for q in(.35,.65):a.x(q,env(np.sin(2*np.pi*(210-90*t(.2))*t(.2)),.001,.03)+env(bp(N(.2),500,2600),.001,.015),1.1)
    q=2.0
    for i in range(4):a.x(q,voice(.85,118,20+i),.85);q+=1.25
    a.x(7,wind(8.2),.17);[a.x(7.2+i*.62+rng.random()*.2,env(bp(N(.10),900,3800),.004,.018),.10) for i in range(10)]
    for i in range(6):q=7.6+i*2.05;a.x(q,sum(g*np.sin(2*np.pi*f*t(3))*np.exp(-t(3)*d) for f,g,d in((196,1,1.1),(392.5,.5,1.8),(470,.42,2.2),(587,.25,3),(790,.2,4))),.13)
    for s,ns,d in((2.2,(45,52),4.6),(7.2,(45,52,57,60),3.9),(11.3,(41,48,57,60),3.7),(15.2,(40,47,56,59),4.4)):
        for m in ns:a.m(s,strg(m,d,.075))
    for s,m,d in((8.2,69,1.6),(9.9,72,1.0),(11.3,71,1.4),(12.9,69,1.8),(15.6,68,3.2)):a.m(s,flute(m,d,.085))
    a.x(15.0,env(bp(N(.25),200,1400),.001,.03),.4)
    for m in(33,45,52,57,61,64):a.m(21.0,strg(m,3.4,.075))
    a.m(21.0,piano(45,2.6,.25));a.done(.8)
def grey():
    a=T('grey',40);[a.x(.3+i,env(bp(N(.05),1400,4800),.001,.008),.15 if i%2 else .10) for i in range(20)];a.x(.9,voice(2.3,235,9),.50)
    for q in(6.9,10.7):a.x(q,env(bp(N(.9),1100,6500)*(1+.6*np.sin(2*np.pi*13*t(.9))),.25,.22),.38);a.x(q+1.5,env(bp(N(.12),150,1200),.001,.02),.25)
    a.x(15.1,voice(.9,112,14),.55)
    for s,m,v in((3.4,64,.16),(4.4,62,.14),(5.6,60,.17),(7.6,64,.15),(8.6,62,.13),(9.8,59,.17),(11.6,64,.14),(12.6,62,.12),(13.8,57,.16),(17.0,60,.13),(18.6,59,.12)):a.m(s,piano(m,2.4,v))
    for s,m in((3.4,45),(5.6,41),(7.6,45),(9.8,40),(11.6,45),(13.8,38),(17.0,40)):a.m(s,piano(m,2.6,.16))
    for m in(45,52,59,60):a.m(21.0,piano(m,3,.14))
    a.done(1.1,.7)
def cellar():
    a=T('cellar',41);[a.x(.2+i*.31,step(),(.30+.45*np.exp(-((i-7)/4.)**2))) for i in range(16)];a.x(0,wind(9),.07)
    [a.x(1.1+i*1.7,env(np.sin(2*np.pi*(900+260*t(.06)*9)*t(.06)),.001,.012),.09) for i in range(6)]
    for i,q in enumerate((5.4,6.2,7.0,7.9,8.6,9.3)):T_=t(.42);a.x(q,bp(np.sign(np.sin(2*np.pi*np.cumsum(330+90*np.sin(14*T_))/R)),700,3200)*np.hanning(len(T_)),.07);a.x(q+.42,sum(np.sin(2*np.pi*f*t(.2))*np.exp(-t(.2)*30) for f in(1250,2130,3300)),.09)
    a.x(10.7,env(np.sin(2*np.pi*(88-45*t(.4))*t(.4)),.002,.09)+env(bp(N(.4),200,1700),.001,.05),1.15);T_=t(.7);a.x(11.3,bp(np.sign(np.sin(2*np.pi*np.cumsum(140+50*np.sin(6*T_))/R)),400,2000)*np.hanning(len(T_)),.11);a.x(12.5,env(bp(N(.7),1300,7000)*(1+.6*np.sin(2*np.pi*17*t(.7))),.15,.18),.42)
    [a.x(14.6+i*.40,step(),.50-.04*i) for i in range(3)];a.x(15.0,env(bp(N(1.7),1500,7500),.5,.55),.40);[a.x(18.3+i*.34,step(),.45-.07*i) for i in range(6)]
    for s,m,d in((.4,33,4.4),(5.0,33,2.4),(7.4,36,2.4)):a.m(s,strg(m,d,.10));a.m(s,strg(m+7,d,.05))
    for i in range(20):a.m(5.0+i*.25,pizz((45,52,57,60)[i%4],.10+.006*i))
    for s,m,d in((12.4,64,.5),(12.9,69,1.2),(14.2,67,.5),(14.7,72,1.6),(16.4,71,.6),(17.0,72,.6),(17.6,76,2.4)):a.m(s,strg(m,d,.085));a.m(s,clar(m-12,d,.09))
    for s,ns,d in((12.6,(45,52,57),2),(14.7,(41,53,57),2.2),(17.0,(43,50,59),2.6)):[a.m(s,strg(m,d,.06)) for m in ns]
    for m in(48,55,60,64,67):a.m(21.0,strg(m,3.3,.08));a.m(21.0,horn(m,2.4,.06))
    a.done()
def fire(d,g=1.):
    n=int(d*R);x=bp(rng.normal(size=n),120,1100);x=x/np.abs(x).max()*(.6+.4*np.abs(np.sin(2*np.pi*.9*np.arange(n)/R)))*.35
    for _ in range(int(26*d)):i=rng.integers(0,max(1,n-1600));q=env(bp(N(.05),1200,8000),.001,rng.uniform(.002,.009))*rng.uniform(.2,1);x[i:i+len(q)]+=q
    return x*g*np.minimum(1,np.arange(n)/R/.5)*np.minimum(1,(n-np.arange(n))/R/.5)
stamp=lambda:env(np.sin(2*np.pi*(90-55*t(.35))*t(.35)),.002,.07)*1.2+env(bp(N(.35),200,1800),.001,.03)
rust=lambda d=.4,g=1.:g*env(bp(N(d),1400,7000)*(1+.6*np.sin(2*np.pi*17*t(d))),d*.25,d*.3)
def t_yes():
    a=T('t_yes',51);a.x(0,crowd(6,250,1200),.12)
    for i in range(9):a.x(.5+i*.6,rust(.18),.30);a.x(.68+i*.6,stamp(),.55);i%2==0 and a.x(.55+i*.6,voice(.3,150+20*(i%3),60+i),.55)
    for i,(m,d) in enumerate(((65,.5),(70,.75),(70,.25),(74,.5),(72,.5),(77,1.0),(75,.5),(74,.5),(72,.5),(70,1.0))):a.m(.3+sum(x[1] for x in ((65,.5),(70,.75),(70,.25),(74,.5),(72,.5),(77,1.0),(75,.5),(74,.5),(72,.5),(70,1.0))[:i]),horn(m-12,d*.9,.15,1.))
    for i in range(12):a.m(.3+i*.5,horn((34,41)[i%2],.28,.2,.7))
    [a.x(6.2+i,env(bp(N(.05),1400,4800),.001,.008),.16) for i in range(13)]
    for s,m,d in((6.6,33,5.4),(12.2,32,4.6),(17.2,31,3)):a.m(s,strg(m,d,.10));a.m(s,strg(m+7,d,.05))
    for s,m in((7.4,64),(9.0,63),(10.6,60),(13.6,59)):a.m(s,piano(m,2,.15))
    a.x(12.1,rust(.5),.35);a.x(16.82,stamp(),1.5);a.x(18.0,wind(2),.05)
    for m in(34,41,46,50,53):a.m(21.0,horn(m,2.6,.13,.8))
    a.done()
def t_misprint():
    a=T('t_misprint',52);cl=lambda:sum(np.sin(2*np.pi*f*t(.15))*np.exp(-t(.15)*50) for f in(1900,2870,4100,5300))
    [a.x(q,cl(),.12) for q in(.5,.62,.8,1.9,2.0,3.4,4.1,4.18,4.3,4.9,5.0,5.3)];a.x(.5,rust(1.2),.12);a.x(3.0,rust(1.2),.12)
    for i in range(13):a.m(.3+i*.5,pizz((45,45,48,45,50,45,48,52)[i%8],.22+.01*i))
    a.x(6.5,rust(.4),.5);a.x(6.75,env(bp(N(.12),200,1500),.001,.02),.6);a.x(6.6,crowd(4,300,1500)*np.linspace(.3,1,int(4*R)),.16)
    a.x(13.6,sum(np.sin(2*np.pi*f*t(.7))*np.exp(-t(.7)*9) for f in(820,1310,2240)),.16);a.x(13.75,sum(np.sin(2*np.pi*f*t(.4))*np.exp(-t(.4)*14) for f in(830,1330)),.08)
    [a.x(14.1+i*.42,step(),.5) for i in range(4)];[a.x(15.8+rng.random()*4,step(),.28) for i in range(26)];[a.x(q,sum(np.sin(2*np.pi*f*t(.7))*np.exp(-t(.7)*10) for f in(f0,f0*1.6)),.10) for q,f0 in((15.9,790),(16.5,860),(17.1,740),(17.9,820))]
    for s,ns,d in((6.8,(45,57,60,64),2.3),(9.2,(41,57,60,65),2.3),(11.6,(43,55,59,62),2.2),(14.0,(48,55,60,64),2.6),(16.7,(53,57,60,65),1.8),(18.4,(43,59,62,67),1.8)):[a.m(s,strg(m,d,.065)) for m in ns]
    for s,m,d in((9.2,69,.6),(9.8,71,.6),(10.4,72,1.2),(11.6,74,.9),(12.6,71,1.2),(14.0,76,1.2),(15.3,74,.6),(15.9,72,.6),(16.7,77,1.4),(18.4,79,1.6)):a.m(s,horn(m-12,d,.13));a.m(s,flute(m,d,.07))
    for m in(48,55,60,64,67,72):a.m(21.0,strg(m,3.2,.07));a.m(21.0,horn(m-12,2.4,.05))
    a.m(21.0,cym(.10,.8));a.done()
def t_two():
    a=T('t_two',53);[a.x(.4+i*.62,step(),.55) for i in range(10)];[a.x(.4+i*.62+.2,env(bp(N(.25),250,900),.05,.06),.08) for i in range(10)];a.x(8.1,voice(1.1,120,33),.6);a.x(9.9,voice(.9,104,37),.6)
    for i in range(54):a.x(12.1+i*.15,env(bp(N(.14),60,500),.004,.05)*2+env(np.sin(2*np.pi*88*t(.14)),.002,.05),.15);a.x(12.17+i*.15,env(bp(N(.06),1200,4000),.001,.012),.08)
    for s,m,d in((.6,57,1.4),(2.2,60,1.4),(3.8,64,2.4),(7.0,65,1.0),(8.1,64,1.0),(9.2,62,1.0),(10.3,64,1.6)):a.m(s,clar(m,d,.13))
    for s,ns,d in((.4,(45,52),3.2),(3.8,(41,48),3.0),(7.0,(50,57,60),2.4),(9.5,(43,55,59),2.4)):[a.m(s,strg(m,d,.06)) for m in ns]
    b=.5
    for q,m,d in A:
        if q<16:a.m(12+q*b,strg(m,d*b,.06));a.m(12+q*b,horn(m-12,d*b*.9,.12));a.m(12+q*b,clar(m+(3 if m in(67,72) else 4),d*b*.86,.05))
    for i,rt in enumerate((48,45,50,43,48,53,43,48)):a.m(12+i,pizz(rt,.4));a.m(12.5+i,pizz(rt+7,.25))
    for m in(48,55,60,64,67,72,79):a.m(21.0,strg(m,3.2,.06))
    a.m(21.0,horn(60,2.6,.12));a.done()
def t_barge():
    a=T('t_barge',54);n=int(16*R);w_=bp(rng.normal(size=n),180,900);w_/=np.abs(w_).max();a.x(4.3,w_*(.5+.5*np.sin(2*np.pi*.38*np.arange(n)/R)**2)*np.minimum(1,np.arange(n)/R),.13);a.x(0,wind(5),.12)
    for i in range(38):a.x(4.6+i*.40,env(np.sin(2*np.pi*62*t(.2)),.01,.05),.20 if i>4 else .05*i)
    for q in(4.6,13.4):T_=t(1.9);a.x(q,sum(np.sin(2*np.pi*f*T_)*g for f,g in((131,1),(196,.6),(262,.3)))*np.minimum(1,T_/.25)*np.minimum(1,(1.9-T_)/.6),.13)
    for s,m,d in((1.0,69,1.6),(2.7,72,1.2),(5.6,76,1.6),(7.3,74,.8),(8.2,72,1.6),(10.0,69,2.2),(13.6,67,1.2),(14.9,69,1.2),(16.2,72,2.6)):a.m(s,flute(m,d,.11))
    for s,ns,d in((.8,(45,52,60),3.6),(5.2,(41,53,57),3.6),(9.2,(45,52,57),3.6),(13.2,(43,50,59),3.0),(16.2,(48,55,64),3.4)):[a.m(s,strg(m,d,.06)) for m in ns]
    for m in(41,48,57,60,64):a.m(21.0,strg(m,3.4,.07))
    a.m(21.0,piano(72,2.4,.14));a.done()
def t_errata():
    a=T('t_errata',55);[a.x(.3+i*.34,rust(.16),.42) for i in range(13)];a.x(5.0,rust(.5),.3);a.x(7.2,rust(.25),.3);a.x(12.0,sum(np.sin(2*np.pi*f*t(.4))*np.exp(-t(.4)*16) for f in(640,1010,1720)),.35);a.x(12.6,wind(7.4),.10);a.x(15.2,env(np.sin(2*np.pi*120*t(.3)),.002,.05)+env(bp(N(.3),200,1500),.001,.03),.4)
    M=[(0,76),(1,79),(2,84),(3,83),(4,79),(6,77),(7,81),(8,79),(9,76),(10,74),(12,72),(13,76),(14,79),(15,77),(16,76),(18,74),(19,71),(20,72)]
    for q,m in M:a.m(.5+q*.62,bell(m,.13,.8));q>9 and a.m(.5+q*.62,flute(m-12,.6,.06))
    for i,(r_,c) in enumerate(((48,64),(43,62),(53,65),(48,64),(50,65),(43,59),(48,64))):a.m(.5+i*1.86,pizz(r_,.30));a.m(1.12+i*1.86,pizz(c,.16));a.m(1.74+i*1.86,pizz(c+3,.14))
    for s,ns in((14.0,(45,57,60)),(17.2,(41,53,57))):[a.m(s,strg(m,3,.05)) for m in ns]
    for m in(48,60,64,67):a.m(21.0,strg(m,3.2,.06))
    [a.m(21.0+i*.22,bell(m,.14,1.)) for i,m in enumerate((72,76,79,84))];a.done(.8)
def t_farm():
    a=T('t_farm',56);a.x(0,wind(6.4),.20);[a.x(.5+i*.62,env(bp(N(.18),180,1300),.002,.035),.50) for i in range(9)];[a.x(.8+i*1.9,bp(np.sign(np.sin(2*np.pi*np.cumsum(430+120*np.sin(20*t(.22)))/R)),500,1900)*np.hanning(len(t(.22))),.05) for i in range(3)]
    a.x(6.7,rust(.3),.4);a.x(7.0,voice(1.4,98,44),.75);a.x(8.4,env(bp(N(.1),200,1400),.001,.02),.35);T_=t(.8);a.x(11.0,env(bp(N(.8),150,900),.3,.25),.5);a.x(11.8,env(np.sin(2*np.pi*(120-50*t(.3))*t(.3)),.001,.05)+env(bp(N(.3),200,1500),.001,.04),.8)
    [a.x(12.8+i,env(bp(N(.05),1400,4800),.001,.008),.12) for i in range(7)];a.x(13.2,sum(np.sin(2*np.pi*f*t(.3))*np.exp(-t(.3)*22) for f in(1500,2300)),.14)
    for s,m,d in((.8,57,1.4),(2.4,60,1.2),(3.8,59,2.0),(13.0,64,1.4),(14.6,62,1.2),(16.0,60,1.4),(17.6,57,2.4)):a.m(s,clar(m,d,.13))
    for s,m,d in((.6,33,5.4),(6.4,32,5.4),(12.8,33,3.4),(16.4,29,3.6)):a.m(s,strg(m,d,.10));a.m(s,strg(m+12,d,.05))
    for s,m in((13.0,45),(14.6,52),(16.0,41),(17.6,45)):a.m(s,piano(m,2.4,.16))
    for m in(33,45,52,57,60):a.m(21.0,strg(m,3.2,.07))
    a.done()
def t_merger():
    a=T('t_merger',57)
    a.x(.55,env(bp(N(.12),700,3000),.001,.02),.6);a.x(1.0,rust(.4),.35);a.x(1.75,env(bp(N(.3),120,1100),.001,.04),.6);[a.x(3.0+i*.25,step(),.35) for i in range(3)];a.x(4.0,rust(.5),.45)
    a.x(5.4,fire(9.8),.30);[a.x(5.7+i*2.0,rust(.45),.55) for i in range(3)];[a.x(6.9+i*2.0,env(bp(N(.7),200,1800),.05,.2),.5) for i in range(3)];a.x(14.8,fire(5),.55);a.x(21.2,fire(3.7),.55)
    P=[(0,69),(1,68),(2,69),(3,64),(4,65),(5,64),(6,62),(7,64)]
    for r_ in range(2):
        for q,m in P:a.m(.4+(r_*8+q)*.62,pizz(m,.24));a.m(.4+(r_*8+q)*.62,pizz((45,40)[q%2],.28))
    for s,m,d in((11.4,69,1.6),(13.2,67,1.2),(14.6,64,2.2),(17.0,62,1.2),(18.4,60,1.8)):a.m(s,flute(m,d,.10))
    for s,ns,d in((11.2,(45,52,60),3.2),(14.6,(41,48,57),3.2),(17.6,(40,47,56),2.6)):[a.m(s,strg(m,d,.06)) for m in ns]
    for m in(33,45,48,52,57):a.m(21.0,strg(m,2.8,.07))
    a.done()
F=dict(arrest=knock,closed=closed,broke=broke,train=train,loyal=loyal,general=general,wren=wren,paper=paper,record=record,grey=grey,cellar=cellar,t_yes=t_yes,t_misprint=t_misprint,t_two=t_two,t_barge=t_barge,t_errata=t_errata,t_farm=t_farm,t_merger=t_merger)
for n in sys.argv[1:] or F:F[n]()
