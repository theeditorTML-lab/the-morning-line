import numpy as np
R=22050;rng=np.random.default_rng(4)
def save(n,x,pk=.8):
    x=np.asarray(x);x=x/max(1e-6,np.abs(x).max())*pk;(x*32767).astype('<i2').tofile(f'../romfs/{n}.pcm')
def t(d):return np.arange(int(d*R))/R
def env(x,a,tau):
    n=len(x);k=np.arange(n)/R;return x*np.minimum(1,k/a)*np.exp(-k/tau)
def bp(x,lo,hi):
    f=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/R);f*=(1/(1+(lo/np.maximum(q,1))**4))*(1/(1+(q/hi)**4));return np.fft.irfft(f,len(x))
N=lambda d:rng.normal(size=int(d*R))
def at(L,*p):
    o=np.zeros(int(L*R))
    for s,x in p:
        i=int(s*R);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n]
    return o
save('key',env(bp(N(.07),900,5000),.001,.012)+.5*env(np.sin(2*np.pi*190*t(.07)),.001,.015),.5)
save('snap',at(.16,(0,env(bp(N(.1),600,3500),.001,.018)),(.035,.7*env(bp(N(.1),1500,6000),.001,.02))),.6)
save('stamp',at(.3,(0,env(np.sin(2*np.pi*(70-60*t(.28))*t(.28)),.002,.07)*1.4),(0,env(bp(N(.2),150,1200),.001,.03))),.85)
save('wire',at(.6,*[(i*.055,env(np.sin(2*np.pi*(1150 if i%3 else 860)*t(.04)),.002,.014)+.25*env(bp(N(.04),2000,6000),.001,.006)) for i in range(9)]),.35)
save('bell',env(sum(a*np.sin(2*np.pi*f*t(1.2)) for f,a in((1760,1),(3530,.5),(5290,.25),(880,.2))),.001,.3),.4)
save('press',at(1.7,*[(i*.15,env(bp(N(.14),60,500),.004,.05)*2+env(np.sin(2*np.pi*88*t(.14)),.002,.05)) for i in range(10)],*[(.07+i*.15,.6*env(bp(N(.06),1200,4000),.001,.012)) for i in range(10)]),.8)
save('lever',env(bp(N(.06),700,2600),.001,.012)+.6*env(np.sin(2*np.pi*310*t(.06)),.001,.01),.5)
save('paper',env(bp(N(.22),1500,7000)*(1+.7*np.sin(2*np.pi*23*t(.22))),.03,.06),.4)
# crowd murmur, seamless
d=6;x=bp(N(d),180,900);m=np.ones(len(x));k=np.arange(len(x))/R
for f,a in((1/3,.3),(5/6,.2),(4/3,.15)):m+=a*np.sin(2*np.pi*f*k+rng.random()*6)
save('crowd',x*m,.55)
hz=lambda n:440*2**((n-69)/12)
def piano(n,d,v):
    f=hz(n);T=t(d+1.6);o=sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*T)*np.exp(-T*(1.1+.55*k))/k**1.25 for k in range(1,8) if f*k<9000);rel=np.minimum(1,np.maximum(0,(d+1.6-T)/.5));return v*o*np.minimum(1,T/.004)*rel
def reed(n,d,v):
    f=hz(n);T=t(d+.25);o=sum(np.sin(2*np.pi*f*k*T+.012*k*np.sin(2*np.pi*5.1*T))*a for k,a in((1,1),(2,.55),(3,.42),(4,.2),(5,.16),(6,.07)));e=np.minimum(1,T/.09)*np.minimum(1,np.maximum(0,(d+.25-T)/.25));return v*o*e
def bass(n,d,v):
    f=hz(n);T=t(d+.3);return v*(np.sin(2*np.pi*f*T)+.4*np.sin(4*np.pi*f*T)*np.exp(-T*4))*np.exp(-T*2.1)*np.minimum(1,T/.006)
def mix(n,beats,spb,ev,pk):
    L=int(beats*spb*R);o=np.zeros(L)
    for b,x in ev:
        i=int(b*spb*R);idx=(i+np.arange(len(x)))%L;np.add.at(o,idx,x)
    dl=int(.29*R);o=o+.22*np.roll(o,dl)+.1*np.roll(o,2*dl);save(n,o,pk)
# the desk: a slow, slightly crooked waltz in D minor, 24 bars
ch=[(38,[57,62,65]),(38,[57,62,65]),(43,[58,62,67]),(38,[57,62,65]),(34,[58,62,65]),(41,[57,60,65]),(33,[57,61,64]),(38,[57,62,65]),(43,[58,62,67]),(36,[58,60,64]),(41,[57,60,65]),(34,[58,62,65]),(40,[58,62,67]),(33,[57,61,64]),(38,[57,62,65]),(38,[57,62,65])]
me=[(0,74,2),(2,77,1),(3,76,1.5),(4.5,74,1.5),(6,70,2),(8,72,1),(9,69,3),(12,70,2),(14,74,1),(15,72,1.5),(16.5,69,1.5),(18,73,2),(20,76,1),(21,74,3),(24,79,2),(26,77,1),(27,76,1.5),(28.5,72,1.5),(30,77,2),(32,76,1),(33,74,3),(36,70,1),(37,74,1),(38,79,1),(39,76,2),(41,73,1),(42,74,5)]
s=60/92;ev=[]
for i,(b,c) in enumerate(ch):
    ev.append((i*3,bass(b,s*1.6,.5)))
    for q in(1,2):
        for n in c: ev.append((i*3+q+.03*(n%3),piano(n,.35,.085)))
for b,n,d in me: ev.append((b,piano(n,d*s,.27)))
for b,n,d in me:
    if b>=24: ev.append((b,reed(n-12,d*s*.92,.045)))
mix('desk',48,s,ev,.62)
# the night: low, sparse, for letters after dark and the last week
s=60/58;ev=[]
for i,(b,c) in enumerate([(38,(50,57)),(34,(50,53)),(43,(50,55)),(33,(49,52)),(38,(50,57)),(41,(53,57)),(40,(52,55)),(33,(49,57))]):
    for n in c: ev.append((i*4,reed(n,s*3.9,.05)))
    ev.append((i*4,bass(b,s*3,.55)));ev.append((i*4+2.5,bass(b,s,.22)))
for b,n,d in[(1,74,1),(2,69,2),(5,70,1),(6,65,2),(9,67,1),(10,70,1),(11,74,1),(13,73,3),(17,74,1),(18,77,1.5),(19.5,76,.5),(21,72,2),(24.5,71,.5),(25,67,2),(28,69,1),(29,73,1),(30,64,2)]: ev.append((b,piano(n,d*s,.3)))
mix('night',32,s,ev,.6)
