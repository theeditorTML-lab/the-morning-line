#pragma once
#include "gfx.h"
#include "engine.h"
enum{B_A=1,B_B=2,B_X=4,B_Y=8,B_L=16,B_R=32,B_UP=64,B_DOWN=128,B_LEFT=256,B_RIGHT=512,B_START=1024,B_SELECT=2048};
typedef struct{uint32_t down,held;int tx,ty;bool td,th,tu;int cx,cy;float dt,slider;}In;
void app_init(void);int app_frame(const In*in,Surf*l,Surf*r,Surf*b);/* bit 0: bottom redrawn, bit 1: top redrawn */
extern bool app_quit;void app_suspend(void);
/* sound: ids match romfs/snd files */
enum{SN_KEY,SN_SNAP,SN_STAMP,SN_WIRE,SN_BELL,SN_PRESS,SN_LEVER,SN_PAPER,SN_N};
void snd_play(int id);void snd_music(int id);void snd_vol(float fx,float mu,float amb);void snd_crowd(float v);
/* files and keyboard, given by the platform */
const char*save_dir(void);bool ask_name(char*buf,int n);int sys_lang(void);/* 0 English, 1 Italian */
