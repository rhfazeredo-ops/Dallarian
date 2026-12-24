// Ignara, a maga de fogo: Seta de Fogo, Bola de Fogo, Escudo de Fogo, chuva de meteoros, anel, jato, fênix e a árvore de talentos. Só entra em ação quando ela é a heroína (MF).
let FOG=[],EXP=[],MET=[],JAT=[],BRA=[],ANE=null;   // tiros de fogo, explosões, meteoros, jato, brasas no chão, anel de chamas
const vf_=v=>String(Math.round(v*10)/10).replace('.',','),bolR=()=>74*(1+.15*tl('ampla')),anT=()=>7+1.5*tl('brasa'),feT=()=>14+4*tl('semfim'),nMet=()=>5+2*tl('chuva'),AR_=88;
if(MF){
HAB=[
{n:'Seta de Fogo',nv:1,cd:.7,mn:0,al:275,ic:['hab2',12,30],d:()=>'Um dardo de fogo, rápido e de longe, que deixa o inimigo queimando. Segure o botão para atacar sem parar.',v:.9},
{n:'Bola de Fogo',nv:1,cd:7,mn:.17,al:290,ic:['hab2',13,30],d:()=>'Junta as duas chamas e arremessa uma bola que explode, joga longe e incendeia todos em volta.',v:2},
{n:'Escudo de Fogo',nv:1,cd:15,mn:.15,al:0,ic:['hab2',14,30],d:()=>'Chamas giram em volta dela por 7 s: absorvem '+Math.round(escudoV()*.85)+' de dano e queimam quem chega perto.',v:.25},
{n:'Chuva de Meteoros',nv:5,cd:14,mn:.22,al:280,ic:['tal',46,144],d:()=>nMet()+' pedras em chamas caem do céu em volta do inimigo, uma atrás da outra.',v:.95},
{n:'Anel de Chamas',nv:8,cd:18,mn:.18,al:0,ic:['tal',53,144],d:()=>'Uma onda de fogo empurra todos e deixa um anel de chamas por '+vf_(anT())+' s. Quem tenta atravessar queima e trava por um instante.',v:1.2},
{n:'Sopro de Dragão',nv:12,cd:13,mn:.2,al:200,ic:['tal',52,144],d:()=>'Solta um jato de fogo pelas mãos por 1,4 s, que pega todos na frente. Dá para mirar enquanto queima.',v:.36},
{n:'Forma de Fênix',nv:20,cd:90,mn:.3,al:0,ic:['tal',40,144],d:()=>'Abre asas de fogo por '+feT()+' s: +30% de dano, 15% menos dano recebido, mais velocidade, e cada Seta de Fogo explode.'}];
TAL=[
{n:'Chama Protetora',c:'#ffb03a',L:[T_('pele','Pele de Salamandra',0,0,5,36,0,r=>`+${4*r}% de vida máxima`),T_('bastiao','Calor Interno',0,2,3,37,0,r=>`-${3*r}% de dano recebido`),T_('muralha','Escudo Ardente',1,0,3,38,0,r=>`O Escudo de Fogo absorve ${15*r}% a mais e queima ${20*r}% mais forte`),T_('sangue','Sangue Quente',1,2,3,39,0,r=>`Cada inimigo que cai queimando cura ${2*r}% da sua vida`),T_('espinhos','Couraça de Brasas',2,0,2,30,'muralha',r=>`Quem bate no Escudo de Fogo leva ${40*r}% do seu dano de volta`),T_('brasa','Brasa Viva',2,2,2,53,0,r=>`O Anel de Chamas dura +${vf_(1.5*r)} s`),T_('estouro','Última Faísca',3,0,1,75,'espinhos',r=>'Quando o Escudo de Fogo acaba ou quebra, ele explode em volta'),T_('leao','Renascer da Fênix',4,1,1,40,0,r=>'Se fosse cair, você se levanta na hora com 35% da vida. Uma vez a cada 3 minutos')]},
{n:'Incêndio',c:'#ff5a3a',L:[T_('braco','Fagulha',0,0,5,50,0,r=>`+${3*r}% de dano`),T_('certeiro','Olho do Fogo',0,2,5,43,0,r=>`+${2*r}% de chance de crítico`),T_('queima','Queimadura',1,0,3,45,0,r=>`As queimaduras doem ${35*r}% mais`),T_('furia','Fogo Cruel',1,2,2,94,'certeiro',r=>`Críticos causam +${25*r}% de dano`),T_('pesado','Chama Pesada',2,0,3,8,0,r=>`+${10*r}% de dano da Bola, dos Meteoros e do Sopro`),T_('salto','Fôlego de Dragão',2,2,2,131,0,r=>`O Sopro de Dragão recarrega ${2*r} s mais rápido e queima ${20*r}% mais forte`),T_('julgamento','Explosão',3,0,1,100,'queima',r=>'A Seta de Fogo tem 15% de chance de explodir em volta do alvo (60% do dano)'),T_('executor','Virar Cinza',4,1,1,135,0,r=>'Inimigos com menos de 25% da vida levam +50% de dano')]},
{n:'Arcano do Fogo',c:'#5ab0ff',L:[T_('devocao','Reserva de Mana',0,0,5,48,0,r=>`+${5*r}% de mana máxima`),T_('luz','Fogo Concentrado',0,2,3,49,0,r=>`+${6*r}% de força nas habilidades (dano e escudo)`),T_('ampla','Combustão',1,0,2,47,0,r=>`A Bola de Fogo explode ${15*r}% mais longe`),T_('rapida','Mãos Rápidas',1,2,3,42,0,r=>`As habilidades recarregam ${8*r}% mais rápido`),T_('chuva','Céu em Brasa',2,0,2,141,'ampla',r=>`A Chuva de Meteoros traz +${2*r} pedras`),T_('fe','Brasa Sem Fim',2,1,3,44,0,r=>`Cada inimigo derrotado devolve ${3*r}% da mana`),T_('graca','Chama Eterna',2,2,1,51,'rapida',r=>'As habilidades gastam 25% menos mana'),T_('semfim','Coração da Fênix',4,1,1,17,0,r=>'A Forma de Fênix dura +4 s e zera a recarga das outras habilidades')]}];
for(const k in TALI)delete TALI[k];TAL.forEach((a,i)=>a.L.forEach(t=>{TALI[t.id]=t;t.a=i}));
ANH={2:[0,[0,.09,.2,.32,.42],.56,.33],3:[5,[0,.09,.2,.32,.42,.56],.66,.33],4:[11,[0,.09,.2,.32,.44],.58,.33],5:[16,[0,.1,.2],1.55,.12],6:[19,[0,.14,.28,.5,.74],1.0,.32]};
const CF=['#fff2b0','#ffb02e','#f0501c'],mao=(k=1)=>{const[vx,vy]=DV[P.d];return[P.x+vx*24*k,P.y-36+vy*15*k]};
const fagulha=(x,y,n,v=100,z=16)=>{for(let i=0;i<n;i++)pt(x+rnd(-6,6),y+rnd(-4,4),rnd(2,z*2),CF[i%3],v)};
// ---------- quadros de fogo feitos aqui, em pixel de verdade ----------
const ruido=(x,y,s)=>{const X=Math.floor(x),Y=Math.floor(y),u=x-X,v=y-Y,h=(a,b)=>{const q=Math.sin(a*127.1+b*311.7+s*74.7)*43758.5;return q-Math.floor(q)},f=t=>t*t*(3-2*t),a=h(X,Y)+(h(X+1,Y)-h(X,Y))*f(u),b=h(X,Y+1)+(h(X+1,Y+1)-h(X,Y+1))*f(u);return a+(b-a)*f(v)};
const RF=[[70,16,30],[168,30,26],[240,80,28],[255,146,40],[255,206,80],[255,246,196]];
const quadros=(w,h,n,cor)=>{const c=document.createElement('canvas');c.width=w*n;c.height=h;const k=c.getContext('2d'),d=k.createImageData(w*n,h);for(let f=0;f<n;f++)for(let y=0;y<h;y++)for(let x=0;x<w;x++){const v=cor(x+.5,y+.5,f);if(v<0)continue;const q=RF[Math.min(5,v)],i=(y*w*n+f*w+x)*4;d.data[i]=q[0];d.data[i+1]=q[1];d.data[i+2]=q[2];d.data[i+3]=255}k.putImageData(d,0,0);return{c,w,h,n}};
// labareda: três línguas de alturas diferentes que sobem, dobram (8 quadros em volta fechada)
const chama=(w,h,s)=>quadros(w,h,8,(x,y,f)=>{const k=f/8*6.2832,v=1-y/h,u=(x-w/2)/(w/2);let e=-9;for(const[o,H,L,q]of[[0,.96,.56,0],[-.46,.64,.4,2.1],[.48,.72,.4,4.2]]){const T=H*(.88+.12*Math.sin(k+q+s)),t=v/T;if(t>1)continue;const c=o*(1-t*.35)+Math.sin(t*4.2-k+q+s)*.24*t,l=L*Math.pow(1-t,.62)*(t<.16?.62+t*2.4:1);e=Math.max(e,(1-Math.abs(u-c)/l)*(1.12-t*.75))}return e<=0?-1:e<.16?1:e<.38?2:e<.6?3:e<.82?4:5});
const FP=chama(12,18,3),FM_=chama(20,32,7),FG_=chama(32,52,11);
// explosão: cacho de bolas de fogo que se afastam, esfriam por fora e abrem em fumaça escura
const explo=R=>{const n=9,w=R*2+8,B_=[];for(let i=0;i<15;i++){const a=i*2.4,r=i?.24+.44*Math.sqrt(i/15):0;B_.push([Math.cos(a)*r,Math.sin(a)*r*.86,.36-.13*(i/15)+.08*((i*37%10)/10),(i*53%10)/10])}return quadros(w,Math.round(w*.86),n,(x,y,f)=>{const k=(f+.7)/n,X0=(x-w/2)/R*1.24,Y0=(y-w*.43)/R*1.24,wr=.16+.3*k,X=X0+(ruido(X0*4+9,Y0*4+k*2,3)-.5)*wr+(ruido(X0*9+3,Y0*9,8)-.5)*.1,Y=Y0+(ruido(X0*4+31,Y0*4+k*2,5)-.5)*wr,ab=1-Math.pow(1-k,3);let e=-9;for(const[bx,by,br,q]of B_){const r=br*(.5+.75*ab)*(k>.5?1-(k-.5)*(1.1+q*.9):1);if(r<=0)continue;const dx=X-bx*(.35+.95*ab),dy=Y-by*(.35+.95*ab)+k*k*.12,d=Math.hypot(dx,dy)/r;if(d>1)continue;const l=(1-d*d)*.62-(dx+dy*1.4)/r*.17+.6-k*(.95+q*.35);e=Math.max(e,l)}if(e<-8)return-1;return e<.02?0:e<.2?1:e<.42?2:e<.64?3:e<.86?4:5})};
const XP=explo(38),XG=explo(84);
// novelo do jato: nasce branco e pequeno, cresce, avermelha e some
const PUF=quadros(44,44,8,(x,y,f)=>{const k=f/7,R=7+14*Math.sqrt(k),d=Math.hypot(x-22,y-22)/R,q=ruido(x/7+f*2,y/7+3,5);if(d>.78+q*.4)return-1;const e=1.1-k*1.05-d*.45+(q-.5)*.55;return e<-.12?-1:e<.06?1:e<.32?2:e<.55?3:e<.8?4:5});
const BOLA=quadros(38,38,8,(x,y,f)=>{const X=(x-19)/15,Y=(y-19)/15,d=Math.hypot(X,Y),a=Math.atan2(Y,X)+f*Math.PI/4,q=ruido(Math.cos(a)*2.4+5,Math.sin(a)*2.4+5,4),z=ruido(Math.cos(a)*d*3+9,Math.sin(a)*d*3+9,6);if(d>.86+q*.34)return-1;const e=1.18-d*.95+(z-.5)*.5;return e<.18?1:e<.42?2:e<.66?3:e<.92?4:5});
const PED=(()=>{const c=document.createElement('canvas');c.width=c.height=26;const k=c.getContext('2d');for(let y=0;y<26;y++)for(let x=0;x<26;x++){const X=x-12.5,Y=y-12.5,d=Math.hypot(X,Y)/(10.4+2.6*ruido(Math.atan2(Y,X)*1.6+9,2,4));if(d>1)continue;const q=ruido(x/4.2,y/4.2,9),l=q+(-X+Y)/34;k.fillStyle=q>.44&&q<.53?'#ffd45c':q>.4&&q<.57?'#f0641c':d>.88?'#2c1420':l>.62?'#8a4a3a':l>.4?'#5c2c30':'#3c1c28';k.fillRect(x,y,1,1)}return c})();
const poe=(F,f,x,y,p=1)=>g.drawImage(F.c,(((f%F.n)+F.n)%F.n)*F.w,0,F.w,F.h,Math.round(x-F.w/2),Math.round(y-(p?F.h:F.h/2)),F.w,F.h);
// ---------- regras ----------
const acende=(m,t=4)=>{if(m.hp>0){m.qm=Math.max(m.qm||0,t);if(!(m.qk>0))m.qk=.7}};
const queimaV=()=>.07*(1+.35*tl('queima'));
const explode=(x,y,R,k,ex={})=>{EXP.push({x,y,t:0,G:ex.G,q:R/84});tr=Math.max(tr,ex.G?8:4);som(ex.G?70:120,ex.G?.55:.28,ex.G?.26:.13,'square',.4);if(ex.G)som(210,.4,.12,'sawtooth',.35);fagulha(x,y,ex.G?26:12,ex.G?210:150,14);for(const m of mobsPerto({x,y},R))if(m!==ex.fora){const a=Math.atan2(m.y-y,m.x-x),z=ex.f||0;fere(m,k,Math.cos(a)*z,Math.sin(a)*z*.75);acende(m);if(ex.at)atorda(m,ex.at)}if(BRA.length<14)BRA.push({x,y,R:R*.62,t:0})};
tiroBase=()=>{const al=P.al&&P.al.hp>0?P.al:null,[x,y]=mao(),[vx,vy]=DV[P.d];P.nat=(P.nat||0)+1;FOG.push({x,y,al,a:al?Math.atan2(al.y-20-y,al.x-x):Math.atan2(vy*.82,vx),v:470,m:.62,t:0,R:[],k:HAB[0].v,av:P.av>0});fagulha(x,y+30,4,60,18);som(260,.16,.09,'sawtooth',1.9);som(620,.1,.05,'triangle',.6)};
magia1=()=>{const al=P.al&&P.al.hp>0?P.al:null,[x,y]=mao(),[vx,vy]=DV[P.d];FOG.push({b:1,x,y,al,a:al?Math.atan2(al.y-16-y,al.x-x):Math.atan2(vy*.82,vx),v:330,m:.9,t:0,R:[]});tr=4;som(110,.5,.2,'sawtooth',.6);som(330,.35,.1,'triangle',.5);fagulha(x,y+30,14,130,20)};
habComeca=(b,al)=>{P.al=al;
 if(b===2)[220,294,370].forEach((f,i)=>setTimeout(()=>som(f,.25,.08,'sawtooth',1.2),i*70));if(b===3)som(90,1,.14,'sawtooth',.6);if(b===4)som(150,.4,.12,'sawtooth',1.7);
 if(b===5){P.rk=0;P.ra=undefined;som(95,1.5,.17,'sawtooth',1.1);som(60,1.5,.12,'square',1.2)}
 if(b===6)[196,294,392,587,784].forEach((f,i)=>setTimeout(()=>som(f,.6,.08,'sawtooth',1),i*100))};
habEfeito=b=>{
 if(b===2){const v=escudoV()*.85;P.esc={v,m:v,t:7};P.ef=.3;P.temE=1;efx('anel',P.x,P.y,20,1);fagulha(P.x,P.y,24,110,30);tr=3;hud()}
 if(b===3){const a=P.al&&P.al.hp>0?P.al:null,X=a?a.x:P.x+DV[P.d][0]*120,Y=a?a.y:P.y+DV[P.d][1]*92,n=nMet();for(let i=0;i<n;i++){const q=i*2.4+rnd(-.3,.3),r=i?rnd(26,72):0;MET.push({x:X+Math.cos(q)*r,y:Y+Math.sin(q)*r*.7,al:i?null:a,t:-i*.24})}}
 if(b===4){ANE={x:P.x,y:P.y,t:0,m:anT()};tr=7;hs=.03;som(80,.5,.22,'square',.5);fagulha(P.x,P.y,34,230,10);for(const m of mobsPerto(P,AR_+14)){const a=Math.atan2(m.y-P.y,m.x-P.x);fere(m,HAB[4].v*forca(4),Math.cos(a)*330,Math.sin(a)*250);acende(m)}}
 if(b===6){P.av=P.avm=feT();P.lk=.5;if(tl('semfim'))for(let i=1;i<6;i++)P.cd[i]=0;explode(P.x,P.y,110,1.2*poder(),{G:1,f:260,at:.6});efx('raio',P.x,P.y,10);fagulha(P.x,P.y,40,160,40)}};
aoAcertar=()=>{};aoApanhar=()=>{};
// jato: de onde sai e para onde vai
const JR=172,atkI=habAtk;habAtk=dt=>{if(P.s!==5)return atkI(dt);
 const[vx,vy]=DV[P.d],y0=P.y-36,al=P.al&&P.al.hp>0&&dist(P.al,P)<230?P.al:null;let q;if(P.mx||P.my){q=Math.atan2(P.my*.82,P.mx);P.al=null}else q=al?Math.atan2(al.y-16-y0,al.x-P.x):P.ra===undefined?Math.atan2(vy*.82,vx):P.ra;if(P.ra===undefined)P.ra=q;let d=q-P.ra;d=Math.atan2(Math.sin(d),Math.cos(d));P.ra+=lim(d,-3.4*dt,3.4*dt);P.d=dirDe(Math.cos(P.ra),Math.sin(P.ra)/.82);
 if(P.t>.14&&P.t<ANH[5][2]-.12){const[x,y]=mao(1.05),c=Math.cos(P.ra),s=Math.sin(P.ra);tr=Math.max(tr,1.8);P.jp=(P.jp||0)+dt*62;while(P.jp>1){P.jp--;const a=P.ra+rnd(-.27,.27),v=rnd(300,390);JAT.push({x:x+c*4,y:y+s*4,vx:Math.cos(a)*v,vy:Math.sin(a)*v*.9-6,t:0,m:rnd(.4,.54)})}
  P.rk-=dt;if(P.rk<=0){P.rk=.14;for(const m of MB)if(m.hp>0){const X=m.x-x,Y=m.y-20-y,f=X*c+Y*s,l=Math.abs(-X*s+Y*c);if(f>-16&&f<JR+m.B.r&&l<14+Math.max(0,f)*.3+m.B.r*.6){fere(m,HAB[5].v*forca(5),c*44,s*33);acende(m)}}som(rnd(90,140),.14,.08,'sawtooth',.8)}}
 if(P.t>ANH[5][2]){P.st='idle';P.t=0;P.ra=undefined}};
const quadI=habQuadro;habQuadro=()=>P.s===5?16+(P.t<.12?0:Math.floor(P.t*16)%3):quadI();
limpaHab=()=>{EFX=[];MS=[];RAS=[];FOG=[];EXP=[];MET=[];JAT=[];BRA=[];ANE=null;P.dj=null;P.ra=undefined};leaoLuz=()=>{};
const updI=habUpd;habUpd=dt=>{updI(dt);if(P.st!=='atk')P.ra=undefined;
 // queimadura: morde a cada 0,8 s
 for(const m of MB)if(m.qm>0){if(m.hp<=0){if(tl('sangue')&&P.st!=='cai'&&P.hp<vmax()){const h=Math.round(vmax()*.02*tl('sangue'));P.hp=Math.min(vmax(),P.hp+h);num(P.x,P.y-60,'+'+h,'#8ef0a0');hud()}m.qm=0;continue}m.qm-=dt;m.qk-=dt;if(m.qk<=0){m.qk=.8;fere(m,queimaV(),0,0);fagulha(m.x,m.y,2,40,16)}}
 if(P.esc){P.ef-=dt;if(P.ef<=0){P.ef=.5;for(const m of mobsPerto(P,46)){fere(m,HAB[2].v*(1+.2*tl('muralha'))*poder(),0,0);acende(m,2.5)}}}else if(P.temE){P.temE=0;if(P.st!=='cai'&&tl('estouro'))explode(P.x,P.y,86,1.4*poder(),{G:1,f:170,at:.4});else fagulha(P.x,P.y,14,120,30)}
 for(const f of FOG){f.t+=dt;if(f.al&&f.al.hp<=0)f.al=null;if(f.al){let d=Math.atan2(f.al.y-18-f.y,f.al.x-f.x)-f.a;d=Math.atan2(Math.sin(d),Math.cos(d));f.a+=lim(d,-7*dt,7*dt)}f.R.push([f.x,f.y]);if(f.R.length>(f.b?10:7))f.R.shift();
  const fim=m=>{const F={x:m?m.x:f.x,y:m?m.y:f.y+30};if(f.b)explode(F.x,F.y,bolR(),HAB[1].v*forca(1),{G:1,f:230,at:.3}),hs=.05;else if(m){fere(m,f.k,Math.cos(f.a)*80,Math.sin(f.a)*60);acende(m,3);EXP.push({x:m.x,y:m.y-8,t:.05,q:.2});fagulha(m.x,m.y,7,110);som(200,.12,.09,'square',.5);if(f.av)explode(m.x,m.y,56,.5*poder(),{fora:m,f:90});else if(tl('julgamento')&&Math.random()<.15)explode(m.x,m.y,60,.6*HAB[0].v,{f:90})}else fagulha(F.x,F.y,6,70);f.t=9};
  for(let i=0;i<2&&f.t<9;i++){f.x+=Math.cos(f.a)*f.v*dt/2;f.y+=Math.sin(f.a)*f.v*dt/2;for(const m of MB)if(m.hp>0&&Math.hypot(m.x-f.x,m.y-20-f.y)<(f.b?16:11)+m.B.r*.5){fim(m);break}}
  if(f.t<9&&(f.t>f.m||f.t>.05&&!livre(f.x,f.y+34)))fim(null);if(f.t<9&&Math.random()<dt*(f.b?70:36))FX.push({k:'f',x:f.x+rnd(-5,5),y:f.y+rnd(-5,5),vx:0,vy:-22,t:0,m:.45,c:CF,s:f.b?3:2})}FOG=FOG.filter(f=>f.t<9);
 for(const m of MET){m.t+=dt;if(m.al&&m.al.hp>0&&m.t<.2){m.x=m.al.x;m.y=m.al.y}if(m.t>=.5&&!m.h){m.h=1;explode(m.x,m.y,58,HAB[3].v*forca(3),{f:110,at:.35});tr=Math.max(tr,6)}if(m.t>0&&!m.h&&Math.random()<dt*70){const[X,Y]=metP(m);FX.push({k:'f',x:X+rnd(-7,7),y:Y+rnd(-9,3),vx:18,vy:-50,t:0,m:.4,c:CF,s:3})}}MET=MET.filter(m=>!m.h);
 for(const j of JAT){j.t+=dt;j.x+=j.vx*dt;j.y+=j.vy*dt;j.vx*=1-1.6*dt;j.vy=j.vy*(1-1.6*dt)-26*dt}JAT=JAT.filter(j=>j.t<j.m);
 for(const e of EXP)e.t+=dt;EXP=EXP.filter(e=>e.t<.46);for(const b of BRA)b.t+=dt;BRA=BRA.filter(b=>b.t<2.2);
 if(ANE){const A=ANE;A.t+=dt;if(A.t>.3)for(const m of MB)if(m.hp>0){const d=Math.hypot(m.x-A.x,(m.y-A.y)/.67);m.ak=(m.ak||0)-dt;if(Math.abs(d-AR_)<13+m.B.r*.5&&m.ak<=0){m.ak=1.1;fere(m,.45*forca(4),(m.x-A.x)/AR_*120,(m.y-A.y)/AR_*120);acende(m);atorda(m,.45)}}if(A.t>A.m)ANE=null}
 if(P.av>0&&P.st!=='cai'){if(Math.random()<dt*34)FX.push({k:'f',x:P.x+rnd(-34,34),y:P.y-altoAv()-rnd(6,66),vx:0,vy:-34,t:0,m:.6,c:CF,s:3});P.lk-=dt;if(P.lk<=0){P.lk=.7;for(const m of mobsPerto(P,60)){fere(m,.22*poder(),0,0);acende(m,2.5)}}}};
// ---------- desenho ----------
const metP=m=>{const k=Math.min(1,m.t/.5),q=1-k;return[m.x+q*96,m.y-8-q*250]};
const cometa=f=>{const x=f.x-cx,y=f.y-cy,c=Math.cos(f.a),s=Math.sin(f.a),G=f.b?1:.5+.12*(f.av?1:0);for(let i=0;i<f.R.length;i++){const[a,b]=f.R[i],k=1-i/f.R.length,F=f.b?PUF:FP;if(f.b)poe(PUF,2+Math.floor(k*5),a-cx,b-cy-3*k,0);else{const r=1.2+5*(1-k);for(const[co,e]of[['#a81e1a',1.35],['#f0501c',1]]){g.fillStyle=co;const w=Math.round(r*2*e);g.fillRect(Math.round(a-cx-w/2),Math.round(b-cy-w/2),w,w)}}}
 if(f.b){poe(BOLA,Math.floor(gt*18),x,y,0);return}
 const p=(u,v)=>[x+c*u-s*v,y+s*u+c*v];for(const[co,k]of[['#8c1c1c',1.3],['#f0501c',1.08],['#ffae32',.78],['#fff2b0',.42]]){g.fillStyle=co;g.beginPath();g.moveTo(...p(13*k,0));g.lineTo(...p(3*k,-6*k));g.lineTo(...p(-8*k,-4.4*k));g.lineTo(...p(-4*k,0));g.lineTo(...p(-8*k,4.4*k));g.lineTo(...p(3*k,6*k));g.closePath();g.fill()}};
const costasF=()=>P.d>2&&P.d<6,jato=()=>{for(const j of[...JAT].sort((a,b)=>b.t/b.m-a.t/a.m))poe(PUF,Math.floor(j.t/j.m*8),j.x-cx,j.y-cy,0)};
// chamas que giram em volta dela (Escudo de Fogo)
const gira=f=>{if(!P.esc||P.fan||P.esc.t<1.2&&Math.floor(gt*10)%2)return;for(let i=0;i<8;i++){const a=gt*2.6+i*TAU/8,s=Math.sin(a);if(s>0!==f)continue;poe(FM_,Math.floor(gt*14)+i*3,P.x-cx+Math.cos(a)*31,P.y-cy+4-altoAv()+s*15)}};
const anel=f=>{if(!ANE)return;const A=ANE,k=1-Math.pow(1-Math.min(1,A.t*3.4),2),v=A.m-A.t,n=26;if(v<.7&&Math.floor(gt*12)%2)return;for(let i=0;i<n;i++){const j=f?i:n-1-i,a=j*TAU/n,s=Math.sin(a);if(s>=0!==f)continue;const h=j%3;poe(A.t<.25||h===0?FG_:FM_,Math.floor(gt*13)+j*5,A.x-cx+Math.cos(a)*AR_*k,A.y-cy+5+s*AR_*.67*k)}};
const chaoI=desHabChao;desHabChao=()=>{
 for(const b of BRA){const k=b.t<1.5?1:(2.2-b.t)/.7,x=b.x-cx,y=b.y-cy;g.globalAlpha=.42*k;g.fillStyle='#24121a';g.beginPath();for(let i=0;i<14;i++){const a=i*TAU/14,r=b.R*(i%2?1:.82);g.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r*.64)}g.closePath();g.fill();g.globalAlpha=k;for(let i=0;i<9;i++){const a=i*2.4,r=b.R*(.2+.7*((i*37%10)/10));g.fillStyle=Math.sin(gt*7+i*2)>0?'#ff8a2a':'#c43018';g.fillRect(Math.round(x+Math.cos(a)*r),Math.round(y+Math.sin(a)*r*.62),2,2)}g.globalAlpha=1}
 for(const m of MET)if(m.t>0){const k=m.t/.5,x=m.x-cx,y=m.y-cy;g.globalAlpha=.25+.3*k;g.fillStyle='#ff6a24';g.beginPath();g.ellipse(x,y,44,28,0,0,TAU);g.fill();g.globalAlpha=.9;g.strokeStyle='#ffce50';g.lineWidth=2;g.beginPath();g.ellipse(x,y,44-34*k,28-22*k,0,0,TAU);g.stroke();g.globalAlpha=1}
 if(ANE){const k=1-Math.pow(1-Math.min(1,ANE.t*3.4),2),x=ANE.x-cx,y=ANE.y-cy;g.globalAlpha=.16;g.fillStyle='#ff7a24';g.beginPath();g.ellipse(x,y,AR_*k,AR_*k*.67,0,0,TAU);g.fill();g.globalAlpha=.5;g.strokeStyle='#7a1c18';g.lineWidth=12;g.stroke();g.globalAlpha=1}
 if(P.av>0&&!P.fan){g.globalAlpha=.26+.06*Math.sin(gt*9);g.fillStyle='#ff7a24';g.beginPath();g.ellipse(P.x-cx,P.y-cy,46,30,0,0,TAU);g.fill();g.globalAlpha=1;}
 for(const f of FOG){g.fillStyle=f.b?'rgba(255,110,30,.34)':'rgba(255,110,30,.22)';g.beginPath();g.ellipse(f.x-cx,f.y-cy+34,f.b?20:9,f.b?11:4,0,0,TAU);g.fill()}
 chaoI();anel(false);gira(false);if(costasF()){jato();for(const f of FOG)if(f.t<.12)cometa(f)}};
const arI=desHabAr;desHabAr=()=>{const e=P.esc;P.esc=null;arI();P.esc=e;gira(true);anel(true);
 for(const m of MB)if(m.qm>0&&m.hp>0){const G=m.B.ch||m.B.g,n=G?4:2;for(let i=0;i<n;i++)poe(G?FM_:FP,Math.floor(gt*13)+i*3,m.x-cx+(i-(n-1)/2)*(G?20:13),m.y-cy-(i%2?8:14)-(G?14:0))}
 if(!costasF())jato();for(const f of FOG)if(!(costasF()&&f.t<.12))cometa(f);
 for(const m of MET)if(m.t>0){const[X,Y]=metP(m),x=X-cx,y=Y-cy;for(let i=5;i>0;i--)poe(PUF,1+i,x+i*9,y-i*23,0);poe(PUF,1,x+3,y-8,0);g.drawImage(PED,Math.round(x)-13,Math.round(y)-13)}
 for(const e of EXP){const F=e.G||e.q>.5?XG:XP,f=Math.floor(e.t/.46*F.n);if(f<F.n){const z=e.G?Math.max(1,Math.min(1.25,1.1*e.q+.1)):e.q<.3?.7:e.q>.5?.85:1,w=Math.round(F.w*z),h=Math.round(F.h*z);g.globalAlpha=e.t<.12?.95:Math.max(.5,.95-(e.t-.12)*1.5);g.drawImage(F.c,f*F.w,0,F.w,F.h,Math.round(e.x-cx-w/2),Math.round(e.y-cy-10-h*.56),w,h);g.globalAlpha=1}}};
}
