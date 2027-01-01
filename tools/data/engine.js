/* ===== ENGINE: rules only, no page code ===== */
let S=null;
const ITEMS={};
[...ST,...BR.map(b=>b[0])].forEach(s=>ITEMS[s[1]]={id:s[1],day:s[0],k:s[2],p:s[3],lean:s[4],i:s[5],fac:s[6],truth:s[7],art:s[8],heads:s[9],body:s[10]});
FI.forEach((f,n)=>ITEMS[f[0]]={id:f[0],day:(n>>1)+1,k:'',p:0,lean:0,i:f[4],fac:'',truth:'c',art:f[1],heads:[f[2],f[2],f[2]],body:f[3],fill:1});
BR.forEach(b=>{ITEMS[b[0][1]].why=b[2]});
const clamp=(v,a=0,b=100)=>Math.max(a,Math.min(b,v));
const isFalse=it=>it.truth.endsWith('0');
const known=it=>it.truth==='c'||S.verified[it.id];
const statusOf=it=>S.verified[it.id]?(isFalse(it)?'Checked: false':'Checked: true'):it.truth==='c'?'Confirmed':it.truth[0]==='r'?'Unverified':'Ministry issue';
function newGame(slot,diff,name){S={v:1,slot,diff,name:name||'The Morning Line',day:1,phase:'morning',clock:360,speed:1,paused:false,money:60,loyalty:60,readers:44,cred:55,susp:15,trust:15,army:42,fwd:40,workers:40,ind:50,family:70,ups:{},flags:{},placed:[],f:{},sz:{},pins:[],drawer:null,held:null,verified:{},jobs:[],checks:0,spins:{},pairs:[],archive:[],snaps:{},res:null,tut:0,parcel:true,started:Date.now()};snap()}
function snap(){const{snaps,...r}=S;S.snaps[S.day]=JSON.stringify(r)}
function restoreDay(d){const sn=S.snaps,j=sn[d];if(!j)return;S=JSON.parse(j);S.snaps={};for(const k in sn)if(+k<=d)S.snaps[k]=sn[k]}
const rows=()=>6+(S.ups.page?1:0)-(S.day===10?1:0)-(S.debt?1:0);
const deadline=()=>S.day===12?900:1080;
const slots=()=>Math.max(1,2+(S.ups.reporter?1:0)-(S.day>=11&&S.day<16&&!S.flags.milaFree?1:0)-((S.echo||0)>=4?1:0));
/* branches that came true today: some replace a planned story, the rest arrive as well */
const live=()=>BR.filter(b=>b[0][0]===S.day&&b[1]());
const swapped=id=>live().find(b=>b[3]===id)?.[0][1]||id;
const silent=()=>S.road===3&&S.day>=18;/* on the street's road the Ministry stops writing */
const orders=()=>{if(silent())return[];const l=live(),sw=id=>l.find(b=>b[3]===id)?.[0][1]||id;return[...(DIR[S.day]||[]).map(o=>[o[0],sw(o[1]),o[2]]),...l.filter(b=>BRDIR[b[0][1]]).map(b=>BRDIR[b[0][1]]),...(S.ask?[['run',S.ask,'M']]:[])]};
function todays(){const lv=live(),st=ST.filter(s=>s[0]===S.day).map(s=>lv.find(b=>b[3]===s[1])?.[0][1]||s[1]),fi=FI.slice((S.day-1)*2,S.day*2).map(f=>f[0]);
 const a=S.day%2?[st[0],fi[0],st[1],st[2],fi[1],st[3]]:[st[1],fi[0],st[0],st[3],st[2],fi[1]];const T=[364,372,430,520,630,740];
 const o=a.map((id,n)=>({id,t:S.ups.wire?360+(T[n]-360)*.45:T[n]}));lv.filter(b=>!b[3]).forEach((b,n)=>o.push({id:b[0][1],t:S.ups.wire?400+n*50:460+n*120}));o.sort((a,b)=>a.t-b.t);if(S.held)o.unshift({id:S.held,t:360});return o}
const arrived=(timer=true)=>todays().filter(a=>!timer||a.t<=S.clock).map(a=>a.id);
const rect=p=>({x:p.x,y:p.y,w:SIZES[p.s].w,h:SIZES[p.s].h});
const hit=(a,b)=>a.x<b.x+b.w&&b.x<a.x+a.w&&a.y<b.y+b.h&&b.y<a.y+a.h;
const free=(r,list)=>r.y>=0&&r.y+r.h<=rows()&&!list.some(p=>hit(r,rect(p)));
function findSpot(s,list){for(let y=0;y+SIZES[s].h<=rows();y++)for(let x=0;x+SIZES[s].w<=GCOLS;x+=2)if(free({x,y,...SIZES[s]},list))return{x,y};return null}
/* put a story down; neighbours that are in the way move to free space, or go back to the wire */
function put(id,x,y,s){const old=S.placed.find(p=>p.id===id),z=SIZES[s];x=s==='L'?0:clamp(Math.round(x/2)*2,0,2);y=clamp(Math.round(y),0,rows()-z.h);
 const me={id,x,y,s},rest=S.placed.filter(p=>p.id!==id),clash=rest.filter(p=>hit(rect(me),rect(p))),keep=rest.filter(p=>!clash.includes(p));let sent=[];
 if(old&&old.s===s&&clash.length===1&&clash[0].s===s&&clash[0].x===x&&clash[0].y===y){clash[0]={...clash[0],x:old.x,y:old.y};if(free(rect(clash[0]),[...keep,me])){S.placed=[...keep,clash[0],me];return sent}}
 const out=[...keep,me];for(const c of clash.sort((a,b)=>SIZES[b.s].wt-SIZES[a.s].wt)){const q=findSpot(c.s,out);if(q)out.push({...c,...q});else sent.push(c.id)}
 S.placed=out;return sent}
const emptyCells=()=>GCOLS*rows()-S.placed.reduce((n,p)=>n+SIZES[p.s].w*SIZES[p.s].h,0);
const hasPic=(p,ups=S.ups)=>p.s==='L'||(p.s==='M'&&ups.photo);
const weight=p=>SIZES[p.s].wt*(p.y<2?1.12:1)*(hasPic(p)?(S.ups.photo?1.3:1.15):1);
const frame=id=>S.f[id]??1;
const touching=(a,b)=>{const p=rect(a),q=rect(b);const ox=Math.min(p.x+p.w,q.x+q.w)-Math.max(p.x,q.x),oy=Math.min(p.y+p.h,q.y+q.h)-Math.max(p.y,q.y);return(ox===0&&oy>0)||(oy===0&&ox>0)};
function orderState(o){const[t,id,z]=o,p=S.placed.find(q=>q.id===id),f=frame(id);
 if(t==='run')return!p?'ignored':(SIZES[p.s].wt<SIZES[z].wt||f===2)?'bent':'obeyed';
 if(t==='ban')return p?'ignored':'obeyed';
 return!p?'obeyed':f===0?'obeyed':f===2?'ignored':'bent'}
const orderText=o=>{const h='“'+ITEMS[o[1]].heads[o[0]==='run'?0:1]+'”';return o[0]==='run'?`Run ${h}, ${o[2]==='L'?'large':SIZES[o[2]].name.toLowerCase()+' or larger'}.`:o[0]==='ban'?`Do not print ${h}.`:`If you print ${h}, use the loyal headline.`};
/* Forward, the Ministry's paper: it leads with the biggest story you leave out, unless that story is banned */
var FORWARD=typeof FORWARD==='undefined'?false:FORWARD;
function fwdPick(){if(!FORWARD)return[];const ban=orders().filter(o=>o[0]==='ban').map(o=>o[1]);return arrived(SET.timer).filter(id=>{const it=ITEMS[id];return it.p>=2&&it.i>=4&&!ban.includes(id)&&id!==S.drawer&&!S.placed.some(p=>p.id===id)}).map((id,n)=>[id,ITEMS[id].i*ITEMS[id].p*100-n]).sort((a,b)=>b[1]-a[1]).slice(0,2).map(x=>x[0])}
/* a page that reads like Forward's: 1 yes, 0 no, -1 plainly its own newspaper. Two such days in a row and readers stop buying both */
function echoOf(){const pol=S.placed.filter(p=>ITEMS[p.id].p),t=pol.reduce((n,p)=>n+weight(p),0),l=pol.filter(p=>frame(p.id)===0).reduce((n,p)=>n+weight(p),0);return !t?0:l/t>=.6?1:l/t<.35?-1:0}
/* the more they trust you, the more they ask */
function askFor(){if(S.day<6||(!S.loan&&(S.susp>=15||(S.echo||0)<2)))return null;const od=orders().map(o=>o[1]);const c=ST.filter(s=>s[0]===S.day).map(s=>swapped(s[1])).filter(id=>ITEMS[id].lean>0&&ITEMS[id].p>=2&&!od.includes(id));let b=null;for(const id of c)if(!b||ITEMS[id].p*10-ITEMS[id].i>ITEMS[b].p*10-ITEMS[b].i)b=id;return b}
/* inspections. On day 7 everybody has one; after that they come when Suspicion is high, three times at most before it is the police */
const raidDue=()=>FORWARD&&(S.day===7||(S.susp>=75&&(S.raids||0)<3&&S.day-(S.raidDay??-9)>=(S.susp>=100?2:4)));
function raid(found){const hot=S.susp>=75;if(found>=5&&hot){S.susp=100;S.raids=3;S.raidDay=S.day;return}S.susp=clamp(Math.min(S.susp,99)-(hot?38:10)+8*found);S.money-=6*found;if(found<=1)S.trust=clamp(S.trust+3);S.raidDay=S.day;if(hot)S.raids=(S.raids||0)+1}
/* what tonight's page does. dry = forecast, which must not give away unchecked facts */
function compute(dry){const L=[],add=(s,v,why)=>{if(Math.abs(v)>=.05)L.push([s,v,why])},cm=.5+S.cred/100,dm={story:.65,standard:1,iron:1.2}[S.diff];
 let read=0,susp=0,fails=0;const h=id=>ITEMS[id].heads[frame(id)],found=[];
 for(const p of S.placed){const it=ITEMS[p.id],f=frame(p.id),w=weight(p);read+=it.i*w*[.75,1,1.12][f];if(!it.p)continue;
  const dir=f===0?1:f===2?-1:it.lean*.4;add('loyalty',dir*it.p*w*cm*BAL.loy,h(p.id));
  const F={w:'workers',i:'ind',a:'army'}[it.fac];if(F)add(F,dir*it.p*w*(F==='workers'?-.35:.3),h(p.id));
  const sf=it.lean>0?2:0,uns=dry&&!known(it);
  if(isFalse(it)&&f!==sf&&!uns){add('cred',-1.5*w,'It was not true: '+h(p.id));if(f===2)add('trust',.5*w,h(p.id));fails++}
  else if(uns){add('cred',it.truth[0]==='r'?-.05*w:-.1*w,'Unchecked: '+h(p.id))}
  else if(f===1)add('cred',.32*w,'Plain reporting: '+h(p.id));
  else if(f===2)add('cred',(isFalse(it)?.6:.12)*w,isFalse(it)?'You saw through it: '+h(p.id):h(p.id));
  else add('cred',-(it.lean<0?.26:.08)*it.p*w,'Readers could smell the spin: '+h(p.id));
  const sv=f===2?it.p*w*BAL.susp:f===0?-it.p*w*.13:it.lean<0?-it.lean*it.p*w*.13:-it.p*w*.03;add('susp',sv>0?sv*dm:sv,h(p.id));
  add('trust',(f===2?1:f===0?-.6:it.lean<0?.1:-.1)*it.p*w*BAL.trust*(it.k==='wren'?1.4:1),h(p.id));
  const last=S.spins[it.k];if(last!==undefined&&Math.abs(last-f)===2)add('cred',-4,`${THREADS[it.k]}: this contradicts your own earlier pages`)}
 for(const[a,b,t,e]of PAIRS){const p=S.placed.find(q=>q.id===a),q=S.placed.find(r=>r.id===b);if(p&&q&&touching(p,q)){found.push(a+'+'+b);if(!dry||S.pairs.includes(a+'+'+b))for(const k in e)add(k,k==='susp'?e[k]*dm:e[k],'Side by side: '+t)}}
 for(const o of orders()){const st=orderState(o),p=S.placed.find(q=>q.id===o[1]),n=ITEMS[o[1]].heads[1];
  if(st==='obeyed'){if(o[0]!=='loyal'||p)add('susp',o[0]==='run'?-4:-3,'Order followed: '+n);if(o[0]==='ban')add('trust',-1,'You kept quiet: '+n)}
  else if(st==='bent'){add('susp',4*dm,'Order followed badly, on purpose: '+n);add('trust',2,'People noticed how you printed '+n)}
  else{add('susp',(o[0]==='ban'?6+weight(p)*[.4,.8,1.1][frame(o[1])]:8)*dm*(S.road===2?1.3:1),'Order ignored: '+n);add('trust',3,'You refused an order')}}
 let om=0;if(!dry)for(const id of arrived(SET.timer)){const it=ITEMS[id];if(it.p>=2&&it.i>=4&&!isFalse(it)&&!S.placed.some(p=>p.id===id)&&om<3&&id!==S.drawer){om++;add('cred',-1.2,'You left it out, and people knew: '+it.heads[1])}}
 let fwd=0;if(FORWARD){const pk=fwdPick(),pol=S.placed.filter(p=>ITEMS[p.id].p),loyal=pol.filter(p=>frame(p.id)===0).length,free=pol.filter(p=>frame(p.id)>0).reduce((n,p)=>n+weight(p),0);
  if(pk[0]){add('readers',-2.4,'fwd lead');add('loyalty',ITEMS[pk[0]].p*.4,'fwd spin')}if(pk[1])add('readers',-.8,'fwd side');if(loyal>=3)add('readers',-.8,'like fwd');const ek=echoOf();if(ek>0&&(S.echo||0)+ek>=2)add('readers',-Math.min(BAL.echoMax,BAL.echo*((S.echo||0)+ek-1)),'echo');if(S.fwd>50)add('readers',-(S.fwd-50)*.04,'fwd everywhere');fwd=(pk[0]?4:-2)+(pk[1]?1.5:0)+(loyal>=3?1:0)-.35*free}
 const e=emptyCells();read-=e*.9;read*=.8+S.cred/250;const need=BAL.readNeed+S.readers*BAL.readSlope;
 add('readers',clamp((read-need)*BAL.readGain,-12,8),read>=need?'A front page worth queueing for':'Too little that people wanted to read');if(e)add('readers',-e*.25,`${e} empty ${e===1?'space':'spaces'} on the page`);
 if(!dry&&S.loyalty>75)add('loyalty',-1.2,'Nobody can stay that fond of anyone');if(!dry&&S.loyalty<15)add('loyalty',1,'Habit');
 add('susp',-2,'A day passes and files get mislaid');if(S.ups.lawyer)add('susp',-3,'Your lawyer');
 if(!dry&&(S.day===7||S.day===14)&&S.drawer&&ITEMS[S.drawer].p>=2)add('susp',9*dm,'Inspectors found what was in the drawer');
 return{fwd,log:L,found,sum:L.reduce((o,[s,v])=>(o[s]=(o[s]||0)+v,o),{})}}
function printDay(){const r=compute(false),before={};
 /* gains shrink near the ends of the scale; the shown reasons are scaled to match */
 for(const k in r.sum)if(k!=='susp'){const v=S[k],m=r.sum[k]>0?Math.min(1,(100-v)/55):Math.min(1,v/55);r.sum[k]*=m;r.log.forEach(l=>{if(l[0]===k)l[1]*=m})}
 for(const k of['loyalty','readers','cred','susp','trust','army','workers','ind']){before[k]=S[k];S[k]=clamp(S[k]+(r.sum[k]||0))}
 if(FORWARD){const ek=echoOf();S.fwd=clamp((S.fwd??40)+r.fwd,5,95);S.fwLast=fwdPick();S.echo=clamp((S.echo||0)+(ek>0?1:ek<0?-2:-1),0,8)}
 for(const p of S.placed){const it=ITEMS[p.id];if(it.p)S.spins[it.k]=frame(p.id)}
 for(const f of r.found)if(!S.pairs.includes(f))S.pairs.push(f);
 const printed=S.placed.map(p=>({...p,f:frame(p.id)}));
 for(const id of['guns','confession','veteran']){const p=printed.find(q=>q.id===id);if(p&&p.f>0)S.flags.hollin=true}
 const inc=Math.round(S.readers*BAL.pay),costs=[['Rent and paper',BAL.rent]],w=2+(S.ups.reporter?1:0);costs.push([`Wages for ${w}`,BAL.wage*w]);
 if(S.ups.wire)costs.push(['Faster wire',3]);if(S.ups.page)costs.push(['Larger page',5]);if(S.ups.lawyer)costs.push(['Lawyer',7]);
 S.money+=inc-costs.reduce((a,c)=>a+c[1],0);
 S.res={before,log:r.log.map(([a,v,t])=>[a,Math.round(v*10)/10,t]),found:r.found,inc,costs};
 S.archive=S.archive.filter(a=>a.day!==S.day);S.archive.push({day:S.day,rows:rows(),photo:!!S.ups.photo,placed:printed,after:{loyalty:Math.round(S.loyalty),readers:Math.round(S.readers),cred:Math.round(S.cred),susp:Math.round(S.susp)},found:r.found});
 S.phase='printed'}
function settle(){if(S.parcel&&S.money>=0){S.money-=BAL.parcel;S.family=clamp(S.family+4)}else S.family=clamp(S.family-7);if(S.susp>65)S.family=clamp(S.family-4)}
function early(){return S.susp>=100?'arrest':S.readers<=(FORWARD?15:7)?'closed':S.money<-50?'broke':null}
/* tonight's scenes: promises coming due first, then the main one */
const mainEve=()=>{const e=EVE[S.day];return e&&!(e[0]==='jana'&&(S.family<=12||S.flags.famFree))&&!(e[0]==='thale'&&S.flags.betrayedThale)&&!(e[0]==='mila'&&S.flags.milaLost&&!S.flags.milaFree)?['day'+S.day,...e]:null};
const evening=()=>{const dn=S.done||[],c=CB.find(c=>c[1]===S.day&&!dn.includes(c[0])&&!(c[3]==='mila'&&S.flags.milaLost&&!S.flags.milaFree)&&c[2]());if(c)return[c[0],c[3],c[4],c[5]];const m=mainEve();return m&&!dn.includes(m[0])?m:null};
const choices=()=>{const e=evening();return e?e[3].map((c,n)=>({n,label:c[0],fx:c[1],flag:c[2],reply:c[3],ok:(!c[4]||typeof c[4]==='string'||S.money>=c[4])&&!(c[1].money<0&&S.money<-c[1].money)&&(typeof c[4]!=='string'||!!S.flags[c[4]])})):[]};
function choose(n){const id=evening()[0],c=choices()[n];(S.done=S.done||[]).push(id);for(const k in c.fx)S[k]=k==='money'?S.money+c.fx[k]:clamp(S[k]+c.fx[k]);if(c.flag)S.flags[c.flag]=true;return c}
/* Varga has won. If the last page was against him, there is no staying upstairs */
const reign=()=>{const a=S.archive.find(x=>x.day===21);let c=0,l=0;if(a)for(const p of a.placed)if(ITEMS[p.id].p){const w={S:1,M:2,L:3}[p.s]||(p.s+1);if(p.f===2)c+=w;else if(p.f===0)l+=w}return c>=2&&c>l?'cellar':'general'};
function finale(){const f=S.flags,l=S.loyalty;const R=S.road||0;if(f.leave)return'train';
 if(R===2){/* Varga holds the city: a last page against him goes to the cellar, however well one is loved */if((S.army>=46||l>=55)&&reign()==='cellar')return'cellar';if(S.trust>=72&&S.cred>=64)return'paper';if(f.hollin&&S.cred>=66)return'record';return S.army>=46||l>=55?reign():S.trust>=60?'wren':'grey'}
 if(l>=(R===1?48:R===3?62:55))return'loyal';const q=R===3?5:0;
 if(l<42+q&&S.trust>=68-q&&S.cred>=60)return'paper';if(l<42+q&&S.trust>=55-q&&S.cred<60)return'wren';
 if(f.hollin&&S.cred>=66)return'record';if(S.army>=(R===3?62:52))return reign();return'grey'}
function nextDay(){S.held=S.drawer;S.drawer=null;S.day++;S.phase='morning';S.clock=360;S.placed=[];S.jobs=[];S.checks=0;S.res=null;S.paused=false;S.parcel=true;if(FORWARD){/* a paper that obeys is rescued once, and then owes */S.lent=0;if(!S.loan&&S.money<-15&&S.loyalty>=50&&S.susp<25){S.money+=BAL.loan;S.loan=1;S.lent=1;S.trust=clamp(S.trust-8)}S.debt=S.money<-5?1:0;if(S.day===8)S.way=wayOf();if(S.day===15)S.road=roadOf();if(S.day>15&&S.road){const u=S.road;if(u===1){S.loyalty=clamp(S.loyalty+1);S.trust=clamp(S.trust-1)}else if(u===2)S.army=clamp(S.army+2);else{S.workers=clamp(S.workers+2);S.trust=clamp(S.trust+1);S.loyalty=clamp(S.loyalty-1)}}S.ask=null;S.ask=askFor()}const mk=MILACHECK[S.day];S.milaTip=null;if(mk&&S.flags.milaTrust&&(!S.flags.milaLost||S.flags.milaFree)){S.verified[mk]=true;S.milaTip=mk}(S.conseq=S.conseq||[]).push(...live().filter(b=>b[2]).map(b=>[S.day,b[0][1]]));snap()}
/* how the people around you ended up */
function epilogue(end){const f=S.flags,o=[];if(end!=='train')o.push(['jana',S.family<=12?'The lake house is empty. There is a scarf on the fence. You keep the ink-stained letters in the drawer, and you keep the drawer unlocked.':S.family<45?'Jana and Pim come home thin and quiet. Pim asks to see the paper, reads it slowly, and asks what the hard words mean.':'Jana and Pim come home on an ordinary tram. Pim has kept every page you sent. He has corrected one.']);
 o.push(['mila',f.milaLost?'Mila leaves Fort Marrow in the spring. She sends you one card. It has only a comma on it.':f.milaTrust||f.milaFree?'Mila writes the book. You are in chapter four, and she is fair, which is worse and better than kind.':'Mila goes to another newspaper. Now that there is, or was, another newspaper.']);
 o.push(['osk',f.oskByline?'Osk retires with a frame on his wall. It holds one page, one story, and his name, spelled correctly.':'Osk retires on a Friday. Nobody finds his notebooks until much later. They are extraordinary.']);
 o.push(['thale',f.betrayedThale?'Corvin Thale is not mentioned again. You notice how easy that is to do.':end==='train'||f.thaleFriend?'Corvin Thale grows roses in Tarn under another name. Each year a cutting arrives, wrapped in newspaper.':'Corvin Thale explains to the new people how the filing works.']);if(f.soldRoth)o.push(['osk','Nobody ever asks what became of Emil Roth. You find that you had been waiting for somebody to.']);else if(f.hidRoth)o.push(['osk','Emil Roth testifies for two hours and then goes home by tram. He leaves the blanket, folded, between 1908 and 1911.']);else if(PR('rothfound')||PR('veteran'))o.push(['osk','There is a stone for Emil Roth now, below the weir. Somebody leaves boots there, side by side.']);
 if(f.secondPaper)o.push(['mila','The Other Line outlives us both. It still misspells your name, and by now it is on purpose.']);return o}
