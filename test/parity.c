#include "../source/engine.h"
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <math.h>
static int bad;static long ln;static void ck(const char*w,const char*a,const char*b){if(strcmp(a,b)){if(bad++<6)printf("line %ld %s\n JS %s\n C  %s\n",ln,w,a,b);}}
static double maxd;
static void nums(const char*w,char*js,const double*v,int n){char*p=js;for(int i=0;i<n;i++){double x=strtod(p,&p);double d=fabs(x-v[i]);if(d>maxd)maxd=d;if(d>.002&&bad++<6)printf("line %ld %s #%d js %f c %f\n",ln,w,i,x,v[i]);}}
int main(void){FILE*f=fopen("parity.txt","r");static char b[4096];char o[4096];while(fgets(b,4096,f)){ln++;b[strcspn(b,"\n")]=0;int a,x,y,z;
 if(sscanf(b,"NEW %d",&a)==1)newGame(a,"x");
 else if(!strncmp(b,"IDS ",4)){S.clock=1080;int16_t id[16];int n=arrived(id);char*q=o;for(int i=0;i<n;i++)q+=sprintf(q,"%s%d",i?" ":"",id[i]);q+=sprintf(q," | ");Order r[8];n=ordersN(r);for(int i=0;i<n;i++)q+=sprintf(q,"%s%d:%d:%d",i?" ":"",r[i].t,r[i].id,r[i].sz);ck("ids",b+4,o);}
 else if(sscanf(b,"V %d",&a)==1)S.verified[a]=1;else if(sscanf(b,"F %d %d",&a,&x)==2)S.f[a]=x;else if(sscanf(b,"P %d %d %d %d",&a,&x,&y,&z)==4)put(a,x,y,z);
 else if(sscanf(b,"D %d",&a)==1)S.drawer=a;else if(!strncmp(b,"DRY",3)){static PageResult r;compute(true,&r);nums("dry",b+4,r.sum,4);}
 else if(!strncmp(b,"PRINT",5)){printDay();char*q=o;*q=0;for(int i=0;i<S.npl;i++)q+=sprintf(q,"%s%d:%d:%d:%d",i?" ":"",S.pl[i].id,S.pl[i].x,S.pl[i].y,S.pl[i].s);ck("page",b+6,o);}
 else if(sscanf(b,"BUY %d",&a)==1){S.v[K_money]-=UPG[a].cost;S.ups[a]=1;}else if(sscanf(b,"PARCEL %d",&a)==1){S.parcel=a;settle();}
 else if(sscanf(b,"RAID %d",&a)==1){if(!raidDue())printf("raid not due\n");raid(a);}
 else if(!strncmp(b,"SC",2)){const Scene*s=evening();char*q=o+sprintf(o,"%s ",s?s->id:"none");if(s)for(int i=0;i<s->n;i++)q+=sprintf(q,"%d",choiceOk(&s->c[i]));ck("scene",b+3,o);}
 else if(sscanf(b,"CH %d",&a)==1)choose(evening(),a);
 else if(!strncmp(b,"ST",2)){double v[22];memcpy(v,S.v,80);v[10]=S.day;v[11]=0;for(int i=0;i<64;i++)v[11]+=S.pairs[i];v[12]=S.nconseq;v[13]=S.fwd;v[14]=S.fwLead[S.day];v[15]=S.fwSide[S.day];v[16]=S.echo;v[17]=S.debt;v[18]=S.loan;v[19]=S.raids;v[20]=S.road;v[21]=S.way;nums("state",b+3,v,22);}
 else if(sscanf(b,"END %d",&a)==1){int e=early();if(e<0)e=finale();sprintf(o,"%d",e);char j[8];sprintf(j,"%d",a);ck("end",j,o);}
 else if(!strncmp(b,"SET",3)){char*q=b+3;static const int K[5]={K_loyalty,K_readers,K_susp,K_army,K_money};for(int i=0;i<5;i++)S.v[K[i]]=strtod(q,&q);}
 else if(!strcmp(b,"NEXT"))nextDay();}
 printf("%ld lines, %d mismatches, biggest number difference %g, save size %zu\n",ln,bad,maxd,sizeof(State));return bad>0;}
