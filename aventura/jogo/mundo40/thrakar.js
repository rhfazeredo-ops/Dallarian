// Thrakar, o guerreiro Gor da fúria: espadão, pisão que atordoa, golpe que suga vida, e árvore de talentos. Só entra em ação quando ele é o herói (GU).
let RACH=[],GOT=[];   // rachaduras no chão, gotas de vida que voltam para ele
const sugaP=()=>(.12+.03*tl('sede'))*(AE()?1.6:1),pisT=()=>2+.5*tl('pisao'),pisR=()=>88*(1+.15*tl('alcance')),urrT=()=>8+2*tl('urro'),furT=()=>14+5*tl('frenesi'),virg=v=>String(Math.round(v*10)/10).replace('.',',');
if(GU){
HAB=[
{n:'Espadão',nv:1,cd:.72,mn:0,al:120,ic:['hab2',27,30],d:()=>'Corte largo que acerta todos à frente. Cada acerto enche um pouco a fúria. Segure o botão para bater sem parar.',v:1},
{n:'Punho Gor',nv:1,cd:11,mn:.16,al:120,ic:['hab2',28,30],d:()=>'Soca o chão e racha a terra: fere pouco, mas atordoa quem estiver em volta por '+virg(pisT())+' s.',v:.9},
{n:'Golpe Sedento',nv:1,cd:8,mn:.14,al:120,ic:['hab2',29,30],d:()=>'Corte vermelho que suga o sangue: '+Math.round(sugaP()*100)+'% do dano causado vira vida sua.',v:2},
{n:'Salto Esmagador',nv:5,cd:11,mn:.18,al:270,ic:['tal',136,144],d:()=>'Salta sobre o inimigo e desce o espadão. Fere e atordoa em volta por 0,8 s.',v:2.2},
{n:'Urro de Guerra',nv:8,cd:18,mn:.15,al:0,ic:['hab_thr',0,1],d:()=>'Assusta quem está perto. Por '+urrT()+' s você causa 15% mais dano e leva 30% menos.'},
{n:'Redemoinho',nv:12,cd:12,mn:.2,al:0,ic:['tal',28,144],d:()=>'Gira com o espadão por 1,7 s, cortando tudo em volta. Dá para andar enquanto gira.',v:.6},
{n:'Fúria de Sangue',nv:20,cd:90,mn:.3,al:0,ic:['tal',130,144],d:()=>'Por '+furT()+' s: +30% de dano, mais velocidade, alcance maior, e cada espadada devolve 2% da sua vida.'}];
TAL=[
{n:'Fúria',c:'#ff7a4a',L:[T_('braco','Braço de Gor',0,0,5,21,0,r=>`+${3*r}% de dano`),T_('certeiro','Olho em Brasa',0,2,5,43,0,r=>`+${2*r}% de chance de crítico`),T_('sangria','Corte Fundo',1,0,3,27,0,r=>`O Espadão abre feridas: ${25*r}% do dano a mais em 4 s`),T_('furia','Raiva Antiga',1,2,2,131,'certeiro',r=>`Críticos causam +${25*r}% de dano`),T_('pesado','Lâmina Pesada',2,0,3,24,'sangria',r=>`+${10*r}% de dano do Punho, do Salto e do Redemoinho`),T_('salto','Vento de Aço',2,2,2,26,0,r=>`O Redemoinho recarrega ${2*r} s mais rápido e bate ${20*r}% mais forte`),T_('terceira','Terceiro Corte',3,0,1,23,'pesado',r=>'A cada três espadadas, uma causa o dobro de dano'),T_('executor','Sem Piedade',4,1,1,62,0,r=>'Inimigos com menos de 25% da vida levam +50% de dano')]},
{n:'Sangue',c:'#ff5468',L:[T_('sede','Lâmina Sedenta',0,0,3,39,0,r=>`O Golpe Sedento suga ${12+3*r}% do dano, em vez de 12%`),T_('luz','Sangue Quente',0,2,3,37,0,r=>`+${6*r}% de força nas habilidades`),T_('vampiro','Gosto de Sangue',1,0,2,129,'sede',r=>`Cada espadada que acerta devolve ${r}% da sua vida`),T_('fervor','Sangue Fervendo',1,2,3,47,0,r=>`Com menos da metade da vida, você causa +${8*r}% de dano`),T_('rapida','Fôlego de Guerra',2,0,3,42,0,r=>`As habilidades recarregam ${11*r}% mais rápido`),T_('fe','Troféu',2,2,3,134,0,r=>`Cada inimigo derrotado devolve ${3*r}% da fúria`),T_('banho','Banho de Sangue',3,0,1,135,'vampiro',r=>'O Golpe Sedento acerta todos em volta, não só à frente'),T_('frenesi','Frenesi',4,1,1,44,0,r=>'A Fúria de Sangue dura +5 s, e cada inimigo derrotado nela libera o Redemoinho na hora')]},
{n:'Pedra',c:'#e0b060',L:[T_('pele','Couro de Gor',0,0,5,36,0,r=>`+${4*r}% de vida máxima`),T_('devocao','Peito Cheio',0,1,3,41,0,r=>`+${5*r}% de fúria máxima`),T_('bastiao','Pele Grossa',0,2,3,38,0,r=>`-${3*r}% de dano recebido`),T_('pisao','Terra Rachada',1,0,2,140,0,r=>`O Punho Gor atordoa por +${virg(.5*r)} s`),T_('alcance','Pedras Soltas',1,2,2,141,0,r=>`O Punho Gor alcança ${15*r}% mais longe`),T_('urro','Bandeira Rubra',2,0,2,143,0,r=>`O Urro de Guerra dura +${2*r} s`),T_('graca','Calma Antes do Golpe',2,2,1,71,'bastiao',r=>'As habilidades gastam 25% menos fúria'),T_('tremor','Segundo Tremor',3,0,1,9,'pisao',r=>'O Punho Gor solta uma segunda onda, mais larga'),T_('leao','Hoje Não',4,1,1,40,0,r=>'Se fosse cair, você se levanta na hora com 35% da vida. Uma vez a cada 3 minutos')]}];
for(const k in TALI)delete TALI[k];TAL.forEach((a,i)=>a.L.forEach(t=>{TALI[t.id]=t;t.a=i}));
ANH={2:[0,[0,.1,.2,.27,.35],.54,.25],3:[5,[0,.1,.2,.32,.42,.54],.7,.43],4:[11,[0,.1,.24,.36,.5],.74,.26],5:[16,[0,.05,.1],1.7,9],6:[19,[0,.16,.32,.5,.72],1.0,.34]};
multDano=()=>(P.ur>0?1.15:1)*(P.hp<vmax()*.5?1+.08*tl('fervor'):1);
const racha=(x,y,R,n=9)=>{const L=[];for(let i=0;i<n;i++){let a=i/n*TAU+rnd(-.25,.25),q=R*rnd(.62,1),px=0,py=0;const l=[[0,0]];for(let k=1;k<=5;k++){a+=rnd(-.42,.42);px+=Math.cos(a)*q/5;py+=Math.sin(a)*q/5*.66;l.push([px,py]);if(k===3&&i%2)L.push([[px,py],[px+Math.cos(a+.8)*q*.22,py+Math.sin(a+.8)*q*.15]])}L.push(l)}RACH.push({x,y,L,t:0,m:2.4})};
const terra=(x,y,n,v=150)=>{for(let i=0;i<n;i++)pt(x+rnd(-16,16),y+rnd(-9,9),3,['#a08468','#6e5244','#d8b48c','#ff9a5a'][i%4],v)};
const ganha=(h,x,y)=>{h=Math.round(h);if(h<1)return;P.hp=Math.min(vmax(),P.hp+h);num(P.x,P.y-64,'+'+h,'#8ef0a0');hud()};
const chupa=m=>{for(let i=0;i<7;i++)GOT.push({x:m.x+rnd(-12,12),y:m.y-20+rnd(-12,12),vx:rnd(-90,90),vy:rnd(-110,20),t:-i*.02})};
const tremeChao=(x,y,R,d,s)=>{racha(x,y,R);efx('anel',x,y,20,1);terra(x,y,26,170);tr=9;hs=.05;som_(70,.5,.26,'square',.4);som_(48,.7,.2,'sine',.6);for(const m of mobsPerto({x,y},R)){const a=Math.atan2(m.y-y,m.x-x);fere(m,d,Math.cos(a)*70,Math.sin(a)*50);atorda(m,s)}};
magia1=()=>{const[vx,vy]=DV[P.d],x=P.x+vx*24,y=P.y+vy*20,f=HAB[1].v*forca(1);tremeChao(x,y,pisR(),f,pisT());if(tl('tremor')){const n=id;setTimeout(()=>{if(id===n&&P.st!=='cai')tremeChao(x,y,pisR()*1.3,f*.6,1)},480)}};
habComeca=(b,al)=>{P.al=al;
 if(b===2)som_(300,.22,.1,'sawtooth',.5);
 if(b===3){let x=al?al.x-P.x:P.mx||DV[P.d][0],y=al?al.y-P.y:P.my||DV[P.d][1];const h=Math.hypot(x,y)||1,q=al?Math.max(0,Math.min(250,h-28)):150;P.dj={x:x/h*q,y:y/h*q*(al?1:.82),k:0};P.d=dirDe(x,y);som_(180,.3,.12,'triangle',2)}
 if(b===4||b===6){som_(110,.8,.2,'sawtooth',.75);som_(82,.9,.16,'square',.7)}
 if(b===5)P.gi=.12};
habEfeito=b=>{
 if(b===2){const[vx,vy]=DV[P.d];let s=0,n=0;for(const m of MB)if(m.hp>0){const ux=m.x-P.x,uy=(m.y-P.y)*1.25,q=Math.hypot(ux,uy)||1;if(q<90+m.B.r&&(tl('banho')||q<26||(ux*vx+uy*vy)/q>-.15)){const a=m.hp;fere(m,HAB[2].v*forca(2),ux/q*110,uy/q*80);s+=a-Math.max(0,m.hp);n++;chupa(m);for(let i=0;i<8;i++)pt(m.x,m.y,18,i%2?'#ff4a3c':'#a01428',130)}}if(n){ganha(Math.max(1,s*sugaP()));tr=6;hs=.06;som_(120,.22,.2,'square',.4);setTimeout(()=>som_(420,.3,.08,'sine',1.4),130)}}
 if(b===3){const x=P.x+DV[P.d][0]*22,y=P.y+DV[P.d][1]*18,f=HAB[3].v*forca(3),n=id;tremeChao(x,y,72,f,.8);if(AL())for(const i of[1,2])setTimeout(()=>{if(id===n&&P.st!=='cai')tremeChao(x,y,72+i*32,f*.45,.5)},i*380)}
 if(b===4){P.ur=urrT();P.esr={t:P.ur,r:.7};efx('anel',P.x,P.y,16,1);tr=6;for(const m of mobsPerto(P,115))atorda(m,1);for(let i=0;i<24;i++)pt(P.x,P.y,30,i%2?'#ff7a4a':'#ffd0a0',190)}
 if(b===6){P.av=P.avm=furT();P.km=S.st.k;efx('anel',P.x,P.y,14,1);efx('raio',P.x,P.y,11);racha(P.x,P.y,70);tr=8;for(const m of mobsPerto(P,110)){const a=Math.atan2(m.y-P.y,m.x-P.x);fere(m,1.2*poder(),Math.cos(a)*260,Math.sin(a)*200);atorda(m,.8)}for(let i=0;i<40;i++)pt(P.x+rnd(-20,20),P.y,rnd(0,60),i%2?'#ff4a3c':'#ffb070',130)}};
const atk0=habAtk;habAtk=dt=>{const b=P.s;
 if(b===3&&P.dj){const k=lim((P.t-.1)/.32,0,1),d=k-P.dj.k;P.dj.k=k;if(d>0){P.inv=Math.max(P.inv,.1);const x=P.dj.x*d,y=P.dj.y*d;if(livre(P.x+x,P.y+y)){P.x+=x;P.y+=y}else if(livre(P.x+x,P.y))P.x+=x;else if(livre(P.x,P.y+y))P.y+=y}}
 if(b===5){const v=165*dt,x=P.mx*v,y=P.my*v*.82;if(livre(P.x+x,P.y+y)){P.x+=x;P.y+=y}else if(livre(P.x+x,P.y))P.x+=x;else if(livre(P.x,P.y+y))P.y+=y;P.d=Math.floor(P.t*22)%8;P.gi-=dt;if(P.gi<=0){P.gi=.28;som_(rnd(210,260),.16,.09,'sawtooth',.5);let n=0;for(const m of mobsPerto(P,76)){const a=Math.atan2(m.y-P.y,m.x-P.x);fere(m,HAB[5].v*forca(5),Math.cos(a+1.1)*70,Math.sin(a+1.1)*50);efx('faisca',m.x,m.y-20,20);n++}if(n){tr=Math.max(tr,4);hs=.02}}if(Math.random()<dt*30)pt(P.x+rnd(-40,40),P.y+rnd(-22,22),2,'#a08468',60);
  if(P.t>ANH[5][2]){P.st='idle';P.t=0;if(P.mx||P.my)P.d=dirDe(P.mx,P.my);efx('anel',P.x,P.y,22,1)}return}
 atk0(dt);if(P.st!=='atk')P.dj=null};
aoAcertar=m=>{efx('faisca',m.x,m.y-20,18);for(let i=0;i<4;i++)pt(m.x,m.y,18,'#d8302c',90);P.mp=Math.min(mmax(),P.mp+mmax()*.04);if(tl('sangria')&&m.hp>0){m.sg=4;m.sgk=.5}const v=tl('vampiro')+(P.av>0?2:0);if(v)P.hp=Math.min(vmax(),P.hp+vmax()*.01*v);hud()};
limpaHab=()=>{EFX=[];MS=[];RAS=[];RACH=[];GOT=[];P.dj=null};
altoAv=()=>P.st==='atk'&&P.s===3&&P.t>.1&&P.t<.42?Math.sin((P.t-.1)/.32*Math.PI)*58:0;asas=()=>{};
const upd2=habUpd;habUpd=dt=>{upd2(dt);for(const r of RACH)r.t+=dt;RACH=RACH.filter(r=>r.t<r.m);
 for(const o of GOT){o.t+=dt;if(o.t<0)continue;const x=P.x-o.x,y=P.y-26-o.y,q=Math.hypot(x,y)||1,a=Math.min(1,o.t*3);o.vx+=(x/q*380*a-o.vx)*Math.min(1,dt*7);o.vy+=(y/q*380*a-o.vy)*Math.min(1,dt*7);o.x+=o.vx*dt;o.y+=o.vy*dt;if(q<13&&o.t>.15)o.t=9}GOT=GOT.filter(o=>o.t<1.3);
 for(const m of MB)if(m.sg>0&&m.hp>0){m.sg-=dt;m.sgk-=dt;if(m.sgk<=0){m.sgk=1;fere(m,.0625*tl('sangria'),0,0);pt(m.x,m.y,16,'#e8483f',40)}}
 if(P.ur>0)P.ur-=dt;if(P.esr&&((P.esr.t-=dt)<=0||P.st==='cai')){P.esr=null;P.ur=0}
 if(P.av>0){if(Math.random()<dt*26)FX.push({k:'p',x:P.x+rnd(-20,20),y:P.y+rnd(-6,8),z:0,vx:0,vy:0,vz:rnd(50,90),t:0,m:.6,c:Math.random()<.5?'#ff4a3c':'#ff9a5a'});if(tl('frenesi')&&S.st.k!==P.km)P.cd[5]=0;P.km=S.st.k}};
const chao2=desHabChao;desHabChao=()=>{for(const r of RACH){const v=Math.min(1,r.t*14),f=lim((r.m-r.t)*2,0,1),q=lim(1-r.t/.9,0,1);for(const l of r.L){const n=Math.max(2,Math.ceil(l.length*v)),p=l.slice(0,n).map(([a,b])=>[r.x+a,r.y+b]);for(let i=0;i<p.length-1;i++){const w=i<1?5:i<3?3:2,s=[p[i],p[i+1]];g.globalAlpha=f*.75;linhaPx(s,w,'#3a2226');if(q>0&&w>2){g.globalAlpha=q;linhaPx(s,w-2,q>.5?'#ffd08a':'#ff7a3c')}}}g.globalAlpha=1}
 if(P.av>0&&!P.fan){const k=Math.min(1,P.av,(P.avm-P.av)*2);g.fillStyle='rgba(255,60,44,'+(.17+.05*Math.sin(gt*7))*k+')';for(const r of[46,32,18]){g.beginPath();g.ellipse(P.x-cx,P.y-cy,r,r*.62,0,0,TAU);g.fill()}}chao2()};
// rastro do redemoinho por cima dele e gotas de sangue no ar
leaoLuz=()=>{if(P.st!=='atk'||P.s!==5)return;const x=Math.round(P.x-cx),y=Math.round(P.y-cy-22),a0=P.t*17;for(let j=0;j<2;j++)for(let i=0;i<22;i++){const a=a0+j*Math.PI-i*.1,k=1-i/22,w=Math.max(2,Math.round(9*k));g.globalAlpha=k*.85;g.fillStyle=i<3?'#fff4e0':i<11?'#ff9a6a':'#d8302c';g.fillRect(Math.round(x+Math.cos(a)*62)-w/2|0,Math.round(y+Math.sin(a)*36)-w/2|0,w,w)}g.globalAlpha=1};
const ar2=desHabAr;desHabAr=()=>{ar2();for(const o of GOT)if(o.t>=0){const x=Math.round(o.x-cx),y=Math.round(o.y-cy);g.fillStyle='#5a0c1c';g.fillRect(x-3,y-3,7,7);g.fillStyle='#ff3c3c';g.fillRect(x-2,y-2,5,5);g.fillStyle='#ffd0c0';g.fillRect(x-1,y-2,2,2)}
 if(P.esr&&!P.fan&&(P.esr.t>1.2||Math.floor(gt*10)%2)){const k=(gt*1.3)%1,r=20+k*22;g.globalAlpha=.55*(1-k);g.strokeStyle='#ff8a4a';g.lineWidth=3;g.beginPath();g.ellipse(Math.round(P.x-cx),Math.round(P.y-cy),r,r*.62,0,0,TAU);g.stroke();g.globalAlpha=1}};
}
