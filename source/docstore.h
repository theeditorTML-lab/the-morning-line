/* the archive behind "Documents": every letter, important photograph and drawing that has been on the screen, kept for good and in no language.
   docs.txt, a line each: L|who|tale|day|mood|key, P|story, D|drawing. key: M5 a morning, T5 one at Forward, X12 one of the endless ones, Eday7 an evening, or =the English text */
typedef struct{uint8_t who,tale,day;char mood;const char*key;}DLet;
#define DLMAX 460
static DLet DL[DLMAX];static int nDL;static uint8_t dPic[(CAP_IT+7)/8],dDraw;static bool dSkip,dShow;static char dMood;static const char*dLast;
static const char*const DRAWK[4]={"lake","city","desk","train"};
static const char*dKeep(const char*s){char*p=malloc(strlen(s)+1);if(p)strcpy(p,s);return p;}
static void dPath(char*p){sprintf(p,"%sdocs.txt",save_dir());}
static void dWrite(const char*l){char p[96];dPath(p);FILE*f=fopen(p,"a");if(!f)return;fputs(l,f);fclose(f);}
static bool dAdd(int who,int tale,int day,char mood,const char*key){for(int i=0;i<nDL;i++)if(DL[i].who==who&&!strcmp(DL[i].key,key))return false;if(nDL>=DLMAX||who<0||who>=N_WHO)return false;const char*k=dKeep(key);if(!k)return false;DL[nDL++]=(DLet){who,tale,day,mood,k};return true;}
static const char*dText(const DLet*d){const char*k=d->key;int n=atoi(k+1);if(*k=='=')return k+1;if(*k=='M')return n>0&&n<22?MORN[n].t:0;if(*k=='T')return n>0&&n<15?TMORN[n].t:0;if(*k=='X')return n>=0&&n<N_XMORN?XMORN[n].t:0;if(*k=='E'){for(int i=0;i<20;i++)if(!strcmp(MAINEVE[i].id,k+1))return MAINEVE[i].text;for(int i=0;i<N_CB;i++)if(!strcmp(CB[i].id,k+1))return CB[i].text;}return 0;}
static void dLetter(int who,const char*t,char mood){if(dSkip||dShow||t==dLast||!t||!*t)return;dLast=t;char k[640];k[0]=0;
 for(int i=1;i<22&&!k[0];i++)if(MORN[i].t==t)sprintf(k,"M%d",i);for(int i=1;i<15&&!k[0];i++)if(TMORN[i].t==t)sprintf(k,"T%d",i);for(int i=0;i<N_XMORN&&!k[0];i++)if(XMORN[i].t==t)sprintf(k,"X%d",i);
 for(int i=0;i<20&&!k[0];i++)if(MAINEVE[i].text==t)snprintf(k,640,"E%s",MAINEVE[i].id);for(int i=0;i<N_CB&&!k[0];i++)if(CB[i].text==t)snprintf(k,640,"E%s",CB[i].id);
 if(!k[0]){if(strlen(t)>620||strchr(t,'\n'))return;snprintf(k,640,"=%s",t);}
 int tale=S.tale+(S.flags[FL_vargaDeal]&&S.day>13?4:0),day=dayOf(&S);if(day>250)day=250;if(!dAdd(who,tale,day,mood,k))return;char l[680];snprintf(l,680,"L|%d|%d|%d|%c|%s\n",who,tale,day,mood,k);dWrite(l);}
/* the important ones: what was hardest to print, and what everybody read */
static bool dBig(int i){const Item*it=&ITEM[i];return !it->fill&&it->art&&it->art[0]&&(it->p==3||it->i==5);}
static bool dHas(int i){return dPic[i>>3]>>(i&7)&1;}
static void dPhoto(int i){if(i<0||i>=N_ITEMS||dHas(i)||!dBig(i))return;dPic[i>>3]|=1<<(i&7);char l[80];snprintf(l,80,"P|%s\n",ITEM[i].id);dWrite(l);}
static void dDrawing(const char*k){for(int i=0;i<4;i++)if(!strcmp(DRAWK[i],k)&&!(dDraw>>i&1)){dDraw|=1<<i;char l[32];sprintf(l,"D|%s\n",k);dWrite(l);}}
/* for those who were here before there was an archive: what they must have seen */
static void dPast(int tale,int d){if(tale==0){for(int i=1;i<=mn(d,21);i++)if(MORN[i].t&&MORN[i].t[0]){char k[8];sprintf(k,"M%d",i);dAdd(MORN[i].who,0,i,'n',k);}for(int i=0;i<20;i++)if(MAINEVE[i].day<=d){char k[48];snprintf(k,48,"E%s",MAINEVE[i].id);dAdd(MAINEVE[i].who,0,MAINEVE[i].day,'n',k);}if(d>=14)dDraw|=2;}
 else if(tale==1){for(int i=1;i<=mn(d,14);i++)if(TMORN[i].t&&TMORN[i].t[0]){char k[8];sprintf(k,"T%d",i);dAdd(TMORN[i].who,1,i,'n',k);}}
 for(int i=0;i<N_ITEMS;i++)if(dBig(i)&&ITEM[i].day<=d&&(tale==0?i<N_ST:tale==1&&i>=TS0&&i<TS0+N_TS))dPic[i>>3]|=1<<(i&7);}
static void dLoad(void){char p[96],l[720];dPath(p);FILE*f=fopen(p,"r");if(f){while(fgets(l,sizeof l,f)){l[strcspn(l,"\r\n")]=0;if(l[0]=='P'&&l[1]=='|'){for(int i=0;i<N_ITEMS;i++)if(!strcmp(ITEM[i].id,l+2))dPic[i>>3]|=1<<(i&7);}else if(l[0]=='D'&&l[1]=='|'){for(int i=0;i<4;i++)if(!strcmp(DRAWK[i],l+2))dDraw|=1<<i;}else if(l[0]=='L'){int w,t,d,n=0;char m;if(sscanf(l,"L|%d|%d|%d|%c|%n",&w,&t,&d,&m,&n)==4&&n>0&&l[n]&&w>=0&&w<N_WHO&&t>=0&&t<8&&d>=0&&d<=250&&(m=='w'||m=='n'||m=='h'))dAdd(w,t,d,m,l+n);}}fclose(f);return;}
 for(int i=0;i<3;i++)if(have[i]&&peek[i].tale<2)dPast(peek[i].tale,peek[i].day);bool a=*seenP(E_cellar),b=false;for(int i=0;i<N_END0;i++)a|=G.seen[i]!=0;for(int i=N_END0;i<E_cellar;i++)b|=*seenP(i)!=0;if(a)dPast(0,21);if(b)dPast(1,14);
 f=fopen(p,"w");if(!f)return;fputs("# what you have read: made by the game\n",f);for(int i=0;i<nDL;i++)fprintf(f,"L|%d|%d|%d|%c|%s\n",DL[i].who,DL[i].tale,DL[i].day,DL[i].mood,DL[i].key);for(int i=0;i<N_ITEMS;i++)if(dHas(i))fprintf(f,"P|%s\n",ITEM[i].id);for(int i=0;i<4;i++)if(dDraw>>i&1)fprintf(f,"D|%s\n",DRAWK[i]);fclose(f);}
