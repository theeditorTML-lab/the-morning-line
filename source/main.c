/* ===== Nintendo 3DS layer: screens, stylus, buttons, sound, saves ===== */
#include <3ds.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <malloc.h>
#include <sys/stat.h>
#include "app.h"
static uint16_t L[400*240],R[400*240],B[320*240];
const char*save_dir(void){return "sdmc:/3ds/TheMorningLine/";}
bool ask_name(char*b,int n){SwkbdState k;char o[96]="";swkbdInit(&k,SWKBD_TYPE_WESTERN,2,n);swkbdSetInitialText(&k,b);swkbdSetHintText(&k,tr("Name of your newspaper"));swkbdSetValidation(&k,SWKBD_NOTEMPTY_NOTBLANK,0,0);if(swkbdInputText(&k,o,sizeof o)!=SWKBD_BUTTON_CONFIRM)return false;/* keep to letters the headline fonts have */int j=0;for(int i=0;o[i]&&j<n;i++)if(o[i]>=32&&(unsigned char)o[i]<127)b[j++]=o[i];b[j]=0;return true;}
int sys_lang(void){u8 l=1;if(R_FAILED(CFGU_GetSystemLanguage(&l)))return 0;return l==CFG_LANGUAGE_IT?1:l==CFG_LANGUAGE_FR?2:l==CFG_LANGUAGE_ES?3:0;}
/* screens are stored on their side, bottom to top */
static void copy(const uint16_t*s,int w,gfxScreen_t sc,gfx3dSide_t sd){uint16_t*d=(uint16_t*)gfxGetFramebuffer(sc,sd,NULL,NULL);for(int bx=0;bx<w;bx+=8)for(int y=0;y<240;y++){const uint16_t*p=s+y*w+bx;uint16_t*q=d+bx*240+239-y;q[0]=p[0];q[240]=p[1];q[480]=p[2];q[720]=p[3];q[960]=p[4];q[1200]=p[5];q[1440]=p[6];q[1680]=p[7];}}
/* sound. Without the DSP firmware file on the SD card the game simply runs silent */
static bool dsp;enum{A_DESK=SN_N,A_NIGHT,A_CROWD,A_N};static struct{int16_t*p;u32 n;}au[A_N];static ndspWaveBuf wb[8];static float vFx=.7f,vMu=.6f,vAm=.4f,crowd;static int mus=-1,nextCh=2;
static void mixv(int c,float v){float m[12]={0};m[0]=m[1]=v;ndspChnSetMix(c,m);}
static void playOn(int c,int a,bool loop,float v){if(!dsp||!au[a].p)return;ndspChnWaveBufClear(c);ndspChnReset(c);ndspChnSetInterp(c,NDSP_INTERP_LINEAR);ndspChnSetRate(c,22050);ndspChnSetFormat(c,NDSP_FORMAT_MONO_PCM16);mixv(c,v);memset(&wb[c],0,sizeof wb[c]);wb[c].data_vaddr=au[a].p;wb[c].nsamples=au[a].n;wb[c].looping=loop;ndspChnWaveBufAdd(c,&wb[c]);}
void snd_play(int i){if(vFx<=0)return;playOn(nextCh,i,false,vFx);if(++nextCh>7)nextCh=2;}
/* the sound of a film is read when the film begins, and only one is kept */
static int16_t*fmP;static void filmSnd(int i){static const char*const N[2]={"reel","film"};extern const char*const ENDSND[];ndspChnWaveBufClear(0);svcSleepThread(12000000);if(fmP){linearFree(fmP);fmP=0;}char p[48];if(i<2)sprintf(p,"romfs:/%s.pcm",N[i]);else sprintf(p,"romfs:/e_%s.pcm",ENDSND[i-2]);FILE*f=fopen(p,"rb");if(!f)return;fseek(f,0,SEEK_END);long z=ftell(f);rewind(f);fmP=linearAlloc(z);if(fmP){u32 n=fread(fmP,2,z/2,f);DSP_FlushDataCache(fmP,z);ndspChnReset(0);ndspChnSetInterp(0,NDSP_INTERP_LINEAR);ndspChnSetRate(0,22050);ndspChnSetFormat(0,NDSP_FORMAT_MONO_PCM16);mixv(0,vMu);memset(&wb[0],0,sizeof wb[0]);wb[0].data_vaddr=fmP;wb[0].nsamples=n;ndspChnWaveBufAdd(0,&wb[0]);}fclose(f);}
void snd_music(int i){if(i==mus)return;mus=i;if(!dsp)return;if(i<0){ndspChnWaveBufClear(0);return;}if(i>=3){filmSnd(i-3);return;}playOn(0,A_DESK+i,true,vMu*.8f);}
void snd_vol(float f,float m,float a){vFx=f;vMu=m;vAm=a;if(dsp){mixv(0,vMu*(mus>=3?1:.8f));mixv(1,vAm*crowd);}}
void snd_crowd(float v){crowd=v>1?1:v;if(dsp)mixv(1,vAm*crowd);}
static void sndInit(void){static const char*const N[A_N]={"key","snap","stamp","wire","bell","press","lever","paper","desk","night","crowd"};dsp=R_SUCCEEDED(ndspInit());if(!dsp)return;ndspSetOutputMode(NDSP_OUTPUT_STEREO);for(int i=0;i<A_N;i++){char p[40];sprintf(p,"romfs:/%s.pcm",N[i]);FILE*f=fopen(p,"rb");if(!f)continue;fseek(f,0,SEEK_END);long z=ftell(f);rewind(f);au[i].p=linearAlloc(z);if(au[i].p){au[i].n=fread(au[i].p,2,z/2,f);DSP_FlushDataCache(au[i].p,z);}fclose(f);}playOn(1,A_CROWD,true,0);}
static void onApt(APT_HookType t,void*u){(void)u;if(t==APTHOOK_ONSUSPEND||t==APTHOOK_ONSLEEP||t==APTHOOK_ONEXIT)app_suspend();}
int main(void){osSetSpeedupEnable(true);gfxInit(GSP_RGB565_OES,GSP_RGB565_OES,false);gfxSet3D(true);romfsInit();cfguInit();mkdir("sdmc:/3ds",0777);mkdir("sdmc:/3ds/TheMorningLine",0777);
 if(!gfx_load()){consoleInit(GFX_BOTTOM,NULL);printf("The game's pictures could not be read.\nPlease copy the .3dsx again.\n\nPress START.");while(aptMainLoop()){hidScanInput();if(hidKeysDown()&KEY_START)break;gspWaitForVBlank();}gfxExit();return 0;}
 sndInit();app_init();static aptHookCookie ck;aptHook(&ck,onApt,0);Surf l={L,400,240},r={R,400,240},b={B,320,240};In in;memset(&in,0,sizeof in);u64 t=svcGetSystemTick();
 static const struct{u32 k;int b;}M[]={{KEY_A,B_A},{KEY_B,B_B},{KEY_X,B_X},{KEY_Y,B_Y},{KEY_L,B_L},{KEY_R,B_R},{KEY_DUP,B_UP},{KEY_DDOWN,B_DOWN},{KEY_DLEFT,B_LEFT},{KEY_DRIGHT,B_RIGHT},{KEY_START,B_START},{KEY_SELECT,B_SELECT}};
 while(aptMainLoop()&&!app_quit){hidScanInput();u32 d=hidKeysDown(),h=hidKeysHeld(),u=hidKeysUp();in.down=in.held=0;for(unsigned i=0;i<sizeof M/sizeof*M;i++){if(d&M[i].k)in.down|=M[i].b;if(h&M[i].k)in.held|=M[i].b;}in.td=d&KEY_TOUCH;in.th=h&KEY_TOUCH;in.tu=u&KEY_TOUCH;if(in.th){touchPosition p;hidTouchRead(&p);in.tx=p.px;in.ty=p.py;}circlePosition c;hidCircleRead(&c);in.cx=c.dx;in.cy=c.dy;in.slider=osGet3DSliderState();
  u64 n=svcGetSystemTick();in.dt=(float)((n-t)/(double)SYSCLOCK_ARM11);t=n;if(in.dt>.1f)in.dt=.1f;
#ifdef PERF
  u64 q0=svcGetSystemTick();
#endif
  int k=app_frame(&in,&l,&r,&b);if(k){if(k&2){copy(L,400,GFX_TOP,GFX_LEFT);copy(in.slider>.01f?R:L,400,GFX_TOP,GFX_RIGHT);}if(k&1)copy(B,320,GFX_BOTTOM,GFX_LEFT);gfxFlushBuffers();
#ifdef PERF
   {static double mxx[4],sum[4];static int n;double ms=(svcGetSystemTick()-q0)*1000./SYSCLOCK_ARM11;if(ms>mxx[k])mxx[k]=ms;sum[k]+=ms;if(++n%20==0){FILE*f=fopen("sdmc:/perf.txt","a");fprintf(f,"both max %.1f  bottom-only max %.1f  last %.1f\n",mxx[3],mxx[1],ms);fclose(f);mxx[3]=mxx[1]=0;}}
#endif
   if(k&2)gfxScreenSwapBuffers(GFX_TOP,true);if(k&1)gfxScreenSwapBuffers(GFX_BOTTOM,false);}gspWaitForVBlank();}
 app_suspend();aptUnhook(&ck);if(dsp)ndspExit();cfguExit();romfsExit();gfxExit();return 0;}
