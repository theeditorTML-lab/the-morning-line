"""HOME Menu banner: a folded front page, and three seconds of newsroom -> cia/banner.png, cia/banner.wav"""
import numpy as np,cv2,wave,os,sys
import pix as P
from PIL import Image,ImageDraw,ImageFont
Q=P.Q;import city as Y
W,H=256,128;K=6
F=lambda n,s:ImageFont.truetype(f'fnt/{n}.ttf',int(s*K))
w,h=236,112;im=Image.new('RGB',(w*K,h*K),(241,233,213));d=ImageDraw.Draw(im);I=(27,24,21)
s=100
while F('frak',s/K).getlength('The Morning Line')<(w-14)*K:s+=1
d.text((w*K/2,19*K),'The Morning Line',font=F('frak',s/K),fill=I,anchor='mm');d.rectangle([6*K,37*K,(w-6)*K,38*K],fill=I);d.rectangle([6*K,39.4*K,(w-6)*K,39.9*K],fill=I)
# the palace at night, printed in dots, with the only spot of colour
y=np.mgrid[0:1080,0:2700][0].astype(np.float32)/1080;L=np.clip(36+150*y**1.5,0,200)
for fn,bl,g,dy in((Y.f1,1.6,1.1,30),(Y.f2,.5,1.4,0),(Y.folk,2.,1,40)):
    l,a=Y.layer(fn,bl);l=np.roll(l,dy,0);a=np.roll(a,dy,0);L=L*(1-a)+l*g+10*a
pw,ph=w-12,h-46;cw=2700;x0=0;chh=int(cw*ph/pw);y0=158;c=cv2.resize(L[y0:y0+chh],(pw*K,ph*K),interpolation=cv2.INTER_AREA)
yy,xx=np.mgrid[0:ph*K,0:pw*K].astype(np.float32);C=2.5*K;u=(xx+yy)*.7071/C;v=(yy-xx)*.7071/C;dd=np.sqrt((u-np.round(u))**2+(v-np.round(v))**2)*C;l=np.clip(c,0,255)/255;ink=np.clip(.75*C*np.power(1-l,.62)+.5-dd,0,1);t=np.clip(((1-ink*.45)*(.3+.7*l)-.10)/.88,0,1);o=np.array(I,np.float32)+(np.array([246,238,220],np.float32)-np.array(I,np.float32))*t[...,None];im.paste(Image.fromarray(o.astype(np.uint8)),(6*K,42*K))
k=pw*K/cw;fx=6*K+(1354-x0)*k;fy=42*K+(168-y0)*k;n=24;top=[(fx+i*.95*K,max(43.5*K,fy)+1.5*K*np.sin(i*.42)*(i/n)) for i in range(n)];d.polygon(top+[(a,b+11*K) for a,b in top[::-1]],fill=(212,38,28))
a=np.array(im).astype(np.float32);a+=(cv2.GaussianBlur(np.random.default_rng(3).normal(size=a.shape[:2]).astype(np.float32),(0,0),3)*14)[...,None]
yy,xx=np.mgrid[0:h*K,0:w*K].astype(np.float32)/K;a*=(1.04-.10*yy/h)[...,None];
A=np.zeros((H*K,W*K),np.float32);D=np.zeros((H*K,W*K,3),np.float32);ox,oy=(W-w)//2*K,6*K;D[oy:oy+h*K,ox:ox+w*K]=a;A[oy:oy+h*K,ox:ox+w*K]=1
M=cv2.getRotationMatrix2D((W*K/2,H*K/2),2.2,.985);D=cv2.warpAffine(D,M,(W*K,H*K),flags=cv2.INTER_CUBIC);A=cv2.warpAffine(A,M,(W*K,H*K));sh=np.roll(A,(3*K,2*K),(0,1));sh=cv2.GaussianBlur(sh,(0,0),1.6*K)*.55;T=A+(1-A)*sh
p=cv2.resize(np.dstack([D*A[...,None],T*255]),(W,H),interpolation=cv2.INTER_AREA);rgb=p[...,:3]/np.maximum(p[...,3:]/255,1e-3);Image.fromarray(np.clip(np.dstack([rgb,p[...,3]]),0,255).astype(np.uint8),'RGBA').save('../cia/banner.png')
# sound: a few keys, the carriage bell, one low chord
R=22050;N=int(2.9*R);o=np.zeros(N);S=lambda n:np.fromfile(f'../romfs/{n}.pcm','<i2')/32768
def add(x,t,g):
    i=int(t*R);m=min(len(x),N-i);o[i:i+m]+=x[:m]*g
for i,t in enumerate((.05,.17,.27,.41,.50,.63,.72)):add(S('key'),t,.75+.2*(i%2))
add(S('bell'),.86,.5);add(S('stamp'),1.05,.9)
for n_ in(26,38,45,50,53,57):f=440*2**((n_-69)/12);q=np.arange(int(1.8*R))/R;add(sum(np.sin(2*np.pi*f*k_*q)*np.exp(-q*(1.3+.5*k_))/k_**1.2 for k_ in range(1,7))*np.minimum(1,q/.004),1.07,.13)
o*=np.minimum(1,(np.arange(N)[::-1])/(.5*R));o=o/np.abs(o).max()*.75;s_=(np.stack([o,o],1)*32767).astype('<i2');w_=wave.open('../cia/banner.wav','wb');w_.setnchannels(2);w_.setsampwidth(2);w_.setframerate(R);w_.writeframes(s_.tobytes());w_.close()
