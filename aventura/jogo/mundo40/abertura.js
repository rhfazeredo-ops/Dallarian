// ABERTURA DE RIBEIRA: "a noite em que a sombra veio" (roteiro do dono, parte 3.1). Cinco cenas jogáveis, uns 5 minutos, só para os heróis humanos.
// AB = estado da cena. Nada é salvo no meio: quem sai volta ao começo. Dá para rever em Menu, História.
const ABF={paladino:{cap:'Esses capuzes. Eu conheço esses capuzes.',lys:'Eles já queimaram a minha casa uma vez. Eu não estava lá. Desta vez eu estava.',ini:'Um Leão? Disseram que não tinha sobrado nenhum.'},
 sacerdotisa:{odi:'Respire devagar. Eu estou aqui.',lys:'Todos me olharam esperando um milagre. Eu só tinha as minhas mãos.',vila:['A menina do milagre está aqui!','Ela vai salvar a gente! Ela sempre salva!']},
 maga:{vila:['Fogo! Foi ela! Foi a moça do fogo!'],lys:'Sempre que alguma coisa queima, olham para mim. Pela primeira vez, eu também quero saber quem foi.',ode:'Quem me tirou de lá foi ela. Alguém mais aqui foi? Então silêncio.'}},
ABC={carro:[3190,1530],port:[3880,1530],fim:[4090,1500]};
const abPrecisa=()=>HUM&&!S.ab&&!AB;
let AB_S=null;
function pisca(b,tx,s=6){soltaPisca();if(!b)return;b.classList.add('pisc');const e=el('div','',tx);e.id='dicg';$('app').append(e);if(AB){AB.pi=b;AB.pt=s}}
function soltaPisca(){document.querySelectorAll('.pisc').forEach(e=>e.classList.remove('pisc'));const e=$('dicg');if(e)e.remove();if(AB)AB.pi=null}
const sino=()=>{som(523,2.2,.12,'sine',.97);som(1046,1.5,.05,'sine',.98);som(1571,.9,.03,'sine',.98)};
const abMob=(k,x,y,o={})=>{const p=perto(x,y);return Object.assign({k,ox:p[0],oy:p[1],q:'ab',nv:1,some:1},o)},abViv=k=>MB.filter(m=>m.q==='ab'&&m.hp>0&&(!k||m.k===k));
function abLimpaHud(v){for(const i of['ms','bd','bt','bb','bm','mm','tn','bgn','lug','tp'])if($(i))$(i).style.visibility=v?'hidden':''}
function abNivel(n){while(S.lv<n)xp(nec()-S.xp)}
// ---------- começo e fim ----------
async function abreAbertura(rev){if(AB)return;if(JAN)fechaJan();AB_S=rev?JSON.stringify(S):null;const R=rev||S.ab===0&&S.lv>1;if(rev||S.lv>1){for(const k in S)if(['lv','xp','ou','q','inv','eq','tal','tip','foco'].includes(k))delete S[k];Object.assign(S,{lv:1,xp:0,ou:0,q:{},inv:[['pocao',3],['mana1',2],['pao',3]],eq:[null,null,null,null,null,null],tal:{}})}
 if(montado)montado=null;const A={c:0,t:0,nt:1,fogo:.55,alvo:null,f:{},rev,run:[],tam:0,sg:0};AB=A;NT=1;P.hp=vmax();P.mp=mmax();recalc();await abMapa();abPula();botoesHab();hud();quadro()}
async function abMapa(){const op={x:2160,y:1560,d:2};if(id!=='ribeira'||AB.rev)await vai('ribeira',op);else{[P.x,P.y]=perto(op.x,op.y);P.d=2;P.st='idle'}M.saidas=(M.sai0=M.sai0||M.saidas).map(s=>({...s,para:'',msg:'Não! A vila precisa de você.'}));NP=NP.filter(n=>n.k==='iara'||n.k==='bia'||n.bicho||n.k&&(n.k[0]==='_'||n.v));
 const mo=NP.filter(n=>!n.bicho&&n.k!=='iara'&&n.k!=='bia');NP=NP.filter(n=>!mo.includes(n));for(const n of NP){delete n.pr;n.bal=null;n.mk=null;n.r=0;delete n.R}
 const i=NP.find(n=>n.k==='iara'),b=NP.find(n=>n.k==='bia');if(i){[i.x,i.y]=perto(2285,1560);i.ox=i.x;i.oy=i.y;i.d=2}if(b){[b.x,b.y]=perto(2040,1610);b.ox=b.x;b.oy=b.y;b.d=2}AB.iara=i;AB.bia=b;
 // moradores que correm de leste para oeste
 const L=mo.length?mo:[];for(let j=0;j<9;j++){const n=L[j%Math.max(1,L.length)];if(!n)break;AB.run.push({sp:n.sp,x:2500+j*150,y:1512+(j*37)%48,t:j,i:j,w:0,v:150+(j*13)%30})}
 // carroça em chamas fechando a estrada e potes de cinza no portão
 const c=M.pecas.find(p=>p[7]==='carroca'&&!p.ab);if(c){const k=c.slice();k[2]=ABC.carro[0]-k[4]/2;k[3]=ABC.carro[1]+6-k[5];k[6]=ABC.carro[1]+4;k.ab=1;M.pecas=M.pecas.filter(p=>!p.ab);M.pecas.push(k);AB.pc=k}AB.m0=M.mask;fecha_(ABC.carro[0],ABC.carro[1]+20,44,150);
 const fl=n=>folha(...n).catch(()=>0);await Promise.all([...['ab_javali','ab_seguidor','ab_iniciado'].map(k=>fl(spMob(k))),fl([GENTE.odilon.b]),fl([GENTE.lyssa_campos.b])]);AB.c=1;AB.t=0;abLimpaHud(1);titulo('Ribeira','A noite em que a sombra veio',2.6)}
function abPula(){let e=$('abp');if(e)e.remove();e=bt(AB.rev?'Sair da cena':'Pular abertura',()=>{const A=AB;if(!A)return;pausa=true;const j=janela(A.rev?'Sair da cena?':'Pular a abertura?');j.append(el('p','ds',A.rev?'Você volta para onde estava.':'Você vai direto para os Campos do Moinho, no nível 3, com os mesmos prêmios. Dá para ver a abertura depois em Menu, História.'));const d=el('div','fb');d.append(bt('Sim',()=>{fechaJan();A.pul=1;abFim()},'sim'),bt('Continuar a cena',fechaJan));j.append(d)});e.id='abp';e.style.cssText='position:absolute;right:14px;top:10px;z-index:5;font-size:12px;padding:6px 12px;opacity:.85';$('app').append(e)}
async function abFim(){const A=AB;if(!A||A.fi)return;A.fi=1;soltaPisca();if(M.sai0){M.saidas=M.sai0;M.sai0=null}const e=$('abp');if(e)e.remove();if(A.rev){const o=JSON.parse(AB_S);for(const k in S)delete S[k];Object.assign(S,o);AB=null;abLimpaHud(0);NT=0;recalc();P.hp=S.hp||vmax();P.mp=S.mp||mmax();botoesHab();await vai(B.mapa[S.mapa]?S.mapa:HEROI.ini,S.x?{x:S.x,y:S.y}:{});hud();quadro();return}
 abNivel(3);if(!S.inv.some(s=>s[0]==='escama_quente')&&!S.eq.includes('escama_quente'))ganha('escama_quente',1,1);if(!S.inv.some(s=>s[0]==='carta_negra'))ganha('carta_negra',1,1);if(!A.moe)S.ou+=60;S.ab=1;S.hv=1;AB=null;P.hp=vmax();P.mp=mmax();abLimpaHud(0);
 NT=.8;DIA=1;await vai('campos',{x:2790,y:1850,d:3});NT=.8;DIA=1;recalc();botoesHab();hud();quadro();salva();const c=$('c');if(c){c.style.transformOrigin='50% 55%';c.animate([{transform:'scale(1.16)'},{transform:'scale(1)'}],{duration:4200,easing:'ease-out'})}
 $('nome').style.opacity=0;titulo('Capítulo 1: Fumaça no Horizonte','Siga o rastro com a Lyssa nos Campos do Moinho',5);const h=HAB.find(h=>h.nv>S.lv);if(h)setTimeout(()=>{diz('Próximo prêmio. Nível '+h.nv+': '+h.n,'#9fdcff')},5400)}
// ---------- cenas ----------
function abVez(k){if(AB.f[k])return 0;AB.f[k]=1;return 1}
const abTm=()=>AB.t,abFala=(o,t)=>o&&falaB(o,t);
function abCena(c){AB.c=c;AB.t=0;soltaPisca()}
function abUpd(dt){const A=AB;if(!A||!A.c||A.fi||conv)return;A.t+=dt;const F=ABF[CLASSE]||{},t=A.t;
 if(A.pi){A.pt-=dt;if(A.pt<=0)soltaPisca()}
 A.fogo=Math.min(1,.45+Math.max(0,P.x-2100)/2600);
 if(A.c<3&&(A.sg-=dt)<=0){A.sg=1.75;sino()}
 if((A.ve=(A.ve||0)-dt)<=0){A.ve=3;som(150,2.6,.025,'sawtooth',.7)}
 // moradores correndo
 for(const n of A.run){n.t+=dt;n.x-=n.v*dt;if(!livre(n.x-8,n.y)){n.y+=(1528-n.y>0?1:-1)*60*dt}if(n.x<1250)n.fim=A.c>1||t>9?1:(n.x=3000+rnd(0,300),0)}A.run=A.run.filter(n=>!n.fim);
 // caiu: volta na hora, na entrada da cena; o minichefe fica com a vida em que estava
 if(P.st==='cai'&&P.t>1.1){const e=A.c<2?[2160,1560]:A.c===2?[2900,1530]:A.c===3?[3480,1530]:[3850,1530];[P.x,P.y]=perto(...e);P.st='idle';P.t=0;P.hp=vmax();P.mp=mmax();P.inv=2;P.fl=0;RV={x:P.x,y:P.y,t:.4};ARE=[];PRO=[];for(const m of abViv()){m.x=m.ox;m.y=m.oy;m.H=null;m.zs=null;m.st='caca';m.cd=1.5;m.pz=3}diz('De pé! Ainda não acabou.','#ffe27a');hud()}
 if(A.c===1){A.alvo=abViv()[0]||null;
  if(t>1.1&&abVez('i1'))abFala(A.iara,'Os campos estão pegando fogo! Protejam a praça!');
  if(t>3.4&&abVez('dr'))abSombra();
  if(t>5.4&&abVez('b1'))abFala(A.bia,'Tinha uma coisa no céu! Era maior que a igreja!');
  if(F.vila)F.vila.forEach((s,i)=>{if(t>2.2+i*4.4&&abVez('v'+i)){const n=A.run.filter(n=>Math.abs(n.x-P.x)<280).sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0]||A.run[0];if(n){n.hb=s;n.hbt=4.5;n.hb0=4.5;if(CLASSE==='maga')n.v=60}}});
  if(t>6.2&&abVez('jv'))poeMobs([abMob('ab_javali',2560,1530,{caca:1}),abMob('ab_javali',2640,1510,{caca:1}),abMob('ab_javali',2700,1550,{caca:1})]).then(()=>A.jv=1);
  if(A.jv){const V=abViv('ab_javali');if(V.some(m=>dist(m,P)<150)&&abVez('pa'))pisca($('A'),'Toque em A para bater',7);
   if(V.length<=2&&A.f.pa&&!A.f.pr&&V[0]&&dist(V[0],P)<230&&V[0].st!=='zona'){V[0].pz=-1;V[0].x0=1;if(MB.every(m=>m.st!=='zona'))chLanca(V[0])}
   if(V.some(m=>m.st==='zona')&&A.f.pa&&V.length<=2&&abVez('pr')){pisca($('R'),'Role para o lado!',2.4);hs=0}
   if(!V.length)abCena(2)}}
 else if(A.c===2){A.alvo=A.dep?null:{x:ABC.carro[0]-70,y:ABC.carro[1]};
  if(t>.5&&abVez('i2'))abFala(A.iara,'Você luta! Ótimo. O Seu Odilon ficou preso do outro lado da carroça. Vai!');
  if(!A.j2&&P.x>2500&&abVez('p2'))poeMobs([[-90,-26],[-130,20],[-60,40],[-160,-10]].map(p=>abMob('ab_javali',ABC.carro[0]+p[0],ABC.carro[1]+p[1]))).then(()=>A.j2=1);
  if(Math.random()<dt*46&&A.pc)for(let i=0;i<2;i++)FX.push({k:'f',x:ABC.carro[0]+rnd(-70,70),y:ABC.carro[1]-rnd(0,50),vx:rnd(-8,8),vy:-rnd(30,80),t:0,m:rnd(.5,1.1),c:['#fff1a0','#ffb43c','#f26a24'],s:4});
  if(A.j2){const V=abViv('ab_javali');if(P.x>ABC.carro[0]-330)for(const m of V)if(m.st==='para')m.st='caca';if(V.filter(m=>dist(m,P)<110).length>1&&abVez('pb')){P.mp=mmax();pisca($('hb').children[1]||BH[1]&&BH[1].b,'B: '+HAB[1].n,6);BH[1]&&(soltaPisca(),pisca(BH[1].b,'Toque em B: acerta vários',6))}
   if(!V.length&&abVez('q2')){A.pc=null;M.pecas=M.pecas.filter(p=>!p.ab);M.mask=A.m0;sfx('pancada',{v:1.2,q:.8});tr=7;for(let i=0;i<34;i++)pt(ABC.carro[0]+rnd(-60,60),ABC.carro[1]-rnd(0,40),rnd(4,40),i%2?'#8a5a32':'#ffb43c',170);A.t=0;A.dep=1;
    NP.push({k:'odilon',x:ABC.carro[0]+70,y:ABC.carro[1]+6,ox:0,oy:0,r:0,d:6,t:0,w:9,olha:0,sp:GENTE.odilon.b});A.odi=NP[NP.length-1]}}
  if(A.dep){if(t>.7&&abVez('o1'))abFala(A.odi,'Perdi a lavoura. Mas estou de pé, não estou? Então ainda não perdi nada.');if(t>1.6&&F.odi&&abVez('o2'))falaH(F.odi);if(t>3&&abVez('n2')){abNivel(2);P.hp=vmax();P.mp=mmax();hud()}if(t>5.2){abCena(3)}}}
 else if(A.c===3){A.alvo=A.bag?null:abViv()[0]||{x:ABC.port[0],y:ABC.port[1]};
  if(abVez('s3'))poeMobs([[10,-44],[70,10],[-10,38]].map(p=>abMob('ab_seguidor',ABC.port[0]+p[0],ABC.port[1]+p[1]))).then(()=>{for(const m of abViv('ab_seguidor')){m.st='reza';m.d=5}A.s3=1});
  if(A.odi&&t<5)A.odi.d=6;
  if(A.s3){const V=abViv('ab_seguidor');if(!A.f.h3&&V[0]&&dist(V[0],P)<250&&abVez('h3')){A.h3=t;for(const m of V)m.d=dirDe(P.x-m.x,P.y-m.y);falaB(V[0],'Não atrapalhe. Hoje é dia de colheita.',3.4);if(F.cap)falaH(F.cap,1500)}
   if(!A.at3&&A.h3!==undefined&&(t-A.h3>3.2||V.some(m=>m.hp<m.mhp))){A.at3=1;for(const m of V)m.st='caca'}
   if(A.at3&&P.hp<vmax()*.5&&P.st!=='cai'&&abVez('px')){P.mp=mmax();pisca(BH[2]&&BH[2].b,'Toque em X: '+HAB[2].n,6)}
   if(!V.length&&A.at3&&!A.bag&&abVez('q3')){A.bag=t;ganha('escama_quente')}
   if(A.bag&&t-A.bag>1.3&&abVez('mo')){soltaPisca();abreBolsa();setTimeout(()=>{const b=document.querySelector('.jan .sl[data-k=escama_quente]');if(b){b.click();const e=[...document.querySelectorAll('.jan .bd button')].find(b=>/usar|equip/i.test(b.textContent));if(e)e.classList.add('pisc')}},60)}
   if(A.bag&&A.f.mo&&!JAN&&t-A.bag>1.5)abCena(4)}}
 else if(A.c===4){const m=MB.find(m=>m.k==='ab_iniciado');A.alvo=m&&m.hp>0?m:null;
  if(abVez('s4'))poeMobs([abMob('ab_iniciado',...ABC.fim)]).then(()=>{const m=MB.find(m=>m.k==='ab_iniciado');m.st='reza';m.d=6;m.nome='Iniciado da Asa';A.s4=1});
  if(A.s4&&m){if(!A.at4&&dist(m,P)<300&&abVez('f4')){A.f4=t;m.d=dirDe(P.x-m.x,P.y-m.y);titulo('Iniciado da Asa','O homem do sino quebrado',2.8);som(82,1.6,.14,'sawtooth',.8);falaB(m,F.ini||'Ela passou por cima de vocês e não desceu. Agradeçam.',3.6)}
   if(!A.at4&&A.f4!==undefined&&t-A.f4>3.8){A.at4=1;falaB(m,F.ini?'Ela passou por cima de vocês e não desceu. Da próxima vez, vai estar com fome.':'Da próxima vez, ela vai estar com fome.',4);m.st='caca';m.pz=1.6}
   if(m.hp<=0&&abVez('q4')){for(const z of abViv())fere(z,99,0,0);A.q4=t;ARE=[];PRO=[]}
   if(A.q4!==undefined&&t-A.q4>1.6&&abVez('n4')){abNivel(3);P.hp=vmax();P.mp=mmax();S.ou+=60;A.moe=1;diz('+'+moeda(60),'#ffd98a');ganha('carta_negra');hud()}
   if(A.q4!==undefined&&t-A.q4>3.2){A.cor=[m.x,m.y];abCena(5)}}}
 else if(A.c===5){const[x,y]=A.cor;A.alvo=null;if(A.nt>.55&&t>4)A.nt-=dt*.03;
  if(abVez('fl')){A.fle=gt;sfx('ar',{v:1});tr=4;som(1400,.1,.1,'square',.3)}
  if(t>.9&&abVez('ly')){const p=perto(x+56,y+20);NP.push({k:'lyssa_campos',x:p[0],y:p[1]-170,ox:0,oy:0,r:0,d:6,t:0,w:9,olha:0,sp:GENTE.lyssa_campos.b});A.ly=NP[NP.length-1];A.lyy=p[1]}
  if(A.ly&&A.ly.y<A.lyy){A.ly.y=Math.min(A.lyy,A.ly.y+(160+t*260)*dt);if(A.ly.y>=A.lyy)for(let i=0;i<12;i++)pt(A.ly.x,A.ly.y,3,'#c8b890',80)}
  if(t>2.2&&abVez('cn')){P.d=dirDe(A.ly.x-P.x,A.ly.y-P.y);A.ly.d=dirDe(P.x-A.ly.x,P.y-A.ly.y);const l='lyssa_campos',L=[[l,'Três semanas atrás dessa sombra, e você chega antes de mim. Isso é irritante.'],[l,'(Ela pega a escama do chão.) Quente. Ela é de verdade, então.'],[HEROI.n,F.lys],[l,'(Ela lê a carta.) "Quando a coroa cair, Aldren inteira será pasto." Não é um bicho com fome. Alguém está dando comida para ela.']];if(F.ode)L.splice(3,0,['odilon',F.ode]);L.push([l,'O rastro vai para os Campos do Moinho. Vem. E não pise na cinza.']);cena(L,()=>{A.c5=1})}
  if(A.c5&&!A.fi)abFim()}}
// sombra do dragão passando por cima da praça, de leste para oeste, sem música (só sino e vento)
function abSombra(){img('dragao_sombra').then(()=>{const L=Math.max(VW,VH)*1.7+900;DRG={t:0,d:7,x:-1,y:.06,L,o:-VH*.06,s:3.8};tr=Math.max(tr,5);som(70,2.4,.16,'sawtooth',.6)}).catch(()=>{})}
// ---------- ganchos ----------
{const sd=soltaDragao;soltaDragao=()=>{if(!AB)sd()};const dh=dizH;dizH=(...a)=>{if(!AB)dh(...a)};const m0=missoesUpd;missoesUpd=dt=>{m0(dt);if(AB)for(const n of AB.run)if(n.hbt>0)n.hbt-=dt;abUpd(dt)};
 const s0=segQ;segQ=E=>{s0(E);if(!AB||!AB.c)return;for(const n of AB.run)if(n.x>cx-60&&n.x<cx+VW+60&&I[n.sp])E.push([n.y,7.5,()=>{const c=CELULA(n.sp),s=c[0],pv=I[n.sp].pv;somb(n.x,n.y,11);cel(n.sp,4+Math.floor(n.t*(pv?PVR[6]*2.4:13))%8,6,s,s,n.x,n.y,s/2,c[2])}]);
  if(AB.pc)for(const[u,v,h,w]of[[-58,0,34,12],[-26,4,50,16],[6,2,62,19],[36,5,46,15],[62,1,30,11],[-8,-34,40,14],[24,-30,34,12]])E.push([ABC.carro[1]+7+v*.1,7.5,()=>chama_(ABC.carro[0]+u-cx,ABC.carro[1]+v-cy,h*(1+.13*Math.sin(gt*8+u)),w,['#5a1410','#e8501c','#ffa834','#fff0a0'],u)]);
  // potes de cinza no portão e flecha da Lyssa
  if(AB.c>=2)for(const[a,b]of[[46,-60],[104,-26],[-46,10],[30,64]]){const x=ABC.port[0]+a,y=ABC.port[1]+b;if(x<cx-40||x>cx+VW+40)continue;E.push([y,7.5,()=>{const X=Math.round(x-cx),Y=Math.round(y-cy);somb(x,y,10);poliG(X,Y,'#241a22',[-9,-17],[9,-17],[12,-6],[7,2],[-7,2],[-12,-6]);poliG(X,Y,'#7a4a3a',[-7,-15],[0,-15],[1,0],[-6,0],[-10,-6]);poliG(X,Y,'#54303a',[0,-15],[7,-15],[10,-6],[6,0],[1,0]);g.fillStyle='#8c8690';g.beginPath();g.ellipse(X,Y-16,8,3,0,0,TAU);g.fill();g.fillStyle='#c8c2cc';g.beginPath();g.ellipse(X-1,Y-17,5,1.8,0,0,TAU);g.fill()}])}
  if(AB.c===5&&AB.cor){const[x,y]=AB.cor,X=x+26,Y=y-14;E.push([Y,7.5,()=>{const a=Math.round(X-cx),b=Math.round(Y-cy),v=Math.sin((gt-AB.fle)*40)*Math.max(0,1-(gt-AB.fle)*2)*4;g.strokeStyle='#5a3c24';g.lineWidth=3;g.beginPath();g.moveTo(a,b);g.lineTo(a+14+v,b-32);g.stroke();poliG(a+14+v,b-32,'#e84a4a',[-4,2],[2,-12],[8,-8],[3,4])}]);if(!AB.f.cn)E.push([y+14,7.5,()=>{const a=Math.round(x-20-cx),b=Math.round(y+14-cy);poliG(a,b,'#3a1018',[-15,-4],[-8,-19],[7,-20],[16,-7],[4,5]);poliG(a,b,'#c8322c',[-12,-5],[-7,-16],[5,-17],[1,2]);poliG(a,b,'#ff7a3a',[5,-17],[13,-7],[3,2],[1,2]);g.fillStyle='#ffd88a';g.fillRect(a-5,b-13,5,2)}])}
  // escama do tamanho de um escudo nas costas do Iniciado
  const m=MB.find(m=>m.k==='ab_iniciado'&&m.hp>0);if(m){const tr_=[3,4,5].includes(m.d),L=[2,6].includes(m.d);E.push([m.y+(tr_?.6:-.6),7.5,()=>{const X=Math.round(m.x-cx)+(L?(m.d===2?-11:11):0),Y=Math.round(m.y-cy)-36,w=L?.55:1;if(!tr_&&!L){return}poliG(X,Y,'#2e0c14',[-17*w,-10],[0,-25],[17*w,-10],[13*w,11],[0,22],[-13*w,11]);poliG(X,Y,'#a82a26',[-14*w,-9],[0,-21],[0,17],[-11*w,9]);poliG(X,Y,'#d8502c',[0,-21],[14*w,-9],[11*w,9],[0,17]);poliG(X,Y,'#ff9a4a',[-6*w,-9],[0,-15],[5*w,-8],[0,4])}])}};
 const b0=vidaBaloes;vidaBaloes=()=>{b0();if(AB)for(const n of AB.run)if(n.hb&&n.hbt>0&&n.x>cx-40&&n.x<cx+VW+40)bolha(n,n.hb,n.x-cx,n.y-cy-60,Math.min(1,n.hbt*3),'#ffcf5a')};
 const sv=salva;salva=()=>{if(AB)return;sv()};
 const x0=xp;xp=n=>{if(AB&&AB.c&&n!==nec()-S.xp)return;x0(n)};
 const mu0=musica;musica=()=>{if(AB&&!AB.tam&&!(lutaCh>0)&&!(lutaMob>0)){for(const k in MX){MX[k].al=0;MX[k].ve=.6}mq='';if(!mTick)mTick=setInterval(mPasso,50);return}mu0()};
 // os tambores entram no primeiro golpe e ficam até o fim da luta
 const f0=fere;fere=(m,k,a,b)=>{f0(m,k,a,b);if(AB&&!AB.tam){AB.tam=1;lutaMob=5;musica()}};
 const g0=golpe;golpe=b=>{if(AB&&AB.pi){const p=AB.pi;if(p===$('A')&&b===0||BH[b]&&p===BH[b].b)soltaPisca()}g0(b)};
 const e0=esquiva;esquiva=()=>{if(AB&&AB.pi===$('R'))soltaPisca();e0()};
 const q0=quadro;quadro=()=>{q0();if(AB)for(const n of NP)n.mk=null};
 const v0=vai;vai=async function(n,op){if(AB&&AB.c&&!AB.fi)return;if(!M&&abPrecisa()&&S.lv<=3){const r=await v0('ribeira',{});await abreAbertura();return r}return v0(n,op)};
 const a0=abre;abre=v=>{if(AB&&v)return;a0(v)};
 const h0=abreHistoria;abreHistoria=(ab=0)=>{h0(ab);if(!ab&&HUM&&S.ab&&!AB&&JAN)JAN.h.insertBefore(bt('Rever a abertura',()=>{fechaJan();abreAbertura(1)}),JAN.h.lastChild)}}
