#pragma once
#include <stdint.h>
#include <stdbool.h>
#include "fontids.h"
#ifdef __3DS__
#define ROM "romfs:/"
#else
#define ROM "../romfs/"
#endif
typedef struct{uint16_t*p;int w,h;}Surf;
#define RGB(r,g,b) ((uint16_t)(((r)>>3)<<11|((g)>>2)<<5|(b)>>3))
#define INK RGB(27,24,21)
#define INK2 RGB(46,41,36)
#define PAPER RGB(239,231,210)
#define PAPER2 RGB(221,210,182)
#define RED RGB(196,38,28)
#define DESK RGB(138,30,23)
#define DESK2 RGB(120,25,19)
#define MUTE RGB(150,138,116)
#define WHITE RGB(255,255,255)
bool gfx_load(void);
void tgt(Surf*s);void clip(int x,int y,int w,int h);void noclip(void);
void depth(float px);extern float g_eye;      /* stereo: how far this layer stands out of the screen */
void rect(int x,int y,int w,int h,uint16_t c);void box(int x,int y,int w,int h,uint16_t c);void shade(int x,int y,int w,int h);void line(int x0,int y0,int x1,int y1,uint16_t c);void disc(int x,int y,int r,uint16_t c);void tri(int x0,int y0,int x1,int y1,int x2,int y2,uint16_t c);
int txt(int f,int x,int y,uint16_t c,const char*s);int tw(int f,const char*s);int txtc(int f,int x,int y,int w,uint16_t c,const char*s);int txtr(int f,int xr,int y,uint16_t c,const char*s);
/* wrapped text. al 0 left 1 centre. draw=false only measures. returns number of lines */
int wrap(int f,int x,int y,int w,int lh,int maxl,int al,uint16_t c,const char*s,bool draw);
bool art(const char*pre,const char*name,int x,int y);bool artsz(const char*pre,const char*name,int*w,int*h);
void blit(const Surf*s,int sx,int sy,int w,int h,int x,int y);void half(const Surf*s,Surf*d);
void inkOf(int f,int*top,int*base,int*low);bool stampArt(const char*name,int x,int y,uint16_t col);
/* colour pictures from pix.bin */
bool pix(const char*pre,const char*name,int x,int y);bool pixw(const char*pre,const char*name,int x,int y,int upto);bool pixsz(const char*pre,const char*name,int*w,int*h);/* what has been drawn so far becomes an old film: soft, black and white, with grain, a darker rim, flicker, scratches and dust. t: seconds, ex: exposure */
void oldfilm(int x,int y,int w,int h,float t,float ex);
void pixwarm(const char*pre,const char*name);
/* a colour picture as a film shows it: its light looked up in lut */
void pixlut(const char*pre,const char*name,int x,int y,const uint16_t*lut);
/* w columns of a picture from sx on, in the light of the hour: lr, lg, lb from 0 to 32. flip: as in a mirror */
void pixs(const char*pre,const char*name,int sx,int w,int x,int y,int lr,int lg,int lb,bool flip);
void rowlit(const uint16_t*s,int w,int x,int y,int l);uint16_t lit(uint16_t c,int l);
bool pixr(const char*pre,const char*name,int sx,int sy,int w,int h,int x,int y,int l);void dim(int x,int y,int w,int h,int l);void soft(int x,int y,int w,int h,int n);void glow(int x,int y,int w,int a);uint16_t blend(uint16_t a,uint16_t b,int t);
/* old film: a grey picture of 320x240, a little larger (z, 256 = as it is), moved up or down, darker at the edges, with grain. lut has 256 colours */
extern bool film_burn;void film(const uint8_t*src,int x0,int z,int cx,int cy,int dy,const uint16_t*lut,uint32_t seed);
void spin(const Surf*s,int cx,int cy,float a,float z,int s1,int st);
