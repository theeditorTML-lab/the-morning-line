/* ===== ENGINE: the rules, ported one to one from the phone version. No drawing here. ===== */
#include "engine.h"
#include <string.h>
#include <math.h>
#include <stdlib.h>
State S;bool g_timer=true;
const int SW[3]={2,2,4},SH[3]={1,2,3};static const double SWT[3]={1,2.1,5};
const char*const SZNAME[3]={"Small","Medium","Large"},*const FRNAME[3]={"Loyal","Neutral","Critical"};
#define V(k) S.v[K_##k]
#define FL(k) (S.flags[FL_##k])
static double clampd(double v,double a,double b){return v<a?a:v>b?b:v;}
static int clampi(int v,int a,int b){return v<a?a:v>b?b:v;}
void newGame(int diff,const char*name){memset(&S,0,sizeof S);S.magic=MAGIC;S.nbr=N_ST+N_BR;S.nit=N_ITEMS;S.diff=diff;strncpy(S.name,name&&*name?name:"The Morning Line",39);S.day=1;S.clock=360;S.speed=1;S.parcel=1;S.ending=-1;
 double v[N_K]={60,44,55,15,15,42,40,50,70,60};memcpy(S.v,v,sizeof v);memset(S.f,-1,sizeof S.f);memset(S.sz,-1,sizeof S.sz);memset(S.spins,-1,sizeof S.spins);S.drawer=S.held=S.milatip=-1;S.ask=S.surId=-1;S.raidDay=-9;S.fwd=S.fwdOld=40;memset(S.fwLead,-1,sizeof S.fwLead);memset(S.fwSide,-1,sizeof S.fwSide);}
static unsigned hs(unsigned a){a^=a>>16;a*=0x7feb352du;a^=a>>15;a*=0x846ca68bu;return a^a>>16;}
/* ---- the second story: at the desk of Forward ---- */
void newTale(int diff,int tale){newGame(diff,"Forward");S.tale=tale;double a[N_K]={70,50,50,0,8,56,40,55,60,60},b[N_K]={52,38,40,14,24,48,42,50,55,90};if(tale)memcpy(S.v,tale==2?b:a,sizeof a);if(tale){S.fwd=S.fwdOld=tale==2?35:18;}if(tale==2)S.day=15;}
int lastDay(void){return S.tale==0?DAYS:S.tale==1?14:99;}
int dayShown(int d){return S.tale==2?S.week*7+d-14:d;}
int leaving(void){return FL(leave)?E_train:FL(bargeLeave)?E_t_barge:-1;}
int rowsN(void){return 6+(S.ups[U_page]?1:0)-(!S.tale&&S.day==10?1:0)-(S.debt?1:0)-(S.decree==DC_PAPER?1:0);}
int deadline(void){return (!S.tale&&S.day==12)||S.decree==DC_CURFEW?900:1080;}
int slotsN(void){int n=2+(S.ups[U_reporter]?1:0)-(!S.tale&&S.day>=11&&S.day<16&&!FL(milaFree)?1:0)-(S.echo>=4?1:0);return n<1?1:n;}
int frameOf(int id){return S.f[id]<0?1:S.f[id];}
bool known(int id){return ITEM[id].tk==0||S.verified[id];}
/* --- what you did earlier, and what it sets off --- */
static const Pl*PR(int id){for(int a=0;a<S.narch;a++)for(int i=0;i<S.arch[a].n;i++)if(S.arch[a].p[i].id==id)return&S.arch[a].p[i];return 0;}
static bool sh(int id){const Pl*p=PR(id);return p&&p->f>0;}
static bool sp(int id){const Pl*p=PR(id);return p&&p->f==0;}
static bool lt2(int id){const Pl*p=PR(id);return p&&p->f<2;}
static bool met(const Cond*c){switch(c->k){case 0:return true;case 1:return S.way==c->a;case 2:return sh(c->a)||(c->b>=0&&sh(c->b));case 3:return sp(c->a)||(c->b>=0&&sp(c->b));case 4:return S.flags[c->a];case 5:return V(family)<=c->a;}return false;}
/* the stories of a day before anything takes their place. Without end, they come off a deck of 56 that is shuffled every fourteen days: two big ones and two of any kind */
static int daySt(int16_t*st){int k=0;if(S.tale==0){for(int i=0;i<N_ST;i++)if(ITEM[i].day==S.day&&k<4)st[k++]=i;return k;}if(S.tale==1){for(int i=TS0;i<TS0+N_TS;i++)if(ITEM[i].day==S.day&&k<4)st[k++]=i;return k;}
 int n=S.week*7+S.day-15;if(n<0)n=0;int d=n/14;static int16_t dk[N_XP];static unsigned have;unsigned key=hs(S.seed^(unsigned)(d+1)*7919u)|1;if(have!=key){have=key;int16_t a[N_XP],b[N_XP];int na=0,nb=0;for(int i=0;i<N_XP;i++){if(ITEM[XPOOL[i]].i>=4)a[na++]=XPOOL[i];else b[nb++]=XPOOL[i];}
  unsigned q=key;for(int i=na-1;i>0;i--){q=hs(q+i);int j=q%(i+1),t=a[i];a[i]=a[j];a[j]=t;}while(na>28)b[nb++]=a[--na];for(int i=nb-1;i>0;i--){q=hs(q+i);int j=q%(i+1),t=b[i];b[i]=b[j];b[j]=t;}for(int i=0;i<14;i++){dk[i*4]=a[i*2];dk[i*4+1]=b[i*2];dk[i*4+2]=a[i*2+1];dk[i*4+3]=b[i*2+1];}}
 for(int i=0;i<4;i++)st[i]=dk[n%14*4+i];return 4;}
static int dayFi(int k){if(S.tale==0)return N_ST+N_BR+(S.day-1)*2+k;if(S.tale==1)return TF0+(S.day-1)*2+k;int n=((S.week*7+S.day-15)*2+k)*27+(int)(hs(S.seed)%70);n%=70;int id=n<42?N_ST+N_BR+n:TF0+n-42;/* these need a day of their own */switch(id){case ID_f31:return ID_g24;case ID_f37:return ID_f27;case ID_f42:return ID_f12;case ID_g1:return ID_f2;case ID_g2:return ID_f23;}return id;}
bool brWhen(int id){if(id>=TB0&&id<TF0)return met(&TCOND[id-TB0]);if(ITEM[id].road)return ITEM[id].road>3?S.way==ITEM[id].road-3:S.road==ITEM[id].road;switch(id){
 case ID_rothsafe:return PR(ID_veteran)&&FL(rothGone);case ID_thalearrest:return FL(betrayedThale);
 case ID_plaster:return sh(ID_queue1);case ID_crush:return !sh(ID_queue1)&&!sh(ID_price);case ID_doctor:return sh(ID_cough);case ID_volunteers:return sp(ID_border1);
 case ID_strikeearly:return sh(ID_doors);case ID_blamed:return sp(ID_doors);case ID_pumps:return sh(ID_fever1)||sh(ID_fever2);case ID_rothhunt:return sh(ID_veteran);
 case ID_feverout:return !sh(ID_fever1)&&!sh(ID_fever2)&&!sh(ID_water);case ID_strikespread:return PR(ID_strikeearly)||sh(ID_doors);case ID_tuner:return lt2(ID_spies);
 case ID_shotsworse:return sp(ID_strike1)||sp(ID_strikespread)||sp(ID_strikeearly);case ID_denies:return sh(ID_guns);case ID_brellmarch:return sh(ID_brell);case ID_smallcordon:return sh(ID_fever1)||sh(ID_fever2);
 case ID_tailor:return sh(ID_double);case ID_rothfound:return PR(ID_veteran)&&!FL(hidRoth)&&!FL(rothGone);case ID_aidburned:return lt2(ID_wells);case ID_named:return sh(ID_informers)||FL(silentList);
 case ID_bribestory:return FL(bribed)&&!FL(ruskClean);case ID_quarter:return sh(ID_plot);case ID_feverhigh:return !sh(ID_fever1)&&!sh(ID_fever2)&&!sh(ID_water)&&!sh(ID_feverout);
 case ID_bridgewalk:return sh(ID_confession)||sh(ID_guns);case ID_oskstory:return FL(oskByline);case ID_stampede:return sh(ID_massacre);case ID_halfgarrison:return sh(ID_desert);
 case ID_witness:return FL(hidRoth)&&!FL(soldRoth);case ID_armyhouse:return FL(vargaDeal)&&!FL(famFree);case ID_second:return FL(secondPaper);}return false;}
static bool cbWhen(int n){const char*k=CB[n].id;
#define IS(s) (!strcmp(k,s))
 bool shots=sh(ID_shots)||sh(ID_shotsworse);
 if(IS("wren-family"))return FL(wrenMet);if(IS("rusk-bill"))return FL(bribed);if(IS("wren-kept"))return FL(promised)&&shots;if(IS("wren-broken"))return FL(promised)&&!shots;
 if(IS("thale-vouch"))return FL(coverMila)&&!FL(soldMila);if(IS("rusk-paper"))return FL(refusedRusk);if(IS("sold-mila"))return FL(soldMila)&&!FL(milaFree);if(IS("thale-debt"))return FL(owesThale);
 if(IS("roth-hunted"))return FL(hidRoth);if(IS("mila-hurt"))return FL(milaHurt)&&(!FL(milaLost)||FL(milaFree));if(IS("lime-road"))return FL(caughtWren);if(IS("thale-file"))return FL(thaleFriend)&&!FL(betrayedThale);
 if(IS("varga-bill"))return FL(vargaDeal);if(IS("free-press"))return FL(freePress);if(IS("new-man"))return FL(betrayedThale);if(IS("wren-memo"))return FL(wrenDeal);
 if(IS("fevermap"))return S.way==1;if(IS("onedose"))return S.way==1&&V(family)>12;if(IS("strikebox")||IS("errand"))return S.way==2;if(IS("nephew")||IS("mailbag"))return S.way==3;
 if(IS("plaque")||IS("rusk-half")||IS("eleven"))return S.road==1;if(IS("lieutenant")||IS("backdoor"))return S.road==2;if(IS("useful"))return S.road==2&&V(family)>12;if(IS("bulletin")||IS("forty"))return S.road==3;if(IS("files"))return S.road==3&&!FL(betrayedThale);
 if(IS("roof"))return FL(milaLost)&&!FL(milaFree);if(IS("platform"))return FL(betrayedThale);return false;}
/* where the city is going, decided on the morning of day 15 */
static int roadOf(void){return V(loyalty)>=52?1:(V(army)>=54||FL(vargaDeal))?2:3;}
/* what the city worries about from day 8: whatever week one put on the front page */
static int wayOf(void){double w[3]={0,0,0};for(int a=0;a<S.narch;a++)for(int i=0;i<S.arch[a].n;i++){int id=S.arch[a].p[i].id;if(id<0||ITEM[id].fill)continue;int t=ITEM[id].th,g=t==TH_fever||t==TH_bread?0:t==TH_mill?1:t==TH_army||t==TH_border||t==TH_hollin?2:-1;if(g>=0)w[g]+=S.arch[a].p[i].s+1;}w[0]*=.82;w[1]*=1.1;return w[1]>=w[0]&&w[1]>=w[2]?2:w[0]>=w[2]?1:3;}
/* Forward: did they read you with a pencil, or did they read what the President wanted? */
static int tWayOf(void){double l=0,q=0;for(int a=0;a<S.narch;a++)for(int i=0;i<S.arch[a].n;i++){const Pl*p=&S.arch[a].p[i];if(ITEM[p->id].p){if(p->f==0)l+=p->s+1;else q+=(p->s+1)*(p->f==2?1.3:.6);}}return q>=l?1:2;}
/* they come for Lene in the night before the last evening, if she was not looked after or was put at risk */
bool leneRisk(void){double f=V(family);return S.tale==1&&V(susp)>=25&&(f<50||(FL(cellarLost)&&f<70)||(FL(leneKnown)&&V(susp)>=78));}
/* what he asked for: the nation says yes, and not a word about the count */
bool lenePage(const Pl*p,int n){bool y=false;for(int i=0;i<n;i++){if(p[i].id==ID_thecount)return false;if(p[i].id==ID_voteday)y=frameOf(p[i].id)==0||(S.phase>=PH_PRINTED&&p[i].f==0);}return y;}
static bool leneBack(void){for(int a=0;a<S.narch;a++)if(S.arch[a].day==14)return lenePage(S.arch[a].p,S.arch[a].n);return false;}
bool silent(void){return S.road==3&&S.day>=18;}
int liveBr(int16_t*o){int n=0;if(S.tale==2)return 0;for(int i=S.tale?TB0:N_ST;i<(S.tale?TF0:N_ST+N_BR)&&n<12;i++)if(ITEM[i].day==S.day&&brWhen(i))o[n++]=i;return n;}
static int swp(int id,const int16_t*l,int n){for(int i=0;i<n;i++)if(ITEM[l[i]].swap==id)return l[i];return id;}
int ordersN(Order*o){if(silent())return 0;int16_t l[12];int n=liveBr(l),m=0;if(S.tale==2){/* one order a day in the first week, two from the second, three from the fourth */
  int16_t st[4];int ns=daySt(st),want=1+(S.week>=1)+(S.week>=3);unsigned q=hs(S.seed*13u+S.week*7u+S.day);for(int k=0;k<ns&&m<want;k++){int id=st[(k+q)%4];const Item*it=&ITEM[id];if(!it->p)continue;if(it->lean>=0)o[m++]=(Order){S.day,0,id,it->i>=3?1:0};else if(it->p>=2)o[m++]=(Order){S.day,(hs(q+k)&3)==0?2:1,id,0};}return m;}
 const Order*OR=S.tale?TORDER:ORDER;int no_=S.tale?N_TORDER:N_ORDER;for(int i=0;i<no_;i++)if(OR[i].day==S.day){o[m]=OR[i];o[m].id=swp(o[m].id,l,n);m++;}
 for(int i=0;i<n;i++)for(int j=0;j<N_BRORDER;j++)if(BRORDER[j].id==l[i])o[m++]=BRORDER[j];if(S.ask>=0&&m<8)o[m++]=(Order){S.day,0,S.ask,1};return m;}
/* --- surprises: decided by the game's own seed, so two games differ and replaying a day does not --- */
int surOf(int d){if(!S.seed||d<3||d>(S.tale==2?21:S.tale?13:20))return 0;if(S.tale){static const uint8_t U[8]={SU_PHONE,0,SU_POWER,SU_TIP,SU_LATE,SU_PHONE,0,SU_LATE};return U[hs(S.seed*31u+d+S.week*97u)&7];}if(d==12)return SU_POWER;static const uint8_t T[8]={SU_PHONE,SU_LATE,SU_POWER,SU_TIP,SU_PHONE,SU_LATE,0,SU_POWER};int k=T[hs(S.seed*31u+d)&7],p=d>3?T[hs(S.seed*31u+d-1)&7]:0;if(k&&k==p)k=k==SU_LATE?SU_PHONE:SU_LATE;return k;}
int surTime(void){return (surOf(S.day)==SU_POWER?(!S.tale&&S.day==12?660:600):surOf(S.day)==SU_TIP?520:760)+hs(S.seed*17u+S.day)%110;}
/* the biggest story of the day comes in late */
int lateId(void){if(surOf(S.day)!=SU_LATE)return -1;int16_t l[12];int n=liveBr(l),b=-1;int16_t st[4];int ns=daySt(st);for(int i=0;i<ns;i++){int id=swp(st[i],l,n);if(ITEM[id].p>=2&&(b<0||ITEM[id].i*10+ITEM[id].p>ITEM[b].i*10+ITEM[b].p))b=id;}return b;}
int todays(int16_t*ids,int*t){int16_t l[12],st[4];int n=liveBr(l);daySt(st);for(int i=0;i<4;i++)st[i]=swp(st[i],l,n);int f0=dayFi(0),f1=dayFi(1);
 int a[2][6]={{st[1],f0,st[0],st[3],st[2],f1},{st[0],f0,st[1],st[2],f1,st[3]}};static const int T[6]={364,372,430,520,630,740};int m=0;
 double tt[16];if(S.held>=0){ids[m]=S.held;tt[m++]=-1;}
 for(int i=0;i<6;i++){ids[m]=a[S.day%2][i];tt[m++]=S.ups[U_wire]?360+(T[i]-360)*.45:T[i];}int b=0;
 for(int i=0;i<n;i++)if(ITEM[l[i]].swap<0){ids[m]=l[i];tt[m++]=S.ups[U_wire]?400+b*50:460+b*120;b++;}
 {int lt=lateId();if(lt>=0)for(int i=0;i<m;i++)if(ids[i]==lt)tt[i]=deadline()-95;}
 for(int i=1;i<m;i++)for(int j=i;j>0&&tt[j]<tt[j-1];j--){double x=tt[j];tt[j]=tt[j-1];tt[j-1]=x;int16_t y=ids[j];ids[j]=ids[j-1];ids[j-1]=y;}
 for(int i=0;i<m;i++)if(t)t[i]=tt[i]<0?360:(int)ceil(tt[i]);return m;}
int arrived(int16_t*o){int16_t a[16];int t[16],n=todays(a,t),m=0;for(int i=0;i<n;i++)if(!g_timer||t[i]<=S.clock)o[m++]=a[i];return m;}
/* --- the page --- */
static bool hit(const Pl*a,const Pl*b){return a->x<b->x+SW[b->s]&&b->x<a->x+SW[a->s]&&a->y<b->y+SH[b->s]&&b->y<a->y+SH[a->s];}
static bool freeAt(const Pl*r,const Pl*l,int n){if(r->y<0||r->y+SH[r->s]>rowsN())return false;for(int i=0;i<n;i++)if(hit(r,&l[i]))return false;return true;}
bool findSpot(int s,const Pl*l,int n,int*ox,int*oy){for(int y=0;y+SH[s]<=rowsN();y++)for(int x=0;x+SW[s]<=4;x+=2){Pl r={0,x,y,s,0};if(freeAt(&r,l,n)){*ox=x;*oy=y;return true;}}return false;}
int placedIx(int id){for(int i=0;i<S.npl;i++)if(S.pl[i].id==id)return i;return -1;}
void takeOff(int id){int i=placedIx(id);if(i<0)return;memmove(S.pl+i,S.pl+i+1,(S.npl-i-1)*sizeof(Pl));S.npl--;}
int put(int id,int x,int y,int s){int oi=placedIx(id);Pl old={0};bool had=oi>=0;if(had)old=S.pl[oi];x=s==2?0:clampi((int)floor(x/2.+.5)*2,0,2);y=clampi(y,0,rowsN()-SH[s]);
 Pl me={id,x,y,s,0},cl[MAXPL],kp[MAXPL];int nc=0,nk=0,sent=0;for(int i=0;i<S.npl;i++){if(S.pl[i].id==id)continue;if(hit(&me,&S.pl[i]))cl[nc++]=S.pl[i];else kp[nk++]=S.pl[i];}
 if(had&&old.s==s&&nc==1&&cl[0].s==s&&cl[0].x==x&&cl[0].y==y){Pl c=cl[0];c.x=old.x;c.y=old.y;kp[nk]=me;if(freeAt(&c,kp,nk+1)){memcpy(S.pl,kp,nk*sizeof(Pl));S.pl[nk]=c;S.pl[nk+1]=me;S.npl=nk+2;return 0;}cl[0]=c;}
 Pl out[MAXPL];memcpy(out,kp,nk*sizeof(Pl));int n=nk;out[n++]=me;for(int i=1;i<nc;i++)for(int j=i;j>0&&cl[j].s>cl[j-1].s;j--){Pl t=cl[j];cl[j]=cl[j-1];cl[j-1]=t;}
 for(int i=0;i<nc;i++){int a,b;if(findSpot(cl[i].s,out,n,&a,&b)){cl[i].x=a;cl[i].y=b;out[n++]=cl[i];}else sent++;}memcpy(S.pl,out,n*sizeof(Pl));S.npl=n;return sent;}
int emptyCells(void){int n=4*rowsN();for(int i=0;i<S.npl;i++)n-=SW[S.pl[i].s]*SH[S.pl[i].s];return n;}
bool hasPic(int s,int y){(void)y;return s==2||(s==1&&S.ups[U_photo]);}
static double weight(const Pl*p){return SWT[p->s]*(p->y<2?1.12:1)*(hasPic(p->s,0)?(S.ups[U_photo]?1.3:1.15):1);}
static bool touching(const Pl*a,const Pl*b){int ox=(a->x+SW[a->s]<b->x+SW[b->s]?a->x+SW[a->s]:b->x+SW[b->s])-(a->x>b->x?a->x:b->x),oy=(a->y+SH[a->s]<b->y+SH[b->s]?a->y+SH[a->s]:b->y+SH[b->s])-(a->y>b->y?a->y:b->y);return(ox==0&&oy>0)||(oy==0&&ox>0);}
int orderState(const Order*o){int i=placedIx(o->id),f=frameOf(o->id);if(o->t==0)return i<0?2:(S.pl[i].s<o->sz||f==2)?1:0;if(o->t==1)return i>=0?2:0;return i<0?0:f==0?0:f==2?2:1;}
/* Forward, the Ministry's paper, leads with the biggest story you leave out, unless that story is banned */
int fwdPick(int*side){int16_t a[16];int n=arrived(a),b=-1,s=-1,bv=-1,sv=-1;Order o[8];int no=ordersN(o);for(int i=0;i<n;i++){const Item*it=&ITEM[a[i]];if(it->p<2||it->i<4||a[i]==S.drawer||placedIx(a[i])>=0)continue;bool ban=false;for(int k=0;k<no;k++)ban|=o[k].t==1&&o[k].id==a[i];if(ban)continue;int v=it->i*it->p;if(v>bv){s=b;sv=bv;b=a[i];bv=v;}else if(v>sv){s=a[i];sv=v;}}if(side)*side=s;return b;}
/* a page that reads like Forward's: 1 yes, 0 no, -1 plainly its own newspaper */
/* you told the truth. The paper in the cellar tells everybody that you did, or tells them that it is a trick */
int reactTo(int*kind){int b=-1,v=0;Order o[8];int no=ordersN(o);for(int i=0;i<S.npl;i++){int id=S.pl[i].id,f=frameOf(id);const Item*it=&ITEM[id];if(it->p<2||it->isfalse||f==0)continue;bool ban=false;for(int k=0;k<no;k++)ban|=o[k].t==1&&o[k].id==id;if(f==1&&!(ban||(it->p==3&&it->lean<0)))continue;int q=it->p*it->i*(f==2?2:1);if(q>v){v=q;b=id;}}if(b<0){*kind=0;return -1;}int ch=45+(FL(linePact)?12:0)+(FL(lineGap)?14:0)+(FL(leneKnown)?10:0)+(FL(cellarSaved)?14:0)-(FL(lineSold)?26:0)-(FL(cellarLost)?26:0);*kind=(int)(hs(S.seed*7u+S.day*131u+S.week*17u+b)%100)<ch?1:2;return b;}
int echoOf(void){if(S.tale)return 0;double t=0,l=0;for(int i=0;i<S.npl;i++)if(ITEM[S.pl[i].id].p){double w=weight(&S.pl[i]);t+=w;if(frameOf(S.pl[i].id)==0)l+=w;}return t<=0?0:l/t>=.6?1:l/t<.35?-1:0;}
/* the more they trust you, the more they ask */
static int askFor(void){if(S.tale||S.day<6||(!S.loan&&(V(susp)>=15||S.echo<2)))return -1;Order o[8];int no=ordersN(o),b=-1;int16_t l[12];int n=liveBr(l);for(int i=0;i<N_ST;i++)if(ITEM[i].day==S.day){int id=swp(i,l,n);bool in=false;for(int k=0;k<no;k++)in|=o[k].id==id;if(in||ITEM[id].lean<=0||ITEM[id].p<2)continue;if(b<0||ITEM[id].p*10-ITEM[id].i>ITEM[b].p*10-ITEM[b].i)b=id;}return b;}
/* inspections. On day 7 everybody has one; after that they come when Suspicion is high, three times at most before it is the police */
bool raidDue(void){return !S.tale&&S.day==7?S.raidDay!=7:V(susp)>=75&&S.raids<3&&S.day-S.raidDay>=(V(susp)>=100?2:4);}
void raid(int found){bool hot=V(susp)>=75;if(found>=5&&hot){V(susp)=100;S.raids=3;S.raidDay=S.day;return;}V(susp)=clampd(fmin(V(susp),99)-(hot?38:10)+8*found,0,100);V(money)-=6*found;if(found<=1)V(trust)=clampd(V(trust)+3,0,100);S.raidDay=S.day;if(hot)S.raids++;}
static void add(PageResult*r,int k,double v,int code,int a){if(fabs(v)>=.05){r->sum[k]+=v;if(r->n<MAXLOG)r->log[r->n++]=(Log){k,code,a,(float)v};}}
void compute(bool dry,PageResult*r){memset(r,0,sizeof*r);const double L=.15,SU=.26,TR=.13;int late=lateId();double cm=.5+V(cred)/100,dm=S.diff==0?.65:S.diff==2?1.2:1,read=0;int slips=0;if(S.tale)for(int i=0;i<S.npl;i++)slips+=ITEM[S.pl[i].id].p&&frameOf(S.pl[i].id)==2;if(S.tale==2)dm*=1+.12*S.week;if(S.decree==DC_LEAVE)dm*=.6;/* one misprint is a misprint; three are a habit */double sk=!S.tale?1:(slips<=1?.45:slips==2?.85:1.4)*(S.decree==DC_AUDIT?1.4:1);static const double RF[3]={.75,1,1.12};
 for(int i=0;i<S.npl;i++){Pl*p=&S.pl[i];const Item*it=&ITEM[p->id];int id=p->id,f=frameOf(id);double w=weight(p),lean=it->lean;lean=ri(lean*10)/10.;read+=it->i*w*RF[f]*(id==late?1.35:1);if(!it->p)continue;
  double dir=f==0?1:f==2?-1:lean*.4;add(r,K_loyalty,dir*it->p*w*cm*L,L_HEAD,id);
  if(it->fac)add(r,it->fac==1?K_workers:it->fac==2?K_ind:K_army,dir*it->p*w*(it->fac==1?-.35:.3),L_HEAD,id);
  int sf=lean>0?2:0;bool uns=dry&&!known(id);
  if(it->isfalse&&f!=sf&&!uns){add(r,K_cred,-1.5*w,L_UNTRUE,id);if(f==2)add(r,K_trust,.5*w,L_HEAD,id);}
  else if(uns)add(r,K_cred,it->tk==1?-.05*w:-.1*w,L_UNCHECKED,id);
  else if(f==1)add(r,K_cred,.32*w,L_PLAIN,id);
  else if(f==2)add(r,K_cred,(it->isfalse?.6:S.tale?.42:.12)*w,it->isfalse?L_SAW:L_HEAD,id);
  else add(r,K_cred,-(lean<0?.26:.08)*it->p*w,L_SPIN,id);
  double sv=f==2?it->p*w*SU*sk:f==0?-it->p*w*.13:lean<0?-lean*it->p*w*.13:-it->p*w*.03;add(r,K_susp,sv>0?sv*dm:sv,L_HEAD,id);
  add(r,K_trust,(f==2?1:f==0?-.6:lean<0?.1:-.1)*it->p*w*TR*(it->th==TH_wren?1.4:1),L_HEAD,id);
  int last=S.spins[it->th];if(last>=0&&abs(last-f)==2)add(r,K_cred,-4,L_CONTRA,it->th);}
 for(int n=0;n<N_PAIR;n++){int a=placedIx(PAIR[n].a),b=placedIx(PAIR[n].b);if(a>=0&&b>=0&&touching(&S.pl[a],&S.pl[b])){if(r->nf<8)r->found[r->nf++]=n;if(!dry||S.pairs[n])for(int k=0;k<N_K;k++)if(PAIR[n].fx[k])add(r,k,k==K_susp?PAIR[n].fx[k]*dm:PAIR[n].fx[k],L_PAIR,n);}}
 Order o[8];int no=ordersN(o);for(int n=0;n<no;n++){int st=orderState(&o[n]),i=placedIx(o[n].id),id=o[n].id;
  if(st==0){if(o[n].t!=2||i>=0)add(r,K_susp,o[n].t==0?-4:-3,L_ORDOK,id);if(o[n].t==1)add(r,K_trust,-1,L_QUIET,id);}
  else if(st==1){add(r,K_susp,4*dm,L_BENT,id);add(r,K_trust,2,L_NOTICED,id);}
  else{static const double Q[3]={.4,.8,1.1};add(r,K_susp,(o[n].t==1?6+weight(&S.pl[i])*Q[frameOf(id)]:8)*dm*(S.road==2?1.3:1),L_IGNORED,id);add(r,K_trust,3,L_REFUSED,id);}}
 if(!dry){int16_t a[16];int n=arrived(a),om=0;for(int i=0;i<n;i++){const Item*it=&ITEM[a[i]];if(it->p>=2&&it->i>=4&&!it->isfalse&&placedIx(a[i])<0&&om<3&&a[i]!=S.drawer){om++;add(r,K_cred,-1.2,L_LEFTOUT,a[i]);}}}
 {int sd,ld=fwdPick(&sd),loyal=0;double freeW=0;for(int i=0;i<S.npl;i++)if(ITEM[S.pl[i].id].p){if(frameOf(S.pl[i].id)==0)loyal++;else freeW+=weight(&S.pl[i]);}
  if(ld>=0){add(r,K_readers,-2.4,L_FLEAD,ld);add(r,K_loyalty,ITEM[ld].p*(S.tale?-.4:.4),L_FSPIN,ld);}if(sd>=0)add(r,K_readers,-.8,L_FSIDE,sd);if(loyal>=3&&!S.tale)add(r,K_readers,-.8,L_FLIKE,0);{int ek=echoOf();if(ek>0&&S.echo+ek>=2){double q=.4*(S.echo+ek-1);add(r,K_readers,-(q<1.6?q:1.6),L_ECHO,0);}}if(S.fwd>50)add(r,K_readers,-(S.fwd-50)*.04,L_FALL,0);r->fwd=(ld>=0?4:-2)+(sd>=0?1.5:0)+(loyal>=3?1:0)-.35*freeW;}
 if(S.tale&&!dry){int k,id=reactTo(&k);if(k==1){add(r,K_cred,2.5,L_VOUCH,id);add(r,K_trust,3,L_VOUCH,id);add(r,K_susp,6*dm,L_VOUCH,id);}else if(k==2){add(r,K_cred,-3,L_DENY,id);add(r,K_readers,-1.6,L_DENY,id);}}
 int e=emptyCells();read-=e*.9;read*=.8+V(cred)/250;double need=12+V(readers)*.42+(S.tale==2?S.week*2.4:S.tale?4+S.day*.9:0);if(S.decree==DC_RADIO)add(r,K_readers,-1.6,L_RADIO,0);add(r,K_readers,clampd((read-need)*.34,-12,8),read>=need?L_READUP:L_READDOWN,0);if(e)add(r,K_readers,-e*.25,L_EMPTY,e);
 if(!dry&&V(loyalty)>75)add(r,K_loyalty,-1.2,L_FOND,0);if(!dry&&V(loyalty)<15)add(r,K_loyalty,1,L_HABIT,0);
 add(r,K_susp,-2,L_DAY,0);if(S.ups[U_lawyer])add(r,K_susp,-3,L_LAWYER,0);
 if(!dry&&(S.day==7||S.day==14)&&S.drawer>=0&&ITEM[S.drawer].p>=2)add(r,K_susp,9*dm,L_INSPECT,0);}
void printDay(void){static PageResult r;{int k=0;S.reactId=S.tale?reactTo(&k):-1;S.react=k;}compute(false,&r);int ek=echoOf();for(int k=0;k<8;k++)if(k!=K_susp&&r.sum[k]!=0){double v=S.v[k],m=r.sum[k]>0?fmin(1,(100-v)/55):fmin(1,v/55);r.sum[k]*=m;for(int i=0;i<r.n;i++)if(r.log[i].k==k)r.log[i].v*=m;}
 {int sd,ld=fwdPick(&sd);S.fwLead[S.day]=ld;S.fwSide[S.day]=sd;S.fwdOld=S.fwd;S.fwd=clampd(S.fwd+r.fwd,5,95);S.echo=clampi(S.echo+(ek>0?1:ek<0?-2:-1),0,8);}
 for(int k=0;k<8;k++){S.before[k]=S.v[k];S.v[k]=clampd(S.v[k]+r.sum[k],0,100);}
 for(int i=0;i<S.npl;i++){const Item*it=&ITEM[S.pl[i].id];S.pl[i].f=frameOf(S.pl[i].id);if(it->p)S.spins[it->th]=S.pl[i].f;}
 for(int i=0;i<r.nf;i++)S.pairs[r.found[i]]=1;for(int i=0;i<S.npl;i++)if((S.pl[i].id==ID_guns||S.pl[i].id==ID_confession||S.pl[i].id==ID_veteran)&&S.pl[i].f>0)FL(hollin)=1;
 S.inc=ri(V(readers)*.8);int w=2+(S.ups[U_reporter]?1:0);S.ncost=0;
#define COST(a,b) (S.cost[S.ncost].what=a,S.cost[S.ncost++].n=b)
 COST(0,22+(S.tale==2?S.week*4:0)+(S.decree==DC_FLAG?8:0));if(S.tale){/* the Ministry pays its newspaper, as long as it listens */Order o[8];int no=ordersN(o),g=S.tale==2?20:10;for(int i=0;i<no;i++)g-=orderState(&o[i])==2?8:orderState(&o[i])==1?3:0;if(S.tale==2)g-=6;if(g>0)COST(5,-g);}COST(1,5*w);if(S.ups[U_wire])COST(2,3);if(S.ups[U_page])COST(3,5);if(S.ups[U_lawyer])COST(4,7);
 V(money)+=S.inc;for(int i=0;i<S.ncost;i++)V(money)-=S.cost[i].n;
 S.nlog=r.n;memcpy(S.log,r.log,sizeof S.log);S.nfound=r.nf;memcpy(S.found,r.found,8);
 if(S.narch>=DAYS){S.narch=DAYS-1;memmove(S.arch,S.arch+1,S.narch*sizeof(Page));}Page*a=&S.arch[S.narch++];memset(a,0,sizeof*a);a->day=S.day;a->rows=rowsN();a->photo=S.ups[U_photo];a->n=S.npl;memcpy(a->p,S.pl,sizeof S.pl);for(int k=0;k<4;k++)a->after[k]=ri(S.v[k]);a->nf=r.nf;memcpy(a->found,r.found,8);S.phase=PH_PRINTED;}
void settle(void){if(S.parcel&&V(money)>=0){V(money)-=10;V(family)=clampd(V(family)+4,0,100);}else V(family)=clampd(V(family)-7,0,100);if(V(susp)>65)V(family)=clampd(V(family)-4,0,100);}
int early(void){if(S.tale)return V(susp)>=100?E_t_farm:V(readers)<=9||V(money)<-50?E_t_merger:-1;return V(susp)>=100?E_arrest:V(readers)<=15?E_closed:V(money)<-50?E_broke:-1;}
const Scene*evening(void){if(S.tale==1){for(int i=0;i<N_TC;i++)if(CB[TC0+i].day==S.day&&!S.donecb[i]&&met(&TCCOND[i]))return&CB[TC0+i];if(S.day>N_TE||S.donemain[S.day])return 0;const Scene*m=&CB[TE0+S.day-1];return m->who==W_lene&&(V(family)<=12||FL(leneTaken))?0:m;}
 if(S.tale==2){int n=S.week*7+S.day-15;if(S.donemain[S.day]||n%3==2)return 0;n=n/3*2+n%3;return&CB[XC0+(n*5+hs(S.seed*3u+n/N_XC))%N_XC];}
 for(int i=0;i<N_CB0;i++)if(CB[i].day==S.day&&!S.donecb[i]&&!(CB[i].who==W_mila&&FL(milaLost)&&!FL(milaFree))&&cbWhen(i))return&CB[i];
 if(S.day>20||S.donemain[S.day])return 0;const Scene*m=&MAINEVE[S.day-1];if(m->who==W_jana&&(V(family)<=12||FL(famFree)))return 0;if(m->who==W_thale&&FL(betrayedThale))return 0;if(m->who==W_mila&&FL(milaLost)&&!FL(milaFree))return 0;return m;}
bool choiceOk(const Choice*c){return(!c->need||V(money)>=c->need)&&!(c->fx[K_money]<0&&V(money)<-c->fx[K_money])&&(c->needflag<0||S.flags[c->needflag]);}
void choose(const Scene*sc,int n){int ix=sc>=CB&&sc<CB+N_CB?(int)(sc-CB):-1;if(ix>=0&&ix<N_CB0)S.donecb[ix]=1;else if(ix>=TC0&&ix<XC0)S.donecb[ix-TC0]=1;else S.donemain[S.day]=1;const Choice*c=&sc->c[n];for(int k=0;k<N_K;k++)if(c->fx[k])S.v[k]=k==K_money?S.v[k]+c->fx[k]:clampd(S.v[k]+c->fx[k],0,100);if(c->flag>=0)S.flags[c->flag]=1;}
/* Varga has won. If the last page was against him, there is no staying upstairs */
static int reign(void){int c=0,l=0;for(int a=0;a<S.narch;a++)if(S.arch[a].day==21)for(int i=0;i<S.arch[a].n;i++){const Pl*p=&S.arch[a].p[i];if(!ITEM[p->id].p)continue;if(p->f==2)c+=p->s+1;else if(p->f==0)l+=p->s+1;}return c>=2&&c>l?E_cellar:E_general;}
int finale(void){if(S.tale){double l=V(loyalty),t=V(trust),c=V(cred);if(FL(bargeLeave))return E_t_barge;if(FL(minister)&&l>=48)return E_t_yes;if(FL(realCount)&&sh(ID_thecount)&&c>=40)return E_t_misprint;if(FL(lineGap)&&!FL(cellarLost)&&t>=45&&c>=34)return E_t_two;if(FL(realCount)&&t>=52&&c>=44&&!sp(ID_voteday))return E_t_misprint;return l>=54?E_t_yes:E_t_errata;}
 double l=V(loyalty),t=V(trust),c=V(cred),a=V(army);int R=S.road;if(FL(leave))return E_train;
 if(R==2){/* Varga holds the city: a last page against him goes to the cellar, however well one is loved */if((a>=46||l>=55)&&reign()==E_cellar)return E_cellar;if(t>=72&&c>=64)return E_paper;if(FL(hollin)&&c>=66)return E_record;return a>=46||l>=55?reign():t>=60?E_wren:E_grey;}
 if(l>=(R==1?48:R==3?62:55))return E_loyal;int q=R==3?5:0;if(l<42+q&&t>=68-q&&c>=60)return E_paper;if(l<42+q&&t>=55-q&&c<60)return E_wren;if(FL(hollin)&&c>=66)return E_record;return a>=(R==3?62:52)?reign():E_grey;}
void nextDay(void){S.held=S.drawer;S.drawer=-1;S.day++;S.phase=PH_MORNING;S.clock=360;S.npl=0;S.njob=0;S.checks=0;S.paused=0;S.parcel=1;S.surDone=0;S.surId=-1;S.raidPend=0;S.lent=0;if(S.tale==1&&S.day==13&&leneRisk())FL(leneTaken)=1;if(S.tale==2){S.donemain[S.day<22?S.day:15]=0;if(S.day>21){S.week++;S.day=15;S.donemain[15]=0;S.narch=0;S.fwLead[14]=S.fwLead[21];S.fwSide[14]=S.fwSide[21];S.nconseq=0;S.raidDay-=7;int o=S.decree;S.decree=1+hs(S.seed*13u+S.week*31u)%6;if(S.decree==o)S.decree=1+o%6;}/* a story that comes back is news again */int16_t st[4];daySt(st);for(int i=0;i<4;i++)if(st[i]!=S.held){S.f[st[i]]=S.sz[st[i]]=-1;S.verified[st[i]]=S.pin[st[i]]=0;}}/* a paper that obeys is rescued once, and then owes */if(!S.loan&&V(money)<-15&&V(loyalty)>=50&&V(susp)<25){V(money)+=60;S.loan=S.lent=1;V(trust)=clampd(V(trust)-8,0,100);}S.debt=V(money)<-5;if(S.tale<2&&S.day==8)S.way=S.tale?tWayOf():wayOf();if(!S.tale&&S.day==15)S.road=roadOf();if(S.day>15&&S.road){if(S.road==1){V(loyalty)=clampd(V(loyalty)+1,0,100);V(trust)=clampd(V(trust)-1,0,100);}else if(S.road==2)V(army)=clampd(V(army)+2,0,100);else{V(workers)=clampd(V(workers)+2,0,100);V(trust)=clampd(V(trust)+1,0,100);V(loyalty)=clampd(V(loyalty)-1,0,100);}}S.ask=-1;S.ask=askFor();int mk=S.tale?-1:S.day==4?ID_doors:S.day==9?ID_guns:S.day==16?ID_dead:S.day==19?ID_prisoners:-1;S.milatip=-1;
 if(mk>=0&&FL(milaTrust)&&(!FL(milaLost)||FL(milaFree))){S.verified[mk]=1;S.milatip=mk;}int16_t l[12];int n=liveBr(l);for(int i=0;i<n&&S.nconseq<40;i++)if(ITEM[l[i]].why)S.conseq[S.nconseq++]=(Conseq){S.day,l[i]};}
int epilogue(int e,int*w,const char**t){int n=0;if(S.tale){/* 1 Varga has fallen, 2 he has stayed, 3 you have left */int on=e==E_t_barge?3:e==E_t_misprint||e==E_t_two?1:2,last=-1;for(int i=0;i<N_TEPI&&n<8;i++)if(TEPI[i].who==W_lene&&FL(leneTaken)){if(last!=W_lene){last=w[n]=W_lene;t[n++]=on==1?(FL(leneDoor)?"Lene slept behind the paper reels until the shouting woke her. She went out to see what you had printed. A man was reading it aloud, and she stayed to the end.":"The gates of Fort Marrow were opened at noon. Lene walked home, eleven miles, in her apron. A guard had shown her the page. She has it still."):FL(leneDoor)?"Lene lives behind the paper reels, and is still in Fort Marrow, on paper. Captain Holt goes on signing for her soup, to keep the books in order. Bruno brings it.":leneBack()?"The van brought Lene home at seven. She read your page standing up, in her coat. Then she lit the stove. She has never said that you were wrong. She has never said that you were right.":"Lene is in Fort Marrow. She may write once a month, on one sheet. In the first letter she says that she has heard about your last page. She says that she would like to have read it to the others.";}}else if(TEPI[i].who!=last&&(!TEPI[i].on||TEPI[i].on==on)&&met(&TEPI[i].c)){last=w[n]=TEPI[i].who;t[n++]=TEPI[i].t;}return n;}
#define E(a,b) (w[n]=a,t[n++]=b)
 bool cell=e==E_cellar,held=cell||e==E_loyal||e==E_general,lost=FL(milaLost)&&!FL(milaFree);
 if(e!=E_train)E(W_jana,FL(famFree)&&!cell?"Jana and Pim never went back to the lake. Pim tells everybody that he came home as laundry. Nobody believes him. Jana has kept the sack.":V(family)<=12&&!FL(famFree)?"The lake house is empty. There is a scarf on the fence. You keep the ink-stained letters in the drawer, and you keep the drawer unlocked.":cell?"Jana and Pim come down the cellar steps with one suitcase and a spoon. Pim is given the letter e to look after. It is the one that is needed most.":V(family)<45?"Jana and Pim come home thin and quiet. Pim asks to see the paper, reads it slowly, and asks what the hard words mean.":"Jana and Pim come home on an ordinary tram. Pim has kept every page you sent. He has corrected one.");
 E(W_mila,cell&&!lost?"Mila finds the cellar by the smell of ink. Nobody had given her the address. She says that it was not difficult, and that we ought to do something about that.":lost?"Mila leaves Fort Marrow in the spring. She sends you one card. It has only a comma on it.":FL(milaTrust)||FL(milaFree)?"Mila writes the book. You are in chapter four, and she is fair, which is worse and better than kind.":"Mila goes to another newspaper. Now that there is, or was, another newspaper.");
 E(W_osk,cell?"Osk turns the handle of the press, as nobody else knows how. He hums while he does it. Nobody has the heart to tell him that it can be heard in the street.":FL(oskByline)?"Osk retires with a frame on his wall. It holds one page, one story, and his name, spelled correctly.":"Osk retires on a Friday. Nobody finds his notebooks until much later. They are extraordinary.");
 E(W_thale,cell?"Corvin Thale cannot be found, and neither can his file. In the city park, somebody has begun to put labels on the trees.":FL(betrayedThale)?"Corvin Thale is not mentioned again. You notice how easy that is to do.":e==E_train||FL(thaleFriend)?"Corvin Thale grows roses in Tarn under another name. Each year a cutting arrives, wrapped in newspaper.":e==E_loyal?"Corvin Thale is still at the Ministry, one floor below you. He sends up forms, correctly filled in. On the back of one he has written: I did mean it kindly.":"Corvin Thale explains to the new people how the filing works.");
 if(FL(soldRoth))E(W_osk,"Nobody ever asks what became of Emil Roth. You find that you had been waiting for somebody to.");else if(FL(hidRoth)&&held)E(W_osk,"The tribunal writes to Emil Roth four times. The letters are sent back unopened, with a stamp. He still folds his blanket very square.");else if(FL(hidRoth))E(W_osk,"Emil Roth testifies for two hours and then goes home by tram. He leaves the blanket, folded, between 1908 and 1911.");else if(FL(rothGone))E(W_osk,"Emil Roth sends one postcard a year. It is always the same lighthouse. Each time he has folded the corners square.");else if(PR(ID_rothfound)||PR(ID_veteran))E(W_osk,"There is a stone for Emil Roth now, below the weir. Somebody leaves boots there, side by side.");
 if(FL(hidEleven))E(W_mila,"The eleven behind the press come back for the paper reels they sat on. One of the children is a printer now. She still laughs when it starts.");
 if(FL(gotFiles)&&held)E(W_osk,"The eleven crates are still behind the paper reels. One day somebody will want to read them. You go down now and then, to see that they are dry.");else if(FL(gotFiles))E(W_osk,"The files are open to anybody, in a room with good chairs. Most people ask for their own. A few ask first who else has read it.");
 if(FL(printedList)&&n<8)E(W_wren,"Of the forty on the list, thirty-one are found to have done nothing. The dentist does not reopen. You know the number of his house by heart.");
 if(FL(secondPaper)&&n<8)E(W_mila,"The Other Line outlives us both. It still misspells your name, and by now it is on purpose.");return n;}
