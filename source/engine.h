#pragma once
#include "story.h"
#include <stdbool.h>
#define DAYS 21
enum{PH_MORNING,PH_NEWS,PH_PRINTED,PH_REPORT,PH_EVENT,PH_END};
typedef struct{int16_t id;int8_t x,y,s,f;}Pl;
typedef struct{int8_t k;uint8_t code;int16_t a;float v;}Log;
enum{L_HEAD,L_UNTRUE,L_UNCHECKED,L_PLAIN,L_SAW,L_SPIN,L_CONTRA,L_PAIR,L_ORDOK,L_QUIET,L_BENT,L_NOTICED,L_IGNORED,L_REFUSED,L_LEFTOUT,L_READUP,L_READDOWN,L_EMPTY,L_FOND,L_HABIT,L_DAY,L_LAWYER,L_INSPECT,L_FLEAD,L_FSPIN,L_FSIDE,L_FLIKE,L_FALL,L_ECHO,L_RADIO,L_VOUCH,L_DENY};
#define MAXPL 14
#define MAXLOG 96
typedef struct{int8_t day,rows,photo,n,nf;Pl p[MAXPL];int8_t after[4];int8_t found[8];}Page;
typedef struct{int8_t day;int16_t id;}Conseq;
#define CAP_IT 420
#define CAP_FL 96
typedef struct{
 uint32_t magic;char name[40];int8_t diff,day,phase,speed,paused,parcel,tut,ending,rows_dummy;
 double clock;double v[N_K];            /* loyalty readers cred susp trust army workers ind family money */
 int8_t ups[N_UP],flags[CAP_FL],f[CAP_IT],sz[CAP_IT],pin[CAP_IT],verified[CAP_IT],spins[N_TH];
 int8_t npl;Pl pl[MAXPL];int16_t drawer,held,milatip;
 struct{int16_t id;float until;}job[4];int8_t njob,checks;
 uint8_t pairs[64];uint8_t donemain[22],donecb[N_CBMAX];
 int8_t narch;Page arch[DAYS];int8_t nconseq;Conseq conseq[40];
 double before[8];Log log[MAXLOG];int8_t nlog,nfound;int8_t found[8];int16_t inc,ncost;struct{int8_t what,n;}cost[6];
 /* added in 1.2.0. Saves from before end here; see load() in ui.c */
 double fwd,fwdOld;int16_t fwLead[DAYS+1],fwSide[DAYS+1];/* by day, -1 none */
 /* added in 1.5.0 */
 uint32_t seed;int8_t echo,debt,loan,lent,raids,raidDay,raidPend,surDone;int16_t ask,surId;
 /* added in 1.7.0: 1 palace, 2 barracks, 3 street */
 int8_t road;
 /* since 1.8.0 there is room to grow: nbr and nit say how many stories there were when this was saved, so that later versions can move them. way: 1 fever, 2 mills, 3 war */
 int8_t way,tale;int16_t nbr,nit;/* since 1.9.0. tale: 0 The Morning Line, 1 Forward, 2 Forward without end; there the days 15 to 21 come round again, once for each week */uint8_t week,decree;/* since 2.0: what the paper in the cellar said about yesterday's true story. 1 it vouched for you, 2 it called you a liar */int16_t reactId;int8_t react;int8_t spare[115];
}State;
/* the shape of saves from 1.5 and 1.6, before the roads added stories: see older() in ui.c */
#define O_IT 155
#define O_FL 33
#define O_CB 24
#define O_BR 113
typedef struct{uint32_t magic;char name[40];int8_t diff,day,phase,speed,paused,parcel,tut,ending,rows_dummy;double clock;double v[N_K];
 int8_t ups[N_UP],flags[O_FL],f[O_IT],sz[O_IT],pin[O_IT],verified[O_IT],spins[N_TH];int8_t npl;Pl pl[MAXPL];int16_t drawer,held,milatip;struct{int16_t id;float until;}job[4];int8_t njob,checks;
 uint8_t pairs[64];uint8_t donemain[22],donecb[O_CB];int8_t narch;Page arch[DAYS];int8_t nconseq;Conseq conseq[40];
 double before[8];Log log[MAXLOG];int8_t nlog,nfound;int8_t found[8];int16_t inc,ncost;struct{int8_t what,n;}cost[6];double fwd,fwdOld;int16_t fwLead[DAYS+1],fwSide[DAYS+1];
 uint32_t seed;int8_t echo,debt,loan,lent,raids,raidDay,raidPend,surDone;int16_t ask,surId;}State150;
_Static_assert(sizeof(State150)==4344,"saves from 1.5 have moved");
/* 1.7 */
typedef struct{
 uint32_t magic;char name[40];int8_t diff,day,phase,speed,paused,parcel,tut,ending,rows_dummy;
 double clock;double v[N_K];            
 int8_t ups[N_UP],flags[40],f[194],sz[194],pin[194],verified[194],spins[N_TH];
 int8_t npl;Pl pl[MAXPL];int16_t drawer,held,milatip;
 struct{int16_t id;float until;}job[4];int8_t njob,checks;
 uint8_t pairs[64];uint8_t donemain[22],donecb[48];
 int8_t narch;Page arch[DAYS];int8_t nconseq;Conseq conseq[40];
 double before[8];Log log[MAXLOG];int8_t nlog,nfound;int8_t found[8];int16_t inc,ncost;struct{int8_t what,n;}cost[6];
 
 double fwd,fwdOld;int16_t fwLead[DAYS+1],fwSide[DAYS+1];
 
 uint32_t seed;int8_t echo,debt,loan,lent,raids,raidDay,raidPend,surDone;int16_t ask,surId;
 
 int8_t road;
}State170;
_Static_assert(sizeof(State170)==4536,"saves from 1.7 have moved");
_Static_assert(N_ITEMS<=CAP_IT&&N_FL<=CAP_FL,"no room");
#define MAGIC 0x544D4C37u
#define MAGIC_170 0x544D4C36u
#define MAGIC_150 0x544D4C35u
#define MAGIC_MID 0x544D4C34u
#define MID_SIZE 4328
#define MAGIC_OLD 0x544D4C33u
#define OLD_SIZE 4224
typedef struct{double sum[N_K];Log log[MAXLOG];int n;int8_t found[8];int nf;double fwd;}PageResult;
extern State S;extern bool g_timer;
extern const int SW[3],SH[3];extern const char*const SZNAME[3],*const FRNAME[3];
void newGame(int diff,const char*name);void newTale(int diff,int tale);int lastDay(void);int dayShown(int d);int leaving(void);enum{DC_NONE,DC_PAPER,DC_CURFEW,DC_AUDIT,DC_RADIO,DC_FLAG,DC_LEAVE};
int rowsN(void);int deadline(void);int slotsN(void);
int todays(int16_t*ids,int*t);int arrived(int16_t*ids);
int liveBr(int16_t*ids);int ordersN(Order*o);int orderState(const Order*o);/* 0 obeyed 1 bent 2 ignored */
bool findSpot(int s,const Pl*l,int n,int*x,int*y);int put(int id,int x,int y,int s);
int placedIx(int id);void takeOff(int id);int emptyCells(void);bool hasPic(int s,int y);int frameOf(int id);bool known(int id);
int fwdPick(int*side);void compute(bool dry,PageResult*r);void printDay(void);void settle(void);int early(void);int finale(void);void nextDay(void);
const Scene*evening(void);bool choiceOk(const Choice*c);void choose(const Scene*sc,int n);int epilogue(int end,int*who,const char**t);
enum{SU_NONE,SU_PHONE,SU_POWER,SU_LATE,SU_TIP};int surOf(int d);int surTime(void);int lateId(void);int echoOf(void);int reactTo(int*kind);bool raidDue(void);bool silent(void);bool leneRisk(void);bool lenePage(const Pl*p,int n);void raid(int found);
bool brWhen(int id);static inline int ri(double v){return (int)__builtin_floor(v+.5);}
