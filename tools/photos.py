"""the photographs, developed and screened for newsprint. Taken with shoot/ (Blender); see README"""
import numpy as np,cv2,glob,os
SH=os.environ.get('SHOOT','/home/claude/shoot')
def develop(L,strong=1.):
    """levels, local contrast, a touch of lens and grain"""
    L=L.astype(np.float32);a,b=np.percentile(L,.6),np.percentile(L,99.4);L=np.clip((L-a)/max(20,b-a),0,1);m=float(np.median(L));g=np.clip(np.log(.47)/np.log(np.clip(m,.06,.94)),.45,1.35);L=L**g
    u=(L*255).astype(np.uint8);c=cv2.createCLAHE(1.9*strong,(4,3)).apply(u).astype(np.float32)/255;L=.45*L+.55*c;s=cv2.GaussianBlur(L,(0,0),max(1.2,L.shape[1]/260));L=np.clip(L+.75*(L-s),0,1)
    h,w=L.shape;y,x=np.mgrid[0:h,0:w].astype(np.float32);L*=1.03-.20*(((x/w-.5)*1.5)**2+((y/h-.5)*1.5)**2)**1.2;return np.clip(L,0,1)
def news(L,w,h,cell,ink=.42,sharp=.5):
    """fit to w x h, lay a fine dot screen over the tones, 16 greys with error diffusion"""
    H,W=L.shape;r=w/h
    if W/H>r:n=int(H*r);L=L[:,(W-n)//2:(W-n)//2+n]
    else:n=int(W/r);o=int((H-n)*.42);L=L[o:o+n]
    S=3;a=cv2.resize(L,(w,h),interpolation=cv2.INTER_AREA);a=np.clip(a+sharp*(a-cv2.GaussianBlur(a,(0,0),.9)),0,1);b=cv2.resize(a,(w*S,h*S),interpolation=cv2.INTER_CUBIC);y,x=np.mgrid[0:h*S,0:w*S].astype(np.float32);C=cell*S;u=(x+y)*.7071/C;v=(y-x)*.7071/C;d=np.sqrt((u-np.round(u))**2+(v-np.round(v))**2)*C
    k=np.clip(.74*C*np.power(1-np.clip(b,0,1),.62)+.5-d,0,1);k=cv2.resize(k,(w,h),interpolation=cv2.INTER_AREA);t=a*(1-ink)+(1-k)*ink*(.35+.65*a)+.0;t=np.clip((t-.03)/.93,0,1)
    q=t*15;out=np.zeros((h,w),np.uint8)
    for j in range(h):
        for i in range(w):
            o=q[j,i];n=min(15,max(0,int(o+.5)));out[j,i]=n;e=o-n
            if i+1<w:q[j,i+1]+=e*7/16
            if j+1<h:
                if i:q[j+1,i-1]+=e*3/16
                q[j+1,i]+=e*5/16
                if i+1<w:q[j+1,i+1]+=e/16
    f=out.ravel();return (f[0::2]|(f[1::2]<<4)).tobytes()
def load(d,k):
    p=f'{SH}/{d}/{k}.png';return cv2.imread(p,0) if os.path.exists(p) else None
