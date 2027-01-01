// Combate mais solto: andar enquanto ataca (mais devagar) e esquiva com rolamento, para todos os heróis e formas, desde o nível 1.
const ESQ={T:.44,INV:.38,CD:1.8,V:430,cd:0,f:0,b:null,u:null,uv:-1};
const passoP=(a,b)=>{if(livre(P.x+a,P.y+b)){P.x+=a;P.y+=b;return 1}if(livre(P.x+a,P.y)){P.x+=a;return 1}if(livre(P.x,P.y+b)){P.y+=b;return 1}return 0};
const podeEsq=()=>!(pausa||conv||VOO||P.fan||P.st==='cai'||P.esq>0||P.sen||P.pre>0||chVel()<=0);
function esquiva(){if(ESQ.cd>0||!podeEsq())return;
 if(P.st==='atk'&&P.s>1){ESQ.f=.45;return}   // no meio de uma habilidade: rola assim que ela acabar
 ESQ.f=0;if(P.st==='atk'&&!P.h)P.cd[0]=0;if(montado){montado=null;botoes()}P.canal=P.come=null;let x=P.mx,y=P.my;if(!x&&!y)[x,y]=DV[P.d];else if(P.conf>0){x=-x;y=-y}const h=Math.hypot(x,y)||1;
 P.ex=x/h;P.ey=y/h;P.d=dirDe(P.ex,P.ey);P.esq=ESQ.T;P.esqI=ESQ.INV;P.esqN=0;P.st='idle';P.t=0;P.h=0;ESQ.cd=ESQ.CD;ESQ.gh=0;som(520,.2,.09,'sine',.45);som(190,.16,.05,'triangle',.6);poEsq(9)}
const poEsq=n=>{for(let i=0;i<n;i++)FX.push({k:'f',x:P.x+rnd(-9,9),y:P.y+rnd(-3,3),vx:-(P.ex||0)*rnd(10,60)+rnd(-14,14),vy:-(P.ey||0)*rnd(5,30)-rnd(6,24),t:0,m:rnd(.25,.5),c:['#fff6dc','#d8c8a8','#a8957a'],s:3})};
{const g0=golpe;golpe=b=>{if(P.esq>0){ESQ.gb=b;return}g0(b)};
 const a0=apanha;apanha=(m,k)=>{if(P.esqI>0){if(!P.esqN){P.esqN=1;num(P.x,P.y-64,'Esquivou!','#bff4ff');som(900,.12,.05,'sine',1.5)}return}a0(m,k)};
 const alt0=altoAv;altoAv=()=>alt0()+(P.ant>0?Math.abs(Math.sin(P.ant*15))*2.6:0);
 const u0=upd;upd=dt=>{const gt0=gt,x0=P.x,y0=P.y,s0=P.s,at=P.st==='atk',mx=P.mx,my=P.my,rol=P.esq>0;
  if(rol)P.mx=P.my=0;
  if(at&&P.s<2&&!P.h&&(mx||my)&&!(P.al&&P.al.hp>0))P.d=P.conf>0?dirDe(-mx,-my):dirDe(mx,my);   // sem alvo, o golpe sai para onde o dedo aponta
  u0(dt);
  if(rol){if(!P.mx&&!P.my){P.mx=mx;P.my=my}}
  if(gt===gt0||VOO)return;
  if(ESQ.cd>0)ESQ.cd=Math.max(0,ESQ.cd-dt);P.esqI=Math.max(0,(P.esqI||0)-dt);
  if(rol){const p=1-P.esq/ESQ.T,v=ESQ.V*(1.15-.75*p)*dt*(P.pre>0||chVel()<=0?0:1);passoP(P.ex*v,P.ey*v*.82);ESQ.gh-=dt;if(ESQ.gh<=0){ESQ.gh=.05;COR.R.push({x:P.x,y:P.y,q:5,d:P.d,t:.06,t0:P.t})}P.esq-=dt;
   if(P.esq<=0||P.st==='cai'){P.esq=0;poEsq(7);if(P.st!=='cai'&&ESQ.gb!=null){const b=ESQ.gb;ESQ.gb=null;golpe(b)}}}
  // anda atacando: golpe comum a 60%, habilidade a 42%; quem já se move sozinho na habilidade (saltos, investidas) não é empurrado
  P.ant=0;if(at&&P.st==='atk'&&P.s===s0&&(mx||my)&&!conv&&!pausa&&P.x===x0&&P.y===y0&&!(P.pre>0)){const v=132*chVel()*velForma()*(1+cm('vel'))*(P.s<2?.6:.42)*dt*(P.conf>0?-1:1);if(v&&passoP(mx*v,my*v*.82)){P.ant=P.t+.001;if(Math.random()<dt*9)FX.push({k:'f',x:P.x+rnd(-7,7),y:P.y,vx:-mx*rnd(5,24),vy:-rnd(5,14),t:0,m:rnd(.2,.36),c:['#d8c8a8','#a8957a'],s:2})}}
  if(ESQ.f>0){ESQ.f-=dt;if(P.st!=='atk')esquiva()}
  lutaUpd(dt);
  if(ESQ.u){const k=Math.round(ESQ.cd/ESQ.CD*60);if(k!==ESQ.uv){ESQ.uv=k;ESQ.u.style.transform=`scaleY(${k/60})`}}};
 const c0=chBate;chBate=(m,k,z)=>{if(P.esqI>0){if(!(P.chc>0))apanha(m,k);return}c0(m,k,z)}}
// desenho: o herói dá uma volta sobre si mesmo, encolhido e com um pulinho. De lado gira; para cima e para baixo vira cambalhota (achata e desvira)
function esqPre(){if(!(P.esq>0)||h3V()&&!(FL&&P.forma&&!EFL.forma3?.()))return 0;const p=1-P.esq/ESQ.T,e=p<.5?2*p*p:1-2*(1-p)*(1-p),a=e*TAU,X=Math.round(P.x-cx),Y=Math.round(P.y-cy),al=[34,40,44,30][P.forma||0]*.72,h=Math.sin(p*Math.PI)*11,k=1-.2*Math.sin(p*Math.PI),st=P.st,t=P.t;
 g.save();g.translate(X,Y-al*k-h);if(Math.abs(P.ex)>.35){g.rotate(a*Math.sign(P.ex));g.scale(k,k)}else{const c=Math.cos(a);g.scale(k,k*(Math.abs(c)<.3?.3*(c<0?-1:1):c))}g.translate(-X,-Y+al);P.st='run';P.t=.09;return()=>{g.restore();P.st=st;P.t=t}}
// botão: ao lado dos outros, dentro do alcance do polegar
const ESQ_IC='<svg viewBox="0 0 48 48" style="width:84%;height:84%;pointer-events:none" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M10 30a15 15 0 1 1 9 9" stroke="#140d1e" stroke-width="8"/><path d="M10 30a15 15 0 1 1 9 9" stroke="#ffe9a6" stroke-width="4.4"/><path d="M4 23l6 9 9-5" stroke="#140d1e" stroke-width="7"/><path d="M4 23l6 9 9-5" stroke="#ffe9a6" stroke-width="4"/><circle cx="28" cy="19" r="4.4" fill="#8fe6ff" stroke="#140d1e" stroke-width="1.6"/><path d="M21 31c1-6 4-8 8-7 3 1 4 4 2 7z" fill="#8fe6ff" stroke="#140d1e" stroke-width="1.6"/></svg>';
{const b0=botoesHab;botoesHab=function(){b0();const b=document.createElement('button');b.id='R';b.setAttribute('aria-label','Esquivar');b.innerHTML=ESQ_IC+'<u></u><s>Y</s>';const lg=sabe(4)?259:201;   // sem a 4ª habilidade ainda, fica colado no B
 b.style.cssText='width:54px;height:54px;right:'+lg+'px;bottom:35px;display:grid;place-items:center;padding:0';b.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();esquiva()});$('hb').append(b);const C=$('C');C.style.right='';const r=parseFloat(getComputedStyle(C).right)||0;C.style.right=Math.max(r,lg+66)+'px';   // Falar, Ler, Abrir... ficam à esquerda da esquiva
 $('hb').append(b);ESQ.u=b.querySelector('u');ESQ.uv=-1}}
addEventListener('keydown',e=>{if((e.key==='c'||e.key==='l')&&!e.repeat)esquiva()});
if(M||$('hb').childElementCount)botoesHab();
