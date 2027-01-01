// Fenric, o druida feral: vira tigre e urso a qualquer hora (as habilidades mudam junto) e, na Fúria da Lua Cheia, lobisomem. Só vale quando ele é o herói (FL).
// P.forma: 0 elfo · 1 tigre · 2 urso · 3 lobisomem. Folhas fen_*: célula 200, 12 colunas x 16 linhas, 24 quadros por direção (0-3 parado, 4-9 corrida, 10-14 patada, 15-19 especial, 20-23 urro).
// Cada roupa pode ter as próprias feras: basta uma linha em FERAS com a arte da roupa.
const FERAS={padrao:['','fen_tigre','fen_urso','fenl'],feral_lobo:['','fen_tigre_lobo','fen_urso_lobo','fenlw'],feral_urso:['','fen_tigre_mel','fen_urso_mel','fenlu'],feral_estrela:['','fen_tigre_estr','fen_urso_estr','fenls'],feral_pantera:['','fen_tigre_pant','fen_urso_pant','fenlp'],feral_gelo:['','fen_tigre_gelo','fen_urso_gelo','fenlx'],feral_luarh:['','fen_tigre_luar','fen_urso_luar','fenlh']},feraDe=i=>(FERAS[HEROI.art[roupa()]]||FERAS.padrao)[i];
const FPE=126,FCOL=n=>[n%12,Math.floor(n/12)];let RISC=[],LUAS=[],PUFO=[],ONDA=[];
if(FL){
const NF=['Elfo','Tigre','Urso','Lobisomem'];
const curF=()=>.055*(1+.15*tl('folego'))*poder(),furF=()=>14+4*tl('lua'),sangD=()=>1.6*(1+.2*tl('sangria')),rugV=()=>vmax()*.3*(1+.15*tl('couro'))*poder();
const BASE=[
{n:'Garras',nv:1,cd:.72,mn:0,al:120,ic:['hab_feral',0,13],d:()=>'Rasga tudo à frente. Como tigre, bate rápido e faz sangrar. Como urso, bate devagar, mais forte e em volta.',v:1},
{n:'Forma de Tigre',nv:1,cd:2,mn:.05,al:0,ic:['hab_feral',1,13],d:()=>'Vira tigre na hora: 25% mais rápido, garras velozes e sangramento. Toque de novo para voltar a ser elfo. As habilidades mudam com a forma.'},
{n:'Forma de Urso',nv:1,cd:2,mn:.05,al:0,ic:['hab_feral',2,13],d:()=>'Vira urso na hora: leva '+Math.round((1-defU())*100)+'% menos dano e bate em volta. Toque de novo para voltar a ser elfo. As habilidades mudam com a forma.'},
null,null,null,
{n:'Fúria da Lua Cheia',nv:20,cd:90,mn:.3,al:0,ic:['hab_feral',12,13],d:()=>'Vira um lobisomem lunar gigante por '+furF()+' s: +30% de dano, 15% menos dano recebido, mais velocidade, cura ao bater, e cada golpe solta uma lua cortante.'}];
const KIT=[[
{n:'Toque da Lua',nv:5,cd:7,mn:.13,al:280,ic:['hab_feral',3,13],d:()=>'Como elfo: um raio de luar cai no inimigo, de longe.',v:2},
{n:'Regeneração',nv:8,cd:15,mn:.2,al:0,ic:['hab_feral',4,13],d:()=>'Como elfo: recupera '+pct(curF()*500)+' da vida em 5 s. Continua curando se você virar fera.'},
{n:'Passo da Fera',nv:12,cd:9,mn:.1,al:0,ic:['hab_feral',5,13],d:()=>'Como elfo: dispara para onde você anda e já termina como tigre. Nada fere você no caminho.',v:1.1}],[
{n:'Bote',nv:5,cd:7,mn:.1,al:260,ic:['hab_feral',6,13],d:()=>'Como tigre: salta em cima do inimigo, de longe, fere e atordoa.',v:1.9},
{n:'Rasgar',nv:8,cd:8,mn:.12,al:120,ic:['hab_feral',7,13],d:()=>'Como tigre: três garras de uma vez. O corte sangra por 6 s.',v:1.1},
{n:'Disparada',nv:12,cd:9,mn:.1,al:0,ic:['hab_feral',8,13],d:()=>'Como tigre: atravessa os inimigos rasgando tudo e enche a estamina de correr.',v:1.3}],[
{n:'Patada Sísmica',nv:5,cd:9,mn:.14,al:0,ic:['hab_feral',9,13],d:()=>'Como urso: fica de pé e desaba no chão. Fere e atordoa todos em volta.',v:2},
{n:'Rugido',nv:8,cd:16,mn:.14,al:0,ic:['hab_feral',10,13],d:()=>'Como urso: empurra todos em volta e ganha um couro que absorve '+Math.round(rugV())+' de dano por 7 s.',v:.6},
{n:'Investida',nv:12,cd:10,mn:.12,al:240,ic:['hab_feral',11,13],d:()=>'Como urso: atropela tudo no caminho e atordoa.',v:1.5}]];KIT[3]=KIT[1];
HAB=[...BASE];HAB.splice(3,3,...KIT[0]);
TAL=[
{n:'Tigre',c:'#ff8a5a',L:[T_('braco','Garras Afiadas',0,0,5,135,0,r=>`+${3*r}% de dano`),T_('certeiro','Olho do Caçador',0,2,5,61,0,r=>`+${2*r}% de chance de crítico`),T_('sangria','Corte Fundo',1,0,3,39,0,r=>`O sangramento do tigre dói ${20*r}% mais`),T_('furia','Presas',1,2,2,128,'certeiro',r=>`Críticos causam +${25*r}% de dano`),T_('pesado','Força Selvagem',2,0,3,132,0,r=>`+${10*r}% de dano das habilidades de fera`),T_('salto','Pés de Veludo',2,2,2,55,0,r=>`Passo, Disparada e Investida recarregam ${2*r} s mais rápido e batem ${20*r}% mais forte`),T_('cacada','Caçada',3,0,1,133,'sangria',r=>'Como tigre, bater em quem sangra devolve 2% da vida'),T_('executor','Golpe Fatal',4,1,1,62,0,r=>'Inimigos com menos de 25% da vida levam +50% de dano')]},
{n:'Urso',c:'#c08aff',L:[T_('pele','Pele Grossa',0,0,5,126,0,r=>`+${4*r}% de vida máxima`),T_('bastiao','Ossos Duros',0,2,3,127,0,r=>`-${3*r}% de dano recebido`),T_('couro','Couro de Inverno',1,0,3,36,0,r=>`O urso leva menos ${3*r}% de dano e o Rugido absorve ${15*r}% a mais`),T_('pata','Pata Pesada',1,2,2,139,0,r=>`As patadas do urso têm ${10*r}% de chance de atordoar`),T_('espinhos','Pelo Eriçado',2,0,2,116,'couro',r=>`Quem bate no couro do Rugido leva ${40*r}% do seu dano de volta`),T_('fe','Fome de Inverno',2,2,3,96,0,r=>`Cada inimigo derrotado devolve ${3*r}% da mana`),T_('tremor','Tremor',3,0,1,140,'espinhos',r=>'A Patada Sísmica alcança 40% mais longe'),T_('leao','Instinto',4,1,1,142,0,r=>'Se fosse cair, você se levanta na hora com 35% da vida. Uma vez a cada 3 minutos')]},
{n:'Lua',c:'#b9a4ff',L:[T_('devocao','Sangue da Lua',0,0,5,125,0,r=>`+${5*r}% de mana máxima`),T_('luz','Marca Prateada',0,2,3,121,0,r=>`+${6*r}% de força nas habilidades (dano, cura e escudo)`),T_('folego','Seiva Viva',1,0,2,114,0,r=>`A Regeneração cura ${15*r}% a mais`),T_('rapida','Reflexos',1,2,3,34,0,r=>`As habilidades recarregam ${11*r}% mais rápido`),T_('instinto','Troca Ágil',2,0,2,99,'folego',r=>`Trocar de forma recupera ${3*r}% da vida (uma vez a cada 6 s)`),T_('graca','Calma da Mata',2,2,1,71,'rapida',r=>'As habilidades gastam 25% menos mana'),T_('luar','Luar Cortante',3,0,1,120,'instinto',r=>'O Toque da Lua cai em até três inimigos'),T_('lua','Noite Longa',4,1,1,115,0,r=>'A Fúria da Lua Cheia dura +4 s e zera a recarga das outras habilidades')]}];
for(const k in TALI)delete TALI[k];TAL.forEach((a,i)=>a.L.forEach(t=>{TALI[t.id]=t;t.a=i}));
const defU=()=>.7-.03*tl('couro');
// ---------- tempos: elfo usa a folha de habilidades; as feras usam a folha delas ----------
const T0={2:[0,[0],.3,9],3:[5,[0,.09,.2,.3,.42,.56],.62,.3],4:[11,[0,.09,.18,.28,.42],.5,.26],5:[16,[0,.09,.18],.36,0],6:[19,[0,.14,.28,.5,.74],1.0,.32]},
T1={...T0,3:[15,[0,.1,.2,.32,.44],.58,.42],4:[10,[0,.08,.16,.24,.34],.46,.2],5:[4,[0],.38,0]},T2={...T0,3:[15,[0,.14,.28,.46,.6],.78,.48],4:[20,[0,.12,.3,.5],.72,.2],5:[4,[0],.5,0]},
T3={...T0,3:[5,[0,.09,.2,.3,.42,.54],.62,.42],4:[0,[0,.08,.16,.26,.36],.5,.24]};const TS=[T0,T1,T2,T3];ANH=T0;
const CDF=[[0,0,0],[0,0,0],[0,0,0],[0,0,0]],pufo=(x,y,n=22)=>{for(let i=0;i<n;i++)pt(x+rnd(-16,16),y+rnd(-6,6),rnd(0,46),['#f0d8ff','#b87ae0','#6a3a92'][i%3],90);for(let i=0;i<9;i++){const a=i*TAU/9;PUFO.push({x:x+Math.cos(a)*10,y:y-24+Math.sin(a)*8,vx:Math.cos(a)*70,vy:Math.sin(a)*46-20,t:0,r:rnd(9,15)})}};
const trocaBotoes=()=>{for(const i of[0,1,2,3,4,5]){const b=BH[i];if(!b)continue;const o=b.b.querySelector('.ic'),n=icoH(HAB[i].ic,parseFloat(o.style.width));o.replaceWith(n);b.b.setAttribute('aria-label',HAB[i].n)}for(const i of[1,2])if(BH[i])BH[i].b.classList.toggle('formaon',P.forma===i)};
const poeForma=(f,q)=>{const de=P.forma;if(de===f&&!q)return;for(let i=0;i<3;i++){CDF[de===3?1:de][i]=gt+P.cd[3+i]}P.forma=f;for(let i=0;i<3;i++){HAB[3+i]=KIT[f][i];P.cd[3+i]=Math.max(0,CDF[f===3?1:f][i]-gt)}HAB[0].cd=[.72,.54,.95,.6][f];ANH=TS[f];spA=f===3&&!EFL.todas()?feraDe(3):HEROI.sp[roupa()];if(!q){if(AL()&&(P.haf||0)<gt){P.haf=gt+4;ONDA.push({k:'chao',x:P.x,y:P.y,t:0,R:110,c:'#e8a0ff'});ONDA.push({k:'chao',x:P.x,y:P.y,t:-.09,R:110,c:'#ffffff'});for(const m of mobsPerto(P,100)){const a=Math.atan2(m.y-P.y,m.x-P.x);fere(m,.9*poder(),Math.cos(a)*200,Math.sin(a)*150);atorda(m,.5)}}pufo(P.x,P.y,f===3?44:22);efx('anel',P.x,P.y,22,1);som_([420,330,150,110][f],.35,.14,f?'sawtooth':'triangle',f===2||f===3?.7:1.4);tr=f>1?5:2;if(tl('instinto')&&(P.tri||0)<gt){P.tri=gt+6;const h=Math.round(vmax()*.03*tl('instinto'));P.hp=Math.min(vmax(),P.hp+h);num(P.x,P.y-64,'+'+h,'#8ef0a0');hud()}}trocaBotoes()};
folhasH=()=>EFL.todas()?[]:[feraDe(1),feraDe(2),feraDe(3),feraDe(3)+'_hab'];viraForma=b=>{if(P.forma===3){diz('A Lua Cheia ainda manda em você','#d8c0ff');return false}poeForma(P.forma===b?0:b);return true};
const bot0=botoesHab;botoesHab=()=>{bot0();trocaBotoes()};
const veste0=veste;veste=async()=>{P.forma??=0;await veste0();if(EFL.todas())return;await Promise.all([1,2].map(i=>img(feraDe(i))).concat([img(feraDe(3)),img(feraDe(3)+'_hab')]));if(P.forma===3)spA=feraDe(3)};
velForma=()=>[1,1.25,.95,1.12][P.forma];defForma=()=>P.forma===2?defU():1;durAtk=()=>[.64,.5,.76,.56][P.forma];
// ---------- golpe ----------
const sangra=(m,k)=>{if(m.hp>0){m.sg=6;m.sgv=Math.max(m.sg>0?m.sgv||0:0,k);m.sgk=Math.min(m.sgk||1,1)}},ff=()=>1+.1*tl('pesado');
const risco=(m,n=3,c='#fff4ff')=>{const a=rnd(-.5,.5)+(Math.random()<.5?.8:2.3);for(let i=0;i<n;i++)RISC.push({x:m.x,y:m.y-20,a,o:(i-(n-1)/2)*8,t:-i*.02,c})};
tiroBase=()=>{const f=P.forma,[vx,vy]=DV[P.d],R=[74,78,92,96][f];P.nat=(P.nat||0)+1;let n=0;som_([260,340,140,160][f],.14,.1,'sawtooth',.6);
 for(const m of MB)if(m.hp>0){const ux=m.x-P.x,uy=(m.y-P.y)*1.25,q=Math.hypot(ux,uy)||1,fr=(ux*vx+uy*vy)/q;if(q<R+m.B.r&&(fr>[-.15,-.1,-.7,-.4][f]||q<24)){n++;const p=[260,170,360,300][f];fere(m,[1,.76,1.28,.95][f],ux/q*p,uy/q*p*.8);risco(m,f===2?4:3,f===3?'#e8e0ff':'#fff');efx('faisca',m.x,m.y-20,20);
  if(f===1){sangra(m,sangD()/6*.45);if(tl('cacada')){P.hp=Math.min(vmax(),P.hp+vmax()*.02);hud()}}if(f===2&&Math.random()<.1*tl('pata'))atorda(m,.9);if(f===3){P.hp=Math.min(vmax(),P.hp+vmax()*.02);hud()}}}
 if(n){hs=f===2?.06:.035;tr=[4,3,7,6][f]}if(f===3)LUAS.push({x:P.x+vx*26,y:P.y+vy*20,a:Math.atan2(vy*.82,vx),t:0,ja:new Set()})};
magia1=()=>{};
const pertoAl=(al,r)=>{const a=Math.atan2(P.y-al.y,P.x-al.x);return[al.x+Math.cos(a)*r,al.y+Math.sin(a)*r]};
habComeca=(b,al)=>{P.al=al;const f=P.forma;P.dj=P.pu=null;
 if(b===5){let x=f===2&&al?al.x-P.x:P.mx||DV[P.d][0],y=f===2&&al?al.y-P.y:P.my||DV[P.d][1];const h=Math.hypot(x,y)||1;P.dj={x:x/h,y:y/h,ja:new Set()};P.d=dirDe(x,y);som_(f===2?95:300,.4,.15,'sawtooth',f===2?.6:1.6);tr=f===2?5:2;if(f===1||f===3)COR.e=1}
 if(b===3&&(f===1||f===3)){let[x,y]=al?pertoAl(al,24+al.B.r*.4):[P.x+DV[P.d][0]*120,P.y+DV[P.d][1]*90];P.pu={x0:P.x,y0:P.y,x,y};som_(240,.4,.13,'sawtooth',1.7)}
 if(b===3&&f===2)som_(80,.5,.16,'sawtooth',1.4);if(b===4&&f===2){som_(75,.8,.24,'sawtooth',.7);som_(110,.7,.16,'square',.6)}
 if(b===6){[196,247,294,392].forEach((q,i)=>setTimeout(()=>som_(q,.7,.1,'sawtooth',1.02),i*140));setTimeout(()=>som_(320,1.1,.13,'triangle',1.25),300)}};
habEfeito=b=>{const f=P.forma;
 if(b===3&&f===0){let L=MB.filter(m=>m.hp>0&&dist(m,P)<290).sort((a,c)=>dist(a,P)-dist(c,P));if(P.al&&P.al.hp>0)L=[P.al,...L.filter(m=>m!==P.al)];L=L.slice(0,tl('luar')?3:1);if(!L.length)L=[{x:P.x+DV[P.d][0]*110,y:P.y+DV[P.d][1]*80}];L.forEach((m,i)=>{ONDA.push({k:'raio',x:m.x,y:m.y,t:0});if(m.B){fere(m,HAB[3].v*forca(3)*(i?.6:1),0,0);atorda(m,.4)}});som_(960,.35,.09,'triangle',.6);tr=4}
 if(b===3&&(f===1||f===3)){tr=6;hs=.05;som_(120,.25,.2,'square',.5);ONDA.push({k:'chao',x:P.x,y:P.y,t:0,R:56,c:'#d8a8f4'});for(const m of mobsPerto(P,46)){fere(m,HAB[3].v*forca(3)*(m===P.al?1:.5),0,0);risco(m,4);atorda(m,m===P.al?1:.5);sangra(m,sangD()/6*.5)}if(AE()&&P.al&&P.al.hp<=0){P.cd[3]=0;num(P.x,P.y-70,'de novo!','#ffb0d0')}}
 if(b===3&&f===2){const R=100*(tl('tremor')?1.4:1);tr=10;hs=.06;som_(60,.5,.28,'square',.5);ONDA.push({k:'racha',x:P.x,y:P.y,t:0,R,s:rnd(0,6)});ONDA.push({k:'chao',x:P.x,y:P.y,t:0,R,c:'#e8c8a0'});for(let i=0;i<30;i++)pt(P.x+rnd(-30,30),P.y+rnd(-16,16),2,i%2?'#a08468':'#d8c0a0',190);for(const m of mobsPerto(P,R)){const a=Math.atan2(m.y-P.y,m.x-P.x);fere(m,HAB[3].v*forca(3)*ff(),Math.cos(a)*150,Math.sin(a)*110);atorda(m,1.3)}}
 if(b===4&&f===0){P.reg={t:5,k:.1};efx('cura',P.x,P.y,13);[440,554,659].forEach((q,i)=>setTimeout(()=>som_(q,.35,.09,'sine',1),i*80));pufo(P.x,P.y,10)}
 if(b===4&&(f===1||f===3)){const[vx,vy]=DV[P.d];som_(300,.2,.16,'sawtooth',.4);tr=5;hs=.05;for(const m of MB)if(m.hp>0){const ux=m.x-P.x,uy=(m.y-P.y)*1.25,q=Math.hypot(ux,uy)||1;if(q<90+m.B.r&&((ux*vx+uy*vy)/q>-.1||q<26)){fere(m,HAB[4].v*forca(4)*ff(),ux/q*120,uy/q*90);risco(m,3);setTimeout(()=>m.hp>0&&risco(m,3),70);sangra(m,sangD()/6*1.2);for(let i=0;i<10;i++)pt(m.x,m.y,20,'#e8385a',120)}}}
 if(b===4&&f===2){const v=rugV();P.esc={v,m:v,t:7};tr=8;for(let i=0;i<3;i++)ONDA.push({k:'chao',x:P.x,y:P.y,t:-i*.12,R:120,c:'#e8d0ff'});for(const m of mobsPerto(P,120)){const a=Math.atan2(m.y-P.y,m.x-P.x);fere(m,HAB[4].v*forca(4),Math.cos(a)*300,Math.sin(a)*220);atorda(m,.5)}hud()}
 if(b===6){P.av=P.avm=furF();if(tl('lua'))for(let i=1;i<6;i++)P.cd[i]=0;poeForma(3);tr=9;ONDA.push({k:'chao',x:P.x,y:P.y,t:0,R:130,c:'#e0d4ff'});for(const m of mobsPerto(P,120)){const a=Math.atan2(m.y-P.y,m.x-P.x);fere(m,1.3*poder(),Math.cos(a)*280,Math.sin(a)*210);atorda(m,.8)}P.st='atk';P.s=6;P.h=1}};
const atkF=habAtk;habAtk=dt=>{const b=P.s,f=P.forma;
 if(b===3&&P.pu){const a=ANH[3],k=lim((P.t-.1)/(a[3]-.1),0,1),X=P.pu.x0+(P.pu.x-P.pu.x0)*k,Y=P.pu.y0+(P.pu.y-P.pu.y0)*k;if(k>0&&k<1){P.inv=Math.max(P.inv,.12);if(livre(X,Y)){P.x=X;P.y=Y}}else if(k>=1&&!P.h&&livre(X,Y)){P.x=X;P.y=Y}}
 atkF(dt);
 if(b===5&&P.st==='atk'&&P.dj&&f===2)for(const m of P.dj.ja)if(!m._iv||m._iv<gt-1){m._iv=gt;atorda(m,1.2)}
 if(P.st!=='atk'){P.pu=null;if(b===5&&f===0)poeForma(1)}};
aoAcertar=()=>{};aoApanhar=()=>{};altoAv=()=>0;asas=()=>{};leaoLuz=()=>{};
altoF=()=>P.st==='atk'&&P.s===3&&P.pu?Math.sin(lim((P.t-.1)/(ANH[3][3]-.1),0,1)*Math.PI)*34:0;
limpaHab=()=>{EFX=[];MS=[];RAS=[];RISC=[];LUAS=[];ONDA=[];PUFO=[];P.dj=P.pu=null};
const updF=habUpd;habUpd=dt=>{updF(dt);
 if(P.forma===3&&!(P.av>0)||P.forma&&(P.st==='cai'||P.fan)){poeForma(0);P.av=0}if(P.forma&&montado)poeForma(0);
 if(P.reg){P.reg.t-=dt;P.reg.k-=dt;if(P.reg.k<=0){P.reg.k=1;const h=Math.round(vmax()*curF());P.hp=Math.min(vmax(),P.hp+h);num(P.x,P.y-64,'+'+h,'#8ef0a0');hud()}if(Math.random()<dt*16)pt(P.x+rnd(-18,18),P.y,rnd(4,44),'#b4f0a0',26);if(P.reg.t<=0||P.st==='cai')P.reg=null}
 for(const m of MB)if(m.sg>0&&m.hp>0){m.sg-=dt;m.sgk-=dt;if(m.sgk<=0){m.sgk=1;fere(m,m.sgv,0,0);for(let i=0;i<4;i++)pt(m.x,m.y,18,'#e0304e',60)}if(m.sg<=0)m.sgv=0}
 for(const l of LUAS){l.t+=dt;l.x+=Math.cos(l.a)*380*dt;l.y+=Math.sin(l.a)*380*dt;for(const m of mobsPerto(l,20))if(!l.ja.has(m)){l.ja.add(m);fere(m,.55*poder(),Math.cos(l.a)*90,Math.sin(l.a)*70);risco(m,2,'#e8e0ff')}}LUAS=LUAS.filter(l=>l.t<.42);
 for(const r of RISC)r.t+=dt;RISC=RISC.filter(r=>r.t<.2);for(const o of ONDA)o.t+=dt;ONDA=ONDA.filter(o=>o.t<(o.k==='racha'?1.6:.45));for(const p of PUFO){p.t+=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vx*=1-3*dt;p.vy*=1-3*dt}PUFO=PUFO.filter(p=>p.t<.42);
 if(P.forma===3&&Math.random()<dt*26)pt(P.x+rnd(-26,26),P.y,rnd(6,86),'#e0d4ff',22)};
// ---------- desenho ----------
const folhaF=()=>P.forma===1||P.forma===2?feraDe(P.forma):'';
const quadF=()=>{if(P.st==='run')return 4+Math.floor(P.t*(correndo()?15:P.forma===1?12:10))%6;if(P.st==='atk'){if(P.s<2){const L=P.forma===2?[.14,.28,.44,.58]:[.12,.25,.34,.43];let i=0;while(i<4&&P.t>=L[i])i++;return 10+i}const A=ANH[P.s];if(P.s===5)return 4+Math.floor(P.t*20)%6;if(P.s===6)return 20+Math.min(3,Math.floor(P.t*5));let i=0;while(i<A[1].length-1&&P.t>=A[1][i+1])i++;return A[0]+i}return Math.floor(gt*4)%4};
const poeF=(n,q,d,x,y)=>{const[c,l]=FCOL(q);if(I[n])g.drawImage(I[n],c*200,(d*2+l)*200,200,200,Math.round(x-cx)-100,Math.round(y-cy)-FPE,200,200)};
desForma=()=>{const n=folhaF();if(!n||P.fan||P.st==='cai')return false;if(P.fl>0&&Math.floor(gt*30)%2)return true;poeF(n,quadF(),P.d,P.x,P.y-altoF());return true};
fantForma=(r,k)=>{const n=folhaF();if(!n)return false;g.globalAlpha=.3*k;poeF(n,4+Math.floor(r.t0*15)%6,r.d,r.x,r.y);return true};
const hh0=heroiHab;heroiHab=(q,d,x,y)=>{const n=folhaF();if(n)poeF(n,quadF(),d,x,y);else if(P.forma===3)hh0(q,d,x,y-altoF());else hh0(q,d,x,y)};
const chaoF=desHabChao;desHabChao=()=>{
 for(const o of ONDA)if(o.t>=0){const x=o.x-cx,y=o.y-cy;if(o.k==='racha'){const v=o.t<1?1:(1.6-o.t)/.6,k=Math.min(1,o.t*9);g.globalAlpha=.8*v;g.strokeStyle='#2c1c24';for(let i=0;i<9;i++){let a=i*TAU/9+o.s,X=x,Y=y;g.lineWidth=4;g.beginPath();g.moveTo(X,Y);for(let j=0;j<4;j++){a+=Math.sin(i*7+j*3+o.s)*.35;X+=Math.cos(a)*o.R*.23*k;Y+=Math.sin(a)*o.R*.23*.67*k;g.lineTo(X,Y);g.lineWidth=4-j}g.stroke()}g.globalAlpha=1}
  if(o.k==='chao'){const k=o.t/.45,R=o.R*(.3+.7*Math.sqrt(k));g.globalAlpha=.8*(1-k);g.strokeStyle=o.c;g.lineWidth=6*(1-k)+2;g.beginPath();g.ellipse(x,y,R,R*.67,0,0,TAU);g.stroke();g.globalAlpha=1}}
 if(P.forma===3&&P.av>0){const k=Math.min(1,P.av,(P.avm-P.av)*2);g.fillStyle='rgba(210,196,255,'+.2*k+')';for(const r of[64,44,26]){g.beginPath();g.ellipse(P.x-cx,P.y-cy,r,r*.62,0,0,TAU);g.fill()}}chaoF()};
const arF=desHabAr;desHabAr=()=>{const e_=P.esc;P.esc=null;arF();P.esc=e_;
 for(const p of PUFO){const k=p.t/.42;g.globalAlpha=.8*(1-k);for(const[c,q]of[['#5a2e80',1],['#a866d4',.72],['#e8c8ff',.38]]){g.fillStyle=c;g.beginPath();g.arc(Math.round(p.x-cx),Math.round(p.y-cy),p.r*q*(1+k*.6),0,TAU);g.fill()}}g.globalAlpha=1;
 for(const r of RISC)if(r.t>=0){const k=r.t/.2,l=30*Math.min(1,k*3),C=Math.cos(r.a),S_=Math.sin(r.a),x=r.x-cx-S_*r.o,y=r.y-cy+C*r.o,w=4*(1-k);for(const[c,q]of[['#7a3a9a',2.2],[r.c,1]]){g.fillStyle=c;g.beginPath();g.moveTo(x-C*l,y-S_*l);g.lineTo(x-S_*w*q,y+C*w*q);g.lineTo(x+C*l,y+S_*l);g.lineTo(x+S_*w*q,y-C*w*q);g.closePath();g.fill()}}
 for(const l of LUAS){const k=1-l.t/.42,x=l.x-cx,y=l.y-cy-26;g.save();g.translate(Math.round(x),Math.round(y));g.rotate(l.a);g.globalAlpha=Math.min(1,k*2);for(const[c,r,q]of[['#6a50c0',25,9],['#cfc0ff',22,7],['#ffffff',20,3]]){g.fillStyle=c;g.beginPath();g.arc(-r*.4,0,r,-1.15,1.15);g.arc(-r*.4-q*1.1,0,r*1.02,1.0,-1.0,true);g.closePath();g.fill()}g.restore()}
 for(const o of ONDA)if(o.k==='raio'){const k=o.t/.45,x=Math.round(o.x-cx),y=Math.round(o.y-cy),a=k<.2?k*5:1-(k-.2)/.8;for(const[w,c,q]of[[30,'#8a78e8',.35],[18,'#c4b0ff',.6],[8,'#ffffff',.95]]){g.globalAlpha=a*q;g.fillStyle=c;g.fillRect(x-w/2,0,w,y);g.beginPath();g.ellipse(x,y,w*.9,w*.5,0,0,TAU);g.fill()}g.globalAlpha=1}
 if(P.esc&&!P.fan&&(P.esc.t>1.2||Math.floor(gt*10)%2)){const x=P.x-cx,y=P.y-cy-24;g.globalAlpha=.5+.15*Math.sin(gt*5);g.strokeStyle='#c89af0';g.lineWidth=3;g.beginPath();g.ellipse(x,y,48,38,0,0,TAU);g.stroke();g.globalAlpha=.13;g.fillStyle='#d8b0ff';g.fill();g.globalAlpha=1}}}
