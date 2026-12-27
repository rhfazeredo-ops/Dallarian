// Murgash, o bruxo Gor: Seta Sombria, Orbe das Sombras, Dreno de Vida (canaliza), maldição, almas, passo da sombra, forma demoníaca e a árvore de talentos. Só entra em ação quando ele é o herói (BX).
let SOM=[],XPS=[],ALM=[],MAN=[],GTV=[];   // tiros de sombra, explosões, almas, manchas no chão, gotas de vida que voltam
const vb_=v=>String(Math.round(v*10)/10).replace('.',','),orbR=()=>74*(1+.15*tl('ampla')),dreT=()=>3+.5*tl('sede'),dreC=()=>.05*(1+.12*tl('gula'))*(AE()?1.4:1)*poder(),dreM=()=>Math.round((60+7*(S.lv-1))*.085*(tl('graca')?.75:1)),nAlm=()=>4+tl('coro'),demT=()=>14+4*tl('semfim');
if(BX){
HAB=[
{n:'Seta Sombria',nv:1,cd:.74,mn:0,al:275,ic:['tal',82,144],d:()=>'Um dardo de sombra, de longe, que deixa o inimigo apodrecendo. Segure o botão para atacar sem parar.',v:.9},
{n:'Orbe das Sombras',nv:1,cd:7,mn:.17,al:290,ic:['tal',80,144],d:()=>'Arremessa uma bola roxa de energia que explode e fere todos em volta.',v:2.3},
{n:'Dreno de Vida',nv:1,cd:11,mn:.05,al:235,ic:['tal',85,144],d:()=>'Um raio roxo prende o inimigo e puxa a vida dele por '+vb_(dreT())+' s: cura até '+Math.round(vmax()*dreC()*Math.round(dreT()/.4))+' de vida. Gasta '+dreM()+' de mana por segundo enquanto puxa; sem mana, o raio solta. Você leva 25% menos dano nesse tempo. Andar também solta.',v:.34},
{n:'Maldição da Agonia',nv:5,cd:12,mn:.18,al:280,ic:['tal',44,144],d:()=>'Amaldiçoa o inimigo e quem estiver perto por 8 s. A dor cresce com o tempo e, se um cair, a maldição pula para outro.',v:.13},
{n:'Almas Famintas',nv:8,cd:18,mn:.2,al:0,ic:['tal',131,144],d:()=>'Crava o cajado e solta '+nAlm()+' almas que caçam os inimigos por 8 s. Cada mordida cura um pouco.',v:.37},
{n:'Passo da Sombra',nv:12,cd:11,mn:.12,al:0,ic:['tal',74,144],d:()=>'Vira sombra e atravessa tudo na direção em que você anda, sem levar dano. Quem fica no caminho trava de medo.',v:1},
{n:'Forma Demoníaca',nv:20,cd:90,mn:.3,al:0,ic:['tal',90,144],d:()=>'Por '+demT()+' s abre asas de sombra: +30% de dano, 15% menos dano recebido, mais velocidade, e cada Seta Sombria sai em dobro.'}];
TAL=[
{n:'Pacto',c:'#ff5a7a',L:[T_('pele','Couro Marcado',0,0,5,72,0,r=>`+${4*r}% de vida máxima`),T_('bastiao','Pele de Sombra',0,2,3,38,0,r=>`-${3*r}% de dano recebido`),T_('gula','Gula',1,0,3,129,0,r=>`O Dreno de Vida cura ${12*r}% a mais`),T_('sede','Fio Longo',1,2,2,39,0,r=>`O Dreno de Vida dura +${vb_(.5*r)} s`),T_('laco','Laço de Sangue',2,0,2,134,'gula',r=>`Cada Seta Sombria que acerta devolve ${r}% da sua vida`),T_('garras','Raio Partido',2,2,1,122,'sede',r=>'O Dreno de Vida puxa também de mais um inimigo perto do alvo'),T_('casca','Vida de Sobra',3,0,1,37,'laco',r=>'Vida que o Dreno puxar a mais vira um escudo, até 25% da sua vida'),T_('leao','Pacto Final',4,1,1,40,0,r=>'Se fosse cair, você se levanta na hora com 35% da vida. Uma vez a cada 3 minutos')]},
{n:'Maldição',c:'#b46cff',L:[T_('braco','Mão Pesada',0,0,5,6,0,r=>`+${3*r}% de dano`),T_('certeiro','Olho Amarelo',0,2,5,79,0,r=>`+${2*r}% de chance de crítico`),T_('podre','Podridão',1,0,3,133,0,r=>`A corrupção e a Maldição doem ${20*r}% mais`),T_('furia','Raiva dos Mortos',1,2,2,130,'certeiro',r=>`Críticos causam +${25*r}% de dano`),T_('pesado','Peso da Sombra',2,0,3,83,0,r=>`+${10*r}% de dano do Orbe, da Maldição e do Passo`),T_('salto','Passo Veloz',2,2,2,55,0,r=>`O Passo da Sombra recarrega ${2*r} s mais rápido e fere ${20*r}% mais`),T_('julgamento','Estouro Sombrio',3,0,1,75,'podre',r=>'A Seta Sombria tem 15% de chance de explodir em volta do alvo (60% do dano)'),T_('executor','Última Dor',4,1,1,62,0,r=>'Inimigos com menos de 25% da vida levam +50% de dano')]},
{n:'Almas',c:'#4ad8e8',L:[T_('devocao','Poço Escuro',0,0,5,84,0,r=>`+${5*r}% de mana máxima`),T_('luz','Voz dos Mortos',0,2,3,76,0,r=>`+${6*r}% de força nas habilidades (dano e cura)`),T_('ampla','Orbe Maior',1,0,2,81,0,r=>`O Orbe das Sombras explode ${15*r}% mais longe`),T_('rapida','Reza Torta',1,2,3,89,0,r=>`As habilidades recarregam ${11*r}% mais rápido`),T_('coro','Coro das Almas',2,0,2,88,'ampla',r=>`As Almas Famintas vêm com mais ${r} alma${r>1?'s':''}`),T_('fe','Colheita',2,1,3,48,0,r=>`Cada inimigo derrotado devolve ${3*r}% da mana`),T_('graca','Cristal Antigo',2,2,1,78,'rapida',r=>'As habilidades gastam 25% menos mana'),T_('semfim','Noite sem Fim',4,1,1,121,0,r=>'A Forma Demoníaca dura +4 s e cada inimigo derrotado nela cura 5% da vida')]}];
for(const k in TALI)delete TALI[k];TAL.forEach((a,i)=>a.L.forEach(t=>{TALI[t.id]=t;t.a=i}));
ANH={2:[0,[0,.1,.2],9,.2],3:[5,[0,.09,.2,.32,.42,.56],.66,.33],4:[11,[0,.1,.22,.34,.46],.6,.3],5:[16,[0,.07,.14],.42,0],6:[19,[0,.14,.28,.5,.74],1.0,.32]};
const CS=['#f4dcff','#b45cff','#5a1e96'],mao=(k=1)=>{const[vx,vy]=DV[P.d];return[P.x+vx*26*k,P.y-38+vy*15*k]};
const RS=[[28,10,50],[60,18,106],[100,34,172],[142,62,224],[184,108,255],[234,204,255]],{FP,FM_,XP,XG,PUF,BOLA}=fogoKit(RS);
const poe=(F,f,x,y,p=1)=>g.drawImage(F.c,(((f%F.n)+F.n)%F.n)*F.w,0,F.w,F.h,Math.round(x-F.w/2),Math.round(y-(p?F.h:F.h/2)),F.w,F.h);
const cinza=(x,y,n,v=100,z=16)=>{for(let i=0;i<n;i++)pt(x+rnd(-6,6),y+rnd(-4,4),rnd(2,z*2),CS[i%3],v)};
const cura_=(h,q=1)=>{h=Math.round(h);if(h<1||P.st==='cai'||P.hp<=0)return;const s=P.hp+h-vmax();P.hp=Math.min(vmax(),P.hp+h);if(q)num(P.x+rnd(-6,6),P.y-62,'+'+h,'#8ef0a0');hud();return Math.max(0,s)};
const chupa_=(m,n=5)=>{for(let i=0;i<n;i++)GTV.push({x:m.x+rnd(-10,10),y:m.y-20+rnd(-12,12),vx:rnd(-80,80),vy:rnd(-100,20),t:-i*.03})};
// ---------- regras ----------
// corrupção: m.co = tempo que falta; maldição: m.mj = tempo, cresce até 2x
const corrompe=(m,t=4)=>{if(m.hp>0){m.co=Math.max(m.co||0,t);if(!(m.ck>0))m.ck=.8}};
const amald=m=>{if(m.hp>0){m.mj=8;m.mk=.7;cinza(m.x,m.y,8,70)}};
const estoura=(x,y,R,k,ex={})=>{XPS.push({x,y,t:0,G:ex.G,q:R/84});tr=Math.max(tr,ex.G?8:4);som_(ex.G?62:110,ex.G?.55:.28,ex.G?.26:.13,'square',.45);if(ex.G)som_(170,.5,.12,'sine',.35);cinza(x,y,ex.G?26:12,ex.G?200:140,14);for(const m of mobsPerto({x,y},R))if(m!==ex.fora){const a=Math.atan2(m.y-y,m.x-x),z=ex.f||0;fere(m,k,Math.cos(a)*z,Math.sin(a)*z*.75);corrompe(m);if(ex.at)atorda(m,ex.at)}if(MAN.length<12)MAN.push({x,y,R:R*.62,t:0})};
const seta_=(al,da=0,k=1)=>{const[x,y]=mao(),[vx,vy]=DV[P.d];SOM.push({x,y,al,a:(al?Math.atan2(al.y-20-y,al.x-x):Math.atan2(vy*.82,vx))+da,v:455,m:.64,t:0,R:[],k:HAB[0].v*k})};
tiroBase=()=>{const al=P.al&&P.al.hp>0?P.al:null,[x,y]=mao();P.nat=(P.nat||0)+1;if(P.av>0){seta_(al,-.16,.65);seta_(al,.16,.65)}else seta_(al);cinza(x,y+30,4,60,18);som_(210,.18,.09,'sawtooth',1.6);som_(520,.12,.05,'sine',.5)};
magia1=()=>{const al=P.al&&P.al.hp>0?P.al:null,[x,y]=mao(),[vx,vy]=DV[P.d];SOM.push({b:1,x,y,al,a:al?Math.atan2(al.y-16-y,al.x-x):Math.atan2(vy*.82,vx),v:300,m:1,t:0,R:[]});tr=4;som_(90,.6,.2,'sawtooth',.55);som_(260,.4,.1,'sine',.4);cinza(x,y+30,14,130,20)};
const solta=()=>{P.dr=null;P.esr=null};
habComeca=(b,al)=>{P.al=al;
 if(b===2){if(!al){P.st='idle';P.t=0;P.cd[2]=.4;P.mp=Math.min(mmax(),P.mp+custo(2));diz('Nenhum inimigo perto para drenar','#d8a8ff');hud();return}P.dr={m:al,t:dreT(),k:.05,mv:0};som_(140,.4,.1,'sawtooth',1.6)}
 if(b===3)som_(120,.9,.13,'sawtooth',.6);if(b===4)som_(82,.8,.16,'square',.7);
 if(b===5){let x=P.mx||DV[P.d][0],y=P.my||DV[P.d][1];const h=Math.hypot(x,y)||1;P.dj={x:x/h,y:y/h,ja:new Set()};P.d=dirDe(x,y);som_(300,.4,.1,'sine',.4);som_(90,.5,.12,'sawtooth',1.4);cinza(P.x,P.y,18,120,26);tr=2}
 if(b===6)[98,147,196,233,294].forEach((f,i)=>setTimeout(()=>som_(f,.8,.09,'sawtooth',1),i*110))};
habEfeito=b=>{
 if(b===2&&P.dr){P.esr={t:P.dr.t,r:.75};som_(110,dreT(),.09,'sawtooth',1.15)}
 if(b===3){const a=P.al&&P.al.hp>0?P.al:{x:P.x+DV[P.d][0]*110,y:P.y+DV[P.d][1]*84};XPS.push({x:a.x,y:a.y,t:.1,q:.45});efx('anel',a.x,a.y,20,1);som_(180,.7,.12,'square',.4);for(const m of mobsPerto(a,88))amald(m)}
 if(b===4){const n=nAlm();tr=6;efx('anel',P.x,P.y,18,1);MAN.push({x:P.x,y:P.y,R:52,t:0});som_(66,.6,.22,'square',.5);for(let i=0;i<n;i++){const a=i*TAU/n;ALM.push({x:P.x+Math.cos(a)*16,y:P.y-22+Math.sin(a)*12,a,v:90,t:0,k:0,n:0,i})}[330,392,466].forEach((f,i)=>setTimeout(()=>som_(f,.6,.05,'sine',.7),i*90))}
 if(b===6){P.av=P.avm=demT();P.km=S.st.k;estoura(P.x,P.y,110,1.2*poder(),{G:1,f:260,at:.6});efx('raio',P.x,P.y,10);cinza(P.x,P.y,40,160,40)}};
aoAcertar=()=>{};aoApanhar=()=>{};
const alvo2=m=>{let q=110,r=null;for(const o of MB)if(o!==m&&o.hp>0&&dist(o,m)<q&&(o.st!=='para'||o.hp<o.mhp)){q=dist(o,m);r=o}return r};
const atkB=habAtk;habAtk=dt=>{
 if(P.s===2){if(!P.h&&P.t>ANH[2][3]){P.h=1;habEfeito(2)}const D=P.dr;if(!D){P.st='idle';P.t=0;return}
  if(AL()&&D.m.hp<=0&&D.ult!==D.m){D.ult=D.m;cinza(D.m.x,D.m.y,18,90,40);for(let i=0;i<2&&ALM.length<14;i++)ALM.push({x:D.m.x+(i?10:-10),y:D.m.y-24,a:-1.57+(i?.8:-.8),v:60,t:.3,k:.5,n:0,i:ALM.length});som_(196,.7,.08,'sine',.6)}
  if(D.m.hp<=0||dist(D.m,P)>280){const o=alvo2(D.m)||MB.filter(m=>m.hp>0&&m.st!=='para'&&dist(m,P)<220).sort((a,b)=>dist(a,P)-dist(b,P))[0];if(o&&dist(o,P)<280)D.m=o;else{solta();P.st='idle';P.t=0;return}}
  if(P.mx||P.my)D.mv+=dt;else D.mv=0;if(P.t<ANH[2][3])return;if(D.mv>.18){solta();P.st='idle';P.t=0;return}
  P.d=dirDe(D.m.x-P.x,D.m.y-P.y);D.t-=dt;D.k-=dt;P.fora=0;P.mp-=dreM()*dt;if(P.mp<=0){P.mp=0;hud();diz('Acabou a mana: o dreno soltou','#8cb8ff');solta();P.st='idle';P.t=0;return}if(P.esr)P.esr.t=D.t;tr=Math.max(tr,1);
  D.o=tl('garras')?alvo2(D.m):null;if(D.k<=0){D.k=.4;hud();fere(D.m,HAB[2].v*poder(),0,0);D.m.at=Math.max(D.m.at||0,D.m.B.ch?0:.25);chupa_(D.m,4);if(D.o){fere(D.o,HAB[2].v*.6*poder(),0,0);chupa_(D.o,2)}const s=cura_(vmax()*dreC()*(D.o?1.25:1));if(s&&tl('casca')){const mx=vmax()*.25,v=Math.min(mx,(P.esc?P.esc.v:0)+s);P.esc={v,m:mx,t:8};hud()}som_(rnd(180,230),.22,.05,'sine',.6)}
  if(D.t<=0){solta();P.st='idle';P.t=0}return}
 if(P.s===5){P.inv=Math.max(P.inv,.2);const v=560*dt,x=P.dj.x*v,y=P.dj.y*v*.82;P.rt=(P.rt||0)-dt;if(P.rt<0){P.rt=.04;RAS.push({x:P.x,y:P.y,d:P.d,q:habQuadro(),t:0})}if(livre(P.x+x,P.y+y)){P.x+=x;P.y+=y}else if(livre(P.x+x,P.y))P.x+=x;else if(livre(P.x,P.y+y))P.y+=y;for(let i=0;i<2;i++)FX.push({k:'f',x:P.x+rnd(-14,14),y:P.y-rnd(4,44),vx:0,vy:-14,t:0,m:.5,c:CS,s:4});
  for(const m of mobsPerto(P,36))if(!P.dj.ja.has(m)){P.dj.ja.add(m);fere(m,HAB[5].v*forca(5),P.dj.x*40,P.dj.y*30);corrompe(m);atorda(m,1.2);num(m.x,m.y-60,'medo','#d8a8ff')}
  if(P.t>ANH[5][2]){P.st='idle';P.t=0;P.dj=null;cinza(P.x,P.y,16,110,26);efx('anel',P.x,P.y,24,1)}return}
 atkB(dt)};
habQuadro=(q=>()=>P.s===2?(P.t<.1?0:P.t<.2?1:2+[0,1,0,2][Math.floor(P.t*9)%4]):q())(habQuadro);
limpaHab=()=>{EFX=[];MS=[];RAS=[];SOM=[];XPS=[];ALM=[];MAN=[];GTV=[];P.dj=null;solta()};leaoLuz=()=>{};
const updB=habUpd;habUpd=dt=>{updB(dt);if(P.dr&&!(P.st==='atk'&&P.s===2))solta();
 for(const m of MB){if(m.co>0){if(m.hp<=0)m.co=0;else{m.co-=dt;m.ck-=dt;if(m.ck<=0){m.ck=1;fere(m,.06*(1+.2*tl('podre')),0,0);pt(m.x,m.y,22,'#b45cff',40)}}}
  if(m.mj>0){if(m.hp<=0){const o=alvo2(m);if(o&&!(o.mj>0)){o.mj=Math.max(4,m.mj);o.mk=.6;chupa_({x:m.x,y:m.y},0);for(let i=1;i<9;i++)FX.push({k:'f',x:m.x+(o.x-m.x)*i/9,y:m.y-20+(o.y-m.y)*i/9-Math.sin(i/9*3.14)*16,vx:0,vy:-6,t:-i*.02,m:.5,c:CS,s:4})}m.mj=0}else{m.mj-=dt;m.mk-=dt;if(m.mk<=0){m.mk=.8;fere(m,HAB[3].v*forca(3)*(1+.2*tl('podre'))*(1+(8-m.mj)/8),0,0);cinza(m.x,m.y,2,40,18)}}}}
 if(tl('semfim')&&P.av>0&&S.st.k>(P.km||0))cura_(vmax()*.05*(S.st.k-P.km));P.km=S.st.k;
 for(const f of SOM){f.t+=dt;if(f.al&&f.al.hp<=0)f.al=null;if(f.al&&f.t>.06){let d=Math.atan2(f.al.y-18-f.y,f.al.x-f.x)-f.a;d=Math.atan2(Math.sin(d),Math.cos(d));f.a+=lim(d,-7*dt,7*dt)}f.R.push([f.x,f.y]);if(f.R.length>(f.b?10:7))f.R.shift();
  const fim=m=>{const X=m?m.x:f.x,Y=m?m.y:f.y+30;if(f.b){estoura(X,Y,orbR(),HAB[1].v*forca(1),{G:1,f:190,at:.3});hs=.05}else if(m){fere(m,f.k,Math.cos(f.a)*60,Math.sin(f.a)*45);corrompe(m);XPS.push({x:m.x,y:m.y-8,t:.05,q:.2});cinza(m.x,m.y,7,100);som_(160,.14,.09,'square',.5);if(tl('laco'))cura_(vmax()*.01*tl('laco'),0);if(tl('julgamento')&&Math.random()<.15)estoura(m.x,m.y,60,.6*HAB[0].v,{f:80})}else cinza(X,Y,6,70);f.t=9};
  for(let i=0;i<2&&f.t<9;i++){f.x+=Math.cos(f.a)*f.v*dt/2;f.y+=Math.sin(f.a)*f.v*dt/2;for(const m of MB)if(m.hp>0&&Math.hypot(m.x-f.x,m.y-20-f.y)<(f.b?17:11)+m.B.r*.5){fim(m);break}}
  if(f.t<9&&(f.t>f.m||f.t>.05&&!livre(f.x,f.y+34)))fim(null);if(f.t<9&&Math.random()<dt*(f.b?70:36))FX.push({k:'f',x:f.x+rnd(-6,6),y:f.y+rnd(-6,6),vx:0,vy:-16,t:0,m:.5,c:CS,s:f.b?4:2})}SOM=SOM.filter(f=>f.t<9);
 // almas: rodeiam o bruxo até achar alguém, mordem e voltam para outra volta
 for(const a of ALM){a.t+=dt;a.k-=dt;let m=null,q=260;if(a.t>.5&&a.k<=0)for(const o of MB)if(o.hp>0&&(o.st!=='para'||o.hp<o.mhp)&&dist(o,P)<290){const d=Math.hypot(o.x-a.x,o.y-20-a.y)+((a.i+MB.indexOf(o))%3)*40;if(d<q){q=d;m=o}}const w=gt*1.8+a.i*TAU/nAlm(),X=m?m.x:P.x+Math.cos(w)*46,Y=m?m.y-20:P.y-40+Math.sin(w)*22,d=Math.atan2(Y-a.y,X-a.x);let z=d-a.a;z=Math.atan2(Math.sin(z),Math.cos(z));a.a+=lim(z,-8*dt,8*dt);a.v+=((m?300:Math.min(200,Math.hypot(X-a.x,Y-a.y)*5))-a.v)*Math.min(1,dt*5);a.x+=Math.cos(a.a)*a.v*dt;a.y+=Math.sin(a.a)*a.v*dt;
  if(m&&Math.hypot(m.x-a.x,m.y-20-a.y)<15+m.B.r*.4){fere(m,HAB[4].v*forca(4),Math.cos(a.a)*30,Math.sin(a.a)*22);a.k=.75;a.a+=rnd(-1.2,1.2);cura_(vmax()*.01);cinza(m.x,m.y,5,80);som_(rnd(300,380),.12,.05,'sawtooth',.5)}if(Math.random()<dt*24)FX.push({k:'f',x:a.x+rnd(-3,3),y:a.y+rnd(-3,3),vx:0,vy:-8,t:0,m:.45,c:CS,s:3})}ALM=ALM.filter(a=>a.t<8&&P.st!=='cai');
 for(const o of GTV){o.t+=dt;if(o.t<0)continue;const x=P.x-o.x,y=P.y-30-o.y,q=Math.hypot(x,y)||1,a=Math.min(1,o.t*3);o.vx+=(x/q*400*a-o.vx)*Math.min(1,dt*7);o.vy+=(y/q*400*a-o.vy)*Math.min(1,dt*7);o.x+=o.vx*dt;o.y+=o.vy*dt;if(q<13&&o.t>.1)o.t=9}GTV=GTV.filter(o=>o.t<1.3);
 for(const e of XPS)e.t+=dt;XPS=XPS.filter(e=>e.t<.46);for(const b of MAN)b.t+=dt;MAN=MAN.filter(b=>b.t<2.4);
 if(P.av>0&&P.st!=='cai'&&Math.random()<dt*34)FX.push({k:'f',x:P.x+rnd(-34,34),y:P.y-altoAv()-rnd(4,66),vx:0,vy:-26,t:0,m:.7,c:CS,s:3})};
// ---------- desenho ----------
const tiroS=f=>{const x=f.x-cx,y=f.y-cy,c=Math.cos(f.a),s=Math.sin(f.a);for(let i=0;i<f.R.length;i++){const[a,b]=f.R[i],k=1-i/f.R.length;if(f.b)poe(PUF,2+Math.floor(k*5),a-cx,b-cy,0);else{const r=1.4+4.6*(1-k);for(const[co,e]of[['#3c1270',1.35],['#8a3ce0',1]]){g.fillStyle=co;const w=Math.round(r*2*e);g.fillRect(Math.round(a-cx-w/2),Math.round(b-cy-w/2),w,w)}}}
 if(f.b){poe(BOLA,Math.floor(gt*18),x,y,0);g.strokeStyle='#f4dcff';g.lineWidth=1.6;for(let j=0;j<2;j++){const a0=gt*9+j*3.1;g.beginPath();for(let i=0;i<=8;i++){const a=a0+i*.28,r=19+Math.sin(gt*30+i*2+j)*3;g.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r*.86)}g.stroke()}return}
 const p=(u,v)=>[x+c*u-s*v,y+s*u+c*v];for(const[co,k]of[['#2a0c52',1.32],['#7a2cd0',1.08],['#b878ff',.74],['#f8ecff',.38]]){g.fillStyle=co;g.beginPath();g.moveTo(...p(13*k,0));g.lineTo(...p(3*k,-6.5*k));g.lineTo(...p(-9*k,-5*k));g.lineTo(...p(-3*k,0));g.lineTo(...p(-9*k,5*k));g.lineTo(...p(3*k,6.5*k));g.closePath();g.fill()}};
// raio do dreno: sai do peito do inimigo e vem até a mão, ondulando, com nós de vida correndo para o bruxo
const fio=(m,k0=1)=>{const[x0,y0]=mao(1.05),X=x0-cx,Y=y0-cy,A=m.x-cx,B_=m.y-22-cy,L=Math.hypot(A-X,B_-Y)||1,nx=-(B_-Y)/L,ny=(A-X)/L,n=Math.max(8,Math.ceil(L/7)),k=Math.min(1,(P.t-.2)*6)*k0,pts=o=>{const r=[];for(let i=0;i<=n;i++){const u=i/n,w=Math.sin(u*Math.PI)*(Math.sin(u*9+gt*13+o)*7+Math.sin(u*21+gt*23+o)*2.4);r.push([X+(A-X)*u+nx*w,Y+(B_-Y)*u+ny*w])}return r},tr_=(p,c,w,a)=>{g.globalAlpha=a;g.strokeStyle=c;g.lineWidth=w*k;g.beginPath();p.forEach(q=>g.lineTo(...q));g.stroke()};g.lineCap=g.lineJoin='round';const P0=pts(0);tr_(P0,'#3c1270',15,.45);tr_(P0,'#7a2cd0',9,.85);tr_(P0,'#c88cff',4.6,1);tr_(P0,'#fbf0ff',1.8,1);tr_(pts(2.4),'#a45cff',2.4,.8);tr_(pts(4.6),'#ff7ad8',1.8,.7);g.lineCap='butt';
 g.globalAlpha=1;for(let i=0;i<5;i++){const u=1-((gt*1.25+i/5)%1),q=P0[Math.round(u*n)];for(const[c,r]of[['#5a1e96',5.4],['#ff8ae0',4],['#fff0fb',2]]){g.fillStyle=c;const w=Math.round(r*2*k*k0);g.fillRect(Math.round(q[0]-w/2),Math.round(q[1]-w/2),w,w)}}
 poe(FM_,Math.floor(gt*14),X,Y+12);g.globalAlpha=.5+.2*Math.sin(gt*16);g.fillStyle='#8a3ce0';g.beginPath();g.ellipse(A,B_,15*k,18*k,0,0,TAU);g.fill();g.globalAlpha=1};
const costasB=()=>P.d>2&&P.d<6,dreno=()=>{const D=P.dr;if(!D||P.t<.2||P.st!=='atk')return;if(D.o&&D.o.hp>0)fio(D.o,.65);if(D.m.hp>0)fio(D.m)};
// caveirinha de pixel das almas
const CAV=['.1111111.','111111111','112211221','122211222','112211221','111121111','.1111111.','..1.1.1..'],caveira=(x,y,e=2,vira=0)=>{x=Math.round(x-9*e/2);y=Math.round(y-4*e);for(let j=0;j<8;j++)for(let i=0;i<9;i++){const c=CAV[j][vira?8-i:i];if(c==='.')continue;g.fillStyle=c==='1'?(j<2||i<2?'#f8ecff':'#d0a8f4'):'#3c1270';g.fillRect(x+i*e,y+j*e,e,e)}};
const sigilo=(x,y,R,a,al)=>{const p=(r,q)=>[x+Math.cos(q)*r,y+Math.sin(q)*r*.66];for(const[c,w]of[['#3c1270',4],['#b46cff',1.7]]){g.globalAlpha=al;g.strokeStyle=c;g.lineWidth=w;g.beginPath();for(const r of[R,R*.8]){g.moveTo(x+r,y);g.ellipse(x,y,r,r*.66,0,0,TAU)}for(let i=0;i<=5;i++){const v=p(R*.8,a+i*2*TAU/5);i?g.lineTo(...v):g.moveTo(...v)}for(let i=0;i<10;i++){const q=-a+i*TAU/10;g.moveTo(...p(R*.84,q));g.lineTo(...p(R*.96,q+.1))}g.stroke()}g.globalAlpha=1};
const chaoB=desHabChao;desHabChao=()=>{
 for(const b of MAN){const k=b.t<1.6?1:(2.4-b.t)/.8,x=b.x-cx,y=b.y-cy;g.globalAlpha=.45*k;g.fillStyle='#1c0c30';g.beginPath();for(let i=0;i<14;i++){const a=i*TAU/14,r=b.R*(i%2?1:.82);g.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r*.64)}g.closePath();g.fill();g.globalAlpha=1;if(b.R===52)sigilo(x,y,52*Math.min(1,b.t*6),b.t*1.4,.9*k)}
 if(P.av>0&&!P.fan)sigilo(P.x-cx,P.y-cy,42,gt*.7,.75*Math.min(1,P.av));
 for(const m of MB)if(m.mj>0&&m.hp>0)sigilo(m.x-cx,m.y-cy,(m.B.g||m.B.ch?34:20)+m.B.r*.4,-gt*1.6,Math.min(.85,m.mj));
 for(const f of SOM){g.fillStyle=f.b?'rgba(150,70,240,.36)':'rgba(150,70,240,.24)';g.beginPath();g.ellipse(f.x-cx,f.y-cy+34,f.b?21:9,f.b?11:4,0,0,TAU);g.fill()}
 chaoB();if(costasB()){dreno();for(const f of SOM)if(f.t<.12)tiroS(f)}};
const arB=desHabAr;desHabAr=()=>{arB();
 for(const m of MB)if(m.hp>0){const G=m.B.ch||m.B.g,h=G?96:58;if(m.co>0)for(let i=0;i<2;i++)poe(G?FM_:FP,Math.floor(gt*12)+i*4,m.x-cx+(i?1:-1)*(G?18:8),m.y-cy-(i?8:14));if(m.mj>0)caveira(m.x-cx,m.y-cy-h-2+Math.sin(gt*4)*2,G?2:1)}
 if(!costasB())dreno();for(const f of SOM)if(!(costasB()&&f.t<.12))tiroS(f);
 for(const a of ALM){const v=a.t>7?Math.floor(gt*12)%2:1;if(!v)continue;const x=a.x-cx,y=a.y-cy;for(let i=5;i>0;i--){const w=12-i*2,X=Math.round(x-Math.cos(a.a)*i*6-w/2),Y=Math.round(y-Math.sin(a.a)*i*6+Math.sin(gt*14+i)*2-w/2);g.globalAlpha=.75-i*.1;g.fillStyle=i>3?'#3c1270':'#7a2cd0';g.fillRect(X,Y,w,w)}g.globalAlpha=1;poe(FM_,Math.floor(gt*14)+a.i*3,x,y+9);caveira(x,y,2,Math.cos(a.a)>0)}
 for(const o of GTV)if(o.t>=0){const x=Math.round(o.x-cx),y=Math.round(o.y-cy);g.fillStyle='#3c1270';g.fillRect(x-3,y-3,7,7);g.fillStyle='#e060d0';g.fillRect(x-2,y-2,5,5);g.fillStyle='#ffe0fa';g.fillRect(x-1,y-2,2,2)}
 for(const e of XPS){const F=e.G||e.q>.5?XG:XP,f=Math.floor(e.t/.46*F.n);if(f<F.n){const z=e.G?Math.max(1,Math.min(1.25,1.1*e.q+.1)):e.q<.3?.7:e.q>.5?.85:1,w=Math.round(F.w*z),h=Math.round(F.h*z);g.globalAlpha=e.t<.1?.9:Math.max(.35,.85-(e.t-.1)*1.8);g.drawImage(F.c,f*F.w,0,F.w,F.h,Math.round(e.x-cx-w/2),Math.round(e.y-cy-10-h*.56),w,h);g.globalAlpha=1}}};
}
