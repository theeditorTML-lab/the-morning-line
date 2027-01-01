/* small software renderer: both screens are 16-bit surfaces, so the same code runs on the console and in the PC test */
#include "gfx.h"
extern const char*tr(const char*s);/* interface text in the chosen language */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static Surf*T;static int cx0,cy0,cx1,cy1,ox;float g_eye;
typedef struct{uint16_t c;int8_t a;uint8_t w,h;int8_t x,y,pad;uint32_t o;}Gl;typedef struct{uint16_t h,n;uint32_t sz;Gl*g;uint8_t*d;int16_t ix[128];}Font;static Font F[F_N];
typedef struct{char n[20];uint16_t w,h;uint32_t o,sz;}Ent;static Ent*E;static uint32_t nE;static FILE*fa;
#define NC 40
#define NPX 56
typedef struct{char n[20];uint16_t w,h;uint32_t o,t;}Pent;static Pent*PE;static uint32_t nP;static FILE*fp;static struct{int e;uint16_t*d;uint32_t use;}PC[NPX];
static struct{int e;uint8_t*d;uint32_t use;}C[NC];static uint32_t tick;static uint16_t LUT[16];
static uint16_t mix(uint16_t a,uint16_t b,int t){/* t 0..15 */t=t*32/15;uint32_t x=(a|(uint32_t)a<<16)&0x07E0F81F,y=(b|(uint32_t)b<<16)&0x07E0F81F;x=(x+(((y-x)*t)>>5))&0x07E0F81F;return x|x>>16;}
bool gfx_load(void){FILE*f=fopen(ROM"fonts.bin","rb");if(!f)return false;uint32_t n=0,sz;fread(&n,4,1,f);for(uint32_t i=0;i<n&&i<F_N;i++){fread(&sz,4,1,f);uint8_t*b=malloc(sz);if(!b||fread(b,1,sz,f)!=sz){fclose(f);return false;}memcpy(&F[i],b,8);F[i].g=(Gl*)(b+8);F[i].d=b+8+F[i].n*sizeof(Gl);for(int k=0;k<128;k++)F[i].ix[k]=-1;for(int k=0;k<F[i].n;k++)if(F[i].g[k].c<128)F[i].ix[F[i].g[k].c]=k;}fclose(f);
 fa=fopen(ROM"art.bin","rb");if(!fa)return false;fread(&nE,4,1,fa);E=malloc(nE*sizeof(Ent));if(!E||fread(E,sizeof(Ent),nE,fa)!=nE)return false;for(int i=0;i<NC;i++)C[i].e=-1;for(int i=0;i<16;i++)LUT[i]=mix(INK,PAPER,i);
 fp=fopen(ROM"pix.bin","rb");if(!fp)return false;fread(&nP,4,1,fp);PE=malloc(nP*sizeof(Pent));if(!PE||fread(PE,sizeof(Pent),nP,fp)!=nP)return false;for(int i=0;i<NPX;i++)PC[i].e=-1;return true;}
void tgt(Surf*s){T=s;ox=0;noclip();}
void noclip(void){cx0=cy0=0;cx1=T->w;cy1=T->h;}
void clip(int x,int y,int w,int h){x+=ox;cx0=x<0?0:x;cy0=y<0?0:y;cx1=x+w>T->w?T->w:x+w;cy1=y+h>T->h?T->h:y+h;}
void depth(float px){ox=(int)lroundf(px*g_eye);}
void rect(int x,int y,int w,int h,uint16_t c){x+=ox;int x1=x+w,y1=y+h;if(x<cx0)x=cx0;if(y<cy0)y=cy0;if(x1>cx1)x1=cx1;if(y1>cy1)y1=cy1;for(;y<y1;y++){uint16_t*p=T->p+y*T->w+x;for(int i=x;i<x1;i++)*p++=c;}}
void box(int x,int y,int w,int h,uint16_t c){rect(x,y,w,1,c);rect(x,y+h-1,w,1,c);rect(x,y,1,h,c);rect(x+w-1,y,1,h,c);}
void shade(int x,int y,int w,int h){x+=ox;int x1=x+w,y1=y+h;if(x<cx0)x=cx0;if(y<cy0)y=cy0;if(x1>cx1)x1=cx1;if(y1>cy1)y1=cy1;for(;y<y1;y++){uint16_t*p=T->p+y*T->w+x;for(int i=x;i<x1;i++,p++)*p=(*p>>1)&0x7BEF;}}
static void px(int x,int y,uint16_t c){x+=ox;if(x>=cx0&&x<cx1&&y>=cy0&&y<cy1)T->p[y*T->w+x]=c;}
void line(int x0,int y0,int x1,int y1,uint16_t c){int dx=abs(x1-x0),dy=-abs(y1-y0),sx=x0<x1?1:-1,sy=y0<y1?1:-1,e=dx+dy;for(;;){px(x0,y0,c);if(x0==x1&&y0==y1)break;int e2=2*e;if(e2>=dy){e+=dy;x0+=sx;}if(e2<=dx){e+=dx;y0+=sy;}}}
void disc(int x,int y,int r,uint16_t c){for(int j=-r;j<=r;j++){int w=(int)sqrtf(r*r-j*j+.5f);rect(x-w,y+j,2*w+1,1,c);}}
void tri(int x0,int y0,int x1,int y1,int x2,int y2,uint16_t c){int a=y0<y1?y0:y1;if(y2<a)a=y2;int b=y0>y1?y0:y1;if(y2>b)b=y2;int X[3]={x0,x1,x2},Y[3]={y0,y1,y2};for(int y=a;y<=b;y++){int l=9999,r=-9999;for(int i=0;i<3;i++){int j=(i+1)%3,ya=Y[i],yb=Y[j];if((y<ya&&y<yb)||(y>ya&&y>yb))continue;int x=ya==yb?X[i]:X[i]+(X[j]-X[i])*(y-ya)/(yb-ya);if(x<l)l=x;if(x>r)r=x;if(ya==yb){if(X[j]<l)l=X[j];if(X[j]>r)r=X[j];}}if(r>=l)rect(l,y,r-l+1,1,c);}}
static const char*dec(const char*s,int*c){const uint8_t*p=(const uint8_t*)s;if(p[0]<0x80){*c=p[0];return s+1;}if((p[0]&0xE0)==0xC0&&p[1]){*c=(p[0]&31)<<6|(p[1]&63);return s+2;}if((p[0]&0xF0)==0xE0&&p[1]&&p[2]){*c=(p[0]&15)<<12|(p[1]&63)<<6|(p[2]&63);return s+3;}*c='?';return s+1;}
static const Gl*gl(const Font*f,int c){int i=-1;if(c<128)i=f->ix[c];else for(int a=0,b=f->n-1;a<=b;){int m=(a+b)/2;if(f->g[m].c==c){i=m;break;}if(f->g[m].c<c)a=m+1;else b=m-1;}if(i<0)i=f->ix['?'];return&f->g[i];}
static int twn(int f,const char*s,const char*e){int w=0,c;while(*s&&s<e){s=dec(s,&c);w+=gl(&F[f],c)->a;}return w;}
int tw(int f,const char*s){s=tr(s);return twn(f,s,s+strlen(s));}
static int txn(int f,int x,int y,uint16_t col,const char*s,const char*e){const Font*o=&F[f];int c,x0=x;x+=ox;while(*s&&s<e){s=dec(s,&c);const Gl*g=gl(o,c);int gx=x+g->x,gy=y+g->y;const uint8_t*d=o->d+g->o;for(int j=0;j<g->h;j++){int yy=gy+j;if(yy<cy0||yy>=cy1)continue;uint16_t*p=T->p+yy*T->w+gx;int n=j*g->w;for(int i=0;i<g->w;i++,n++,p++){int a=n&1?d[n>>1]>>4:d[n>>1]&15;if(a&&gx+i>=cx0&&gx+i<cx1)*p=a==15?col:mix(*p,col,a);}}x+=g->a;}return x-ox-x0;}
int txt(int f,int x,int y,uint16_t c,const char*s){s=tr(s);return txn(f,x,y,c,s,s+strlen(s));}
int txtc(int f,int x,int y,int w,uint16_t c,const char*s){return txt(f,x+(w-tw(f,s))/2,y,c,s);}
int txtr(int f,int xr,int y,uint16_t c,const char*s){return txt(f,xr-tw(f,s),y,c,s);}
int wrap(int f,int x,int y,int w,int lh,int maxl,int al,uint16_t c,const char*s,bool draw){int n=0;s=tr(s);while(*s){while(*s==' ')s++;if(!*s)break;const char*b=s,*e=s,*p=s;while(*p&&*p!='\n'){const char*q=p;while(*q==' ')q++;while(*q&&*q!=' '&&*q!='\n')q++;if(twn(f,b,q)>w&&e!=b)break;e=p=q;}if(e==b){e=p;}
  bool last=n==maxl-1;const char*nx=e;while(*nx==' ')nx++;if(draw){int W=twn(f,b,e);int xx=al?x+(w-W)/2:x;if(last&&*nx){char t[160];int m=e-b;if(m>150)m=150;memcpy(t,b,m);t[m]=0;while(m>0&&tw(f,t)+tw(f,"…")>w){do m--;while(m>0&&(t[m]&0xC0)==0x80);t[m]=0;}while(m>0&&(t[m-1]==' '||t[m-1]==','))t[--m]=0;strcat(t,"…");txt(f,al?x+(w-tw(f,t))/2:x,y+n*lh,c,t);}else txn(f,xx,y+n*lh,c,b,e);}
  n++;s=nx;if(*s=='\n')s++;if(n>=maxl)return *s?maxl+(draw?0:1):n;}return n;}
static int find(const char*pre,const char*name){char k[24];snprintf(k,24,"%s%s",pre,name);k[19]=0;for(int i=0;i<NC;i++)if(C[i].e>=0&&!strncmp(E[C[i].e].n,k,20))return C[i].e;for(uint32_t i=0;i<nE;i++)if(!strncmp(E[i].n,k,20))return i;return -1;}
bool artsz(const char*pre,const char*name,int*w,int*h){int e=find(pre,name);if(e<0)return false;*w=E[e].w;*h=E[e].h;return true;}
bool art(const char*pre,const char*name,int x,int y){int e=find(pre,name);if(e<0)return false;int s=-1,old=0;for(int i=0;i<NC;i++){if(C[i].e==e){s=i;break;}if(C[i].use<C[old].use)old=i;}
 if(s<0){s=old;free(C[s].d);C[s].e=-1;C[s].d=malloc(E[e].sz);if(!C[s].d)return false;fseek(fa,E[e].o,SEEK_SET);if(fread(C[s].d,1,E[e].sz,fa)!=E[e].sz)return false;C[s].e=e;}C[s].use=++tick;
 const uint8_t*d=C[s].d;int w=E[e].w,h=E[e].h;x+=ox;int a=x<cx0?cx0-x:0,b=x+w>cx1?cx1-x:w;for(int j=0;j<h;j++){int yy=y+j;if(yy<cy0||yy>=cy1)continue;uint16_t*p=T->p+yy*T->w+x+a;const uint8_t*q=d+j*w/2;for(int i=a;i<b;i++)*p++=LUT[i&1?q[i>>1]>>4:q[i>>1]&15];}return true;}
void blit(const Surf*s,int sx,int sy,int w,int h,int x,int y){x+=ox;if(sx<0){x-=sx;w+=sx;sx=0;}if(sy<0){y-=sy;h+=sy;sy=0;}if(sx+w>s->w)w=s->w-sx;if(sy+h>s->h)h=s->h-sy;if(x<cx0){sx+=cx0-x;w-=cx0-x;x=cx0;}if(y<cy0){sy+=cy0-y;h-=cy0-y;y=cy0;}if(x+w>cx1)w=cx1-x;if(y+h>cy1)h=cy1-y;if(w<=0)return;for(int j=0;j<h;j++)memcpy(T->p+(y+j)*T->w+x,s->p+(sy+j)*s->w+sx,w*2);}
/* smooth reduction to any smaller size */
void half(const Surf*s,Surf*d){for(int y=0;y<d->h;y++){int y0=y*s->h/d->h,y1=(y+1)*s->h/d->h;if(y1<=y0)y1=y0+1;for(int x=0;x<d->w;x++){int x0=x*s->w/d->w,x1=(x+1)*s->w/d->w;if(x1<=x0)x1=x0+1;uint32_t r=0,g=0,b=0,n=0;for(int j=y0;j<y1;j++)for(int i=x0;i<x1;i++){uint16_t c=s->p[j*s->w+i];r+=c>>11;g+=c>>5&63;b+=c&31;n++;}d->p[y*d->w+x]=(r/n)<<11|(g/n)<<5|b/n;}}}
/* where the ink of a font really is, inside its line box: top of capitals, baseline, bottom of g and y */
void inkOf(int f,int*top,int*base,int*low){const Gl*h=gl(&F[f],'H'),*y=gl(&F[f],'g');*top=h->y;*base=h->y+h->h;*low=y->y+y->h;if(*low<*base)*low=*base;}
/* a drawing used as a rubber stamp: its dark parts are printed in one colour on whatever is below */
bool stampArt(const char*name,int x,int y,uint16_t col){int e=find("s_",name);if(e<0)return false;int w=E[e].w,h=E[e].h;uint8_t*b=malloc(E[e].sz);if(!b)return false;fseek(fa,E[e].o,SEEK_SET);if(fread(b,1,E[e].sz,fa)!=E[e].sz){free(b);return false;}x+=ox;for(int j=0;j<h;j++)for(int i=0;i<w;i++){int n=j*w+i,a=15-(n&1?b[n>>1]>>4:b[n>>1]&15),X=x+i,Y=y+j;if(a&&X>=cx0&&X<cx1&&Y>=cy0&&Y<cy1){uint16_t*p=&T->p[Y*T->w+X];*p=mix(*p,col,a);}}free(b);return true;}

/* colour pictures: 16-bit pixels, some followed by 4 bits of opacity each. upto: only the first columns (a signature being written) */
static int pfind(const char*pre,const char*name){char k[24];snprintf(k,24,"%s%s",pre,name);k[19]=0;for(int i=0;i<NPX;i++)if(PC[i].e>=0&&!strcmp(PE[PC[i].e].n,k))return PC[i].e;for(uint32_t i=0;i<nP;i++)if(!strcmp(PE[i].n,k))return i;return -1;}
static uint16_t*pload(int e){int s=-1,old=0;for(int i=0;i<NPX;i++){if(PC[i].e==e){s=i;break;}if(PC[i].use<PC[old].use)old=i;}if(s<0){s=old;free(PC[s].d);PC[s].e=-1;size_t n=PE[e].w*PE[e].h,z=n*2+(PE[e].t?(n+1)/2:0);PC[s].d=malloc(z);if(!PC[s].d)return 0;fseek(fp,PE[e].o,SEEK_SET);if(fread(PC[s].d,1,z,fp)!=z)return 0;PC[s].e=e;}PC[s].use=++tick;return PC[s].d;}
bool pixsz(const char*pre,const char*name,int*w,int*h){int e=pfind(pre,name);if(e<0)return false;*w=PE[e].w;*h=PE[e].h;return true;}
bool pixw(const char*pre,const char*name,int x,int y,int upto){int e=pfind(pre,name);if(e<0)return false;const uint16_t*d=pload(e);if(!d)return false;int w=PE[e].w,h=PE[e].h;const uint8_t*al=PE[e].t?(const uint8_t*)(d+w*h):0;x+=ox;int a=x<cx0?cx0-x:0,b=w<upto?w:upto;if(x+b>cx1)b=cx1-x;if(b<=a)return true;for(int j=0;j<h;j++){int yy=y+j;if(yy<cy0||yy>=cy1)continue;uint16_t*p=T->p+yy*T->w+x+a;const uint16_t*q=d+j*w+a;if(!al){memcpy(p,q,(b-a)*2);continue;}for(int i=a,n=j*w+a;i<b;i++,n++,p++,q++){/* eight at a time where there is nothing, or nothing to mix */if(!(n&1)&&i+8<=b&&!((uintptr_t)(al+(n>>1))&3)){uint32_t v=*(const uint32_t*)(const void*)(al+(n>>1));if(!v){i+=7;n+=7;p+=7;q+=7;continue;}if(v==0xffffffffu){memcpy(p,q,16);i+=7;n+=7;p+=7;q+=7;continue;}}int t=n&1?al[n>>1]>>4:al[n>>1]&15;if(t==15)*p=*q;else if(t)*p=mix(*p,*q,t);}}return true;}
void pixlut(const char*pre,const char*name,int x,int y,const uint16_t*lut){int e=pfind(pre,name);if(e<0)return;const uint16_t*d=pload(e);if(!d)return;int W=PE[e].w,h=PE[e].h;const uint8_t*al=PE[e].t?(const uint8_t*)(d+W*h):0;x+=ox;int a=x<cx0?cx0-x:0,b=x+W>cx1?cx1-x:W;for(int j=0;j<h;j++){int yy=y+j;if(yy<cy0||yy>=cy1)continue;uint16_t*p=T->p+yy*T->w+x+a;for(int i=a;i<b;i++,p++){int n=j*W+i,k=15;if(al){k=n&1?al[n>>1]>>4:al[n>>1]&15;if(!k)continue;}uint16_t c=d[n];int v=((c>>11)*605+(c>>5&63)*600+(c&31)*235)>>8;v=8+v*218/255+((i*7919+yy*104729)>>3&7)-3;uint16_t q=lut[v<0?0:v>239?239:v];*p=k==15?q:mix(*p,q,k);}}}
void pixs(const char*pre,const char*name,int sx,int w,int x,int y,int lr,int lg,int lb,bool flip){int e=pfind(pre,name);if(e<0)return;const uint16_t*d=pload(e);if(!d)return;int W=PE[e].w,h=PE[e].h;const uint8_t*al=PE[e].t?(const uint8_t*)(d+W*h):0;x+=ox;int a=x<cx0?cx0-x:0,b=x+w>cx1?cx1-x:w;if(b<=a)return;for(int j=0;j<h;j++){int yy=y+j;if(yy<cy0||yy>=cy1)continue;uint16_t*p=T->p+yy*T->w+x+a;for(int i=a;i<b;i++,p++){int n=j*W+sx+(flip?w-1-i:i),k=15;if(al){if(!flip&&!(n&1)&&i+8<=b&&!((uintptr_t)(al+(n>>1))&3)&&!*(const uint32_t*)(const void*)(al+(n>>1))){i+=7;p+=7;continue;}k=n&1?al[n>>1]>>4:al[n>>1]&15;if(!k)continue;}uint16_t c=d[n];c=(uint16_t)(((c>>11)*lr>>5)<<11|((c>>5&63)*lg>>5)<<5|((c&31)*lb>>5));*p=k==15?c:mix(*p,c,k);}}}
bool pix(const char*pre,const char*name,int x,int y){return pixw(pre,name,x,y,9999);}
void pixwarm(const char*pre,const char*name){int e=pfind(pre,name);if(e>=0)pload(e);}
/* one row of a picture at a given brightness, 0 to 32 */
void rowlit(const uint16_t*s,int w,int x,int y,int l){x+=ox;int a=x<cx0?cx0-x:0,b=x+w>cx1?cx1-x:w;if(y<cy0||y>=cy1)return;uint16_t*p=T->p+y*T->w+x+a;s+=a;if(l>31){if(b>a)memcpy(p,s,(b-a)*2);return;}for(int i=a;i<b;i++,s++)*p++=((*s&0xF81Fu)*l>>5&0xF81F)|((*s&0x07E0u)*l>>5&0x07E0);}
uint16_t lit(uint16_t c,int l){return ((c&0xF81Fu)*l>>5&0xF81F)|((c&0x07E0u)*l>>5&0x07E0);}
/* part of an opaque picture, at a given brightness */
bool pixr(const char*pre,const char*name,int sx,int sy,int w,int h,int x,int y,int l){int e=pfind(pre,name);if(e<0)return false;const uint16_t*d=pload(e);if(!d)return false;int W=PE[e].w,H=PE[e].h;sx%=w<W?W-w+1:W;sy%=h<H?H-h+1:H;for(int j=0;j<h;j++){int r=(sy+j)%H;for(int i=0;i<w;){int c=(sx+i)%W,n=W-c<w-i?W-c:w-i;rowlit(d+r*W+c,n,x+i,y+j,l);i+=n;}}return true;}
void dim(int x,int y,int w,int h,int l){x+=ox;int x1=x+w,y1=y+h;if(x<cx0)x=cx0;if(y<cy0)y=cy0;if(x1>cx1)x1=cx1;if(y1>cy1)y1=cy1;for(;y<y1;y++){uint16_t*p=T->p+y*T->w+x;for(int i=x;i<x1;i++,p++)*p=((*p&0xF81Fu)*l>>5&0xF81F)|((*p&0x07E0u)*l>>5&0x07E0);}}
/* soft shadow to the right of and below something lying on the desk */
void soft(int x,int y,int w,int h,int n){for(int i=0;i<n;i++){int l=13+i*18/n;dim(x+w+i,y+2+i,1,h-1,l);dim(x+2+i,y+h+i,w-1,1,l);}}
/* adds light: a searchlight, a glow */
void glow(int x,int y,int w,int a){x+=ox;int x1=x+w;if(x<cx0)x=cx0;if(x1>cx1)x1=cx1;if(y<cy0||y>=cy1)return;uint16_t*p=T->p+y*T->w+x;for(int i=x;i<x1;i++,p++){int r=(*p>>11)+a,g=(*p>>5&63)+a*2,b=(*p&31)+a*7/8;*p=(r>31?31:r)<<11|(g>63?63:g)<<5|(b>31?31:b);}}
uint16_t blend(uint16_t a,uint16_t b,int t){return mix(a,b,t);}
bool film_burn;/* what is over 239 is on fire, and has no grain */
void film(const uint8_t*src,int x0,int z,int cx,int cy,int dy,const uint16_t*lut,uint32_t seed){static uint8_t vx[320],vy[240];static int8_t gr[4096];static uint16_t col[320];if(!vx[0]){for(int i=0;i<320;i++){float q=fabsf(i-159.5f)/160;vx[i]=1+(int)(74*q*q*q*q);}for(int i=0;i<240;i++){float q=fabsf(i-119.5f)/120;vy[i]=(int)(62*q*q*q*q);}uint32_t r=7;for(int i=0;i<4096;i++){r=r*1664525u+1013904223u;gr[i]=(int8_t)((int)(r>>24)%23-11);}}
 int inv=65536/z;for(int i=0;i<320;i++){int s=cx+(((i-cx)*inv)>>8);col[i]=s<0?0:s>319?319:s;}x0+=ox;int a=x0<0?-x0:0,b=x0+320>T->w?T->w-x0:320;
 for(int y=0;y<240;y++){int s=cy+(((y-cy)*inv)>>8)-dy;uint16_t*p=T->p+y*T->w+x0+a;if(s<0||s>239){memset(p,0,(b-a)*2);continue;}const uint8_t*q=src+s*320;seed=seed*1664525u+1013904223u;int g=seed>>21,v=vy[y];for(int i=a;i<b;i++){int c=q[col[i]];if(c<240||!film_burn)c+=gr[(g+i*3)&4095]-vx[i]-v;*p++=lut[c<0?0:c>255?255:c];}}}

/* a sheet of paper turning in the air, with its shadow s1 pixels down and right. st 2: pairs of pixels, while it moves fast */
typedef struct{int32_t u,v,dc,ds;}Sp;
static void span(int32_t p,int32_t d,int32_t top,int*a,int*b){/* 0<=p+d*x<top */if(d>-16&&d<16){if(p<0||p>=top)*b=*a;return;}int lo,hi;if(d>0){lo=p>=0?0:(int)((-(int64_t)p+d-1)/d);hi=p>=top?0:(int)(((int64_t)top-p+d-1)/d);}else{lo=p<top?0:(int)(((int64_t)p-top)/-d)+1;hi=p<0?0:(int)((int64_t)p/-d)+1;}if(lo>*a)*a=lo;if(hi<*b)*b=hi;if(*b<*a)*b=*a;}
void spin(const Surf*s,int cx,int cy,float a,float z,int s1,int st){if(z<.02f)return;cx+=ox;float c=__builtin_cosf(a)/z,n=__builtin_sinf(a)/z;int32_t dc=(int32_t)(c*65536),ds=(int32_t)(n*65536);int W=cx1-cx0;
 for(int y=cy0;y<cy1;y+=st){int X[2][2];int32_t u=0,v=0;for(int k=0;k<2;k++){int yy=y-cy-(k?s1:0),xx=cx0-cx-(k?s1:0);int32_t p=(s->w<<15)+xx*dc+yy*ds,q=(s->h<<15)-xx*ds+yy*dc;X[k][0]=0;X[k][1]=W;span(p,dc,s->w<<16,&X[k][0],&X[k][1]);span(q,-ds,s->h<<16,&X[k][0],&X[k][1]);if(!k){u=p;v=q;}}
  int A=X[0][0],B=X[0][1],m=st==2&&y+1<cy1?2:1;for(int j=0;j<m;j++){uint16_t*o=T->p+(y+j)*T->w+cx0;for(int x=X[1][0];x<X[1][1];x++){if(A<B&&x>=A&&x<B){x=B-1;continue;}o[x]=((o[x]&0xF81Fu)*18>>5&0xF81F)|((o[x]&0x07E0u)*18>>5&0x07E0);}}
  if(A>=B)continue;uint16_t*o=T->p+y*T->w+cx0+A;u+=A*dc;v-=A*ds;int w=s->w,x=A;if(m==1)for(;x<B;x++,u+=dc,v-=ds)*o++=s->p[(v>>16)*w+(u>>16)];else{for(;x+1<B;x+=2,u+=2*dc,v-=2*ds){uint16_t p=s->p[(v>>16)*w+(u>>16)];o[0]=o[1]=o[T->w]=o[T->w+1]=p;o+=2;}if(x<B)o[0]=o[T->w]=s->p[(v>>16)*w+(u>>16)];}}}

/* ---- the old film ---- */
static uint32_t frnd(uint32_t*s){*s^=*s<<13;*s^=*s>>17;*s^=*s<<5;return *s;}
__attribute__((optimize("O3"))) void oldfilm(int x0,int y0,int w,int h,float t,float ex){
 static uint8_t lum[880];static int8_t gr[8192],vx[400],vy[240];static uint16_t tab[768],*const out=tab+128;static bool ready;static float was;
 if(!ready){ready=true;uint32_t s=0x9e3779b9u;
  int last=0;for(int i=0;i<8192;i++){int a=(int)(frnd(&s)%19)+(int)(frnd(&s)%19)-18;last=(a*2+last)/3;gr[i]=(int8_t)last;}
  for(int i=0;i<400;i++){float d=fabsf(i-200)/200.f;vx[i]=(int8_t)(-46*d*d*d);}for(int i=0;i<240;i++){float d=fabsf(i-108)/108.f;d=d>1?1:d;vy[i]=(int8_t)(-40*d*d*d);}
  /* a breath of warmth, as an old print has */
  for(int k=-128;k<640;k++){int i=k-128;i=i<0?0:i>255?255:i;int r=i+3>255?255:i+3,g=i,b=i-8<0?0:i-8;out[k]=(uint16_t)(r>>3<<11|g>>2<<5|b>>3);}}
 if(was!=ex){was=ex;for(int i=0;i<880;i++){float v=i/876.f*ex;v=v/(1+v*v*v*.22f);v=v>1?1:v;v=v*v*(3-2*v)*.75f+v*.25f;lum[i]=(uint8_t)(15+v*224);}}
 int fr=(int)(t*16);uint32_t s=(uint32_t)fr*2654435761u+77;for(int i=0;i<4;i++)frnd(&s);
 int fl=(int)(frnd(&s)%9)-4+(frnd(&s)%23==0?10:0),jy=frnd(&s)%9==0?1:0;
 #define LU(c) (((c)>>11)*2+((c)>>5&63)*2+((c)&31))
 if(x0<0)x0=0;if(x0+w>T->w)w=T->w-x0;if(y0+h>T->h-2)h=T->h-2-y0;w&=~1;
 /* the light of a row is worked out once and used for two; nothing is worked out behind the curtain, which is never thinner than this */
 static uint16_t rw[2][404];int cur=0;{const uint16_t*a=T->p+(y0+jy)*T->w+x0;for(int i=0;i<w;i++)rw[0][i]=(uint16_t)LU(a[i]);rw[0][w]=rw[0][w-1];}
 static int16_t vg[400];for(int i=0;i<w;i++)vg[i]=(int16_t)(vx[x0+i]+128);
 for(int y=y0;y<y0+h;y++){uint16_t*p=T->p+y*T->w+x0;const uint16_t*b=T->p+(y+jy+1)*T->w+x0;const int8_t*g=gr+(frnd(&s)&4095);const uint16_t*r0=rw[cur];uint16_t*r1=rw[cur^=1];const uint16_t*o=out+vy[y]+fl;const int16_t*v=vg;const uint16_t*en=p+w;unsigned l0=r0[0];
  while(p<en){unsigned c=*b++,l2=LU(c),l1=*++r0;*r1++=(uint16_t)l2;*p++=o[lum[l0*2+l1+l2]+*g++ +*v++];l0=l1;}
  *r1=r1[-1];}
 #undef LU
 /* scratches that stay for a while, and dust that is there for one picture */
 for(int k=0;k<3;k++){uint32_t q=(uint32_t)(fr/(k==0?40:9)+k*7)*2246822519u+k*991u+5;for(int i=0;i<4;i++)frnd(&q);if(q%5>1)continue;int x=x0+30+(int)(frnd(&q)%(uint32_t)(w-60))+(int)(s>>(k*3)&1);bool lt=q&64;int a=y0+(q>>8&63),b=y0+h-(q>>15&63);for(int y=a;y<b;y++){uint32_t z=(uint32_t)(y/7*2654435761u)^(uint32_t)fr*40503u;if((z>>9&7)<2)continue;uint16_t*p=T->p+y*T->w+x;*p=mix(*p,lt?0xffde:0x1082,lt?6:7);}}
 int n=frnd(&s)%4;for(int k=0;k<n;k++){int x=x0+24+(int)(frnd(&s)%(uint32_t)(w-50)),y=y0+4+(int)(frnd(&s)%(uint32_t)(h-16));uint16_t c=frnd(&s)&1?0xffde:0x0841;int m=1+(int)((frnd(&s)>>9)%3);for(int dy=0;dy<=m;dy++)for(int dx=0;dx<=m;dx++)if(m<2||((dx&&dx<m)||(dy&&dy<m))){uint16_t*p=T->p+(y+dy)*T->w+x+dx;*p=mix(*p,c,11);}}
 if(frnd(&s)%14==0){/* a hair */float x=x0+60+(int)(frnd(&s)%(uint32_t)(w-120)),y=y0+20+(int)(frnd(&s)%(uint32_t)(h-60)),d=(frnd(&s)%628)/100.f;for(int i=0;i<26;i++){int X=(int)x,Y=(int)y;if(X>x0&&X<x0+w-1&&Y>y0&&Y<y0+h-1)T->p[Y*T->w+X]=0x0841;x+=cosf(d);y+=sinf(d);d+=.11f;}}}
