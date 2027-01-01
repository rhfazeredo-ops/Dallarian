// Mecânicas das histórias novas: aliados, perseguição, pegadas que somem, escolhas, noite, chuva, objetos de colher, gente que chega e vai, página das pistas.
const velIt=()=>S.eq.reduce((a,k)=>a+((B.it[k]||{}).vel||0),0)+(typeof SEQ!=='undefined'&&SEQ.v||0);
const qAt=i=>{const q=mis(i);return q&&est(q)&&est(q).s==='a'&&!pronta(q)?q:null},qTem=i=>S.q[i]&&S.q[i].s==='a',qFeita=i=>S.q[i]&&S.q[i].s==='d';
// fala curta do herói, em balão
let TITT=0;
function falaH(t,ms=0){const falta=(TITT-performance.now());setTimeout(()=>{const m=tBal(t);BALH={t,r:m,m}},Math.max(ms,falta))}
const falaB=(o,t,s)=>{o.hb=t;o.hbt=s||tBal(t);o.hb0=o.hbt};   // balão em qualquer pessoa, bicho ou aliado
// título grande no meio da tela (chefe, capítulo)
function titulo(a,b='',s=3.4){let e=$('titg');if(e)e.remove();e=el('div');e.id='titg';e.append(el('b','',a));if(b)e.append(el('small','',b));$('app').append(e);BALH=null;TITT=performance.now()+s*1000+300;if(bolC){bolC.style.transition='opacity .3s';bolC.style.opacity=0;setTimeout(()=>bolC.style.opacity=1,s*1000+200)}requestAnimationFrame(()=>e.classList.add('v'));setTimeout(()=>e.classList.remove('v'),s*1000);setTimeout(()=>e.remove(),s*1000+900)}
{const st=el('style');st.textContent=`#titg{position:absolute;left:0;right:0;top:21%;text-align:center;pointer-events:none;opacity:0;transform:translateY(8px);transition:opacity .7s,transform .7s;z-index:6}#titg.v{opacity:1;transform:none}
#titg b{display:block;font-size:30px;line-height:1.1;color:#ffe9b0;text-shadow:0 2px 0 #140d1e,0 0 14px #140d1e,0 0 4px #140d1e;letter-spacing:.3px}#titg small{display:inline-block;margin-top:7px;font-size:14px;color:#fff;background:#140d1ecc;padding:3px 14px;border-radius:9px}
#log.bx{transform:translate(-50%,118px)}#log{transition:transform .2s}
.pisc{animation:pisc .7s infinite alternate!important;z-index:4}@keyframes pisc{from{box-shadow:0 0 0 3px #fff3b0,0 0 10px 4px #ffd23a88}to{box-shadow:0 0 0 7px #ffd23a,0 0 26px 14px #ffd23acc}}
#dicg{position:absolute;right:274px;bottom:40px;background:#fff8e4;color:#2a1c2c;font-weight:800;font-size:14px;padding:6px 12px;border-radius:10px;border:2px solid #c08a2c;pointer-events:none;z-index:6}
#seqg{position:absolute;left:14px;top:128px;color:#ffe27a;font-weight:900;font-size:15px;text-shadow:0 1px 0 #140d1e,0 0 5px #140d1e;pointer-events:none}#seqg i{display:block;height:4px;width:92px;margin-top:3px;background:#140d1eaa;border-radius:3px;overflow:hidden}#seqg i u{display:block;height:100%;background:#ffb040;transform-origin:left}#seqg small{display:block;font-size:10.5px;color:#fff;font-weight:700}
#cegg{position:absolute;inset:0;pointer-events:none;background:radial-gradient(circle at 50% 52%,#3a3438cc 0 7%,#2a262cf4 24%,#1c181e 60%);opacity:0;transition:opacity .25s;z-index:1}`;document.head.append(st)}
// ---------- gente da história que aparece e some na hora certa ----------
const HG=[['beto','campos',4260,1130,()=>qTem('cp_fer3')&&est(mis('cp_fer3')).n>=2||qFeita('cp_fer3')&&!S.q.cp_fer4],['beto','campos',1620,1850,()=>qFeita('cp_fer4')],['pipo','campos',1550,1780,()=>qFeita('h1p7')],
 ['nilo','campos',900,1610,()=>qFeita('cp_tro2')],['recruta1','campos',1100,1600,()=>1],['recruta2','campos',1010,1650,()=>1],['recruta3','campos',820,1560,()=>1]];
for(const[k,m]of HG)if(!ONDE[k])ONDE[k]=[m];
let hgT=0,hgM='';async function poeGente(){const m=id,L=HG.filter(h=>h[1]===id);for(const[k,,x,y,f]of L){const dev=!!f(),n=NP.find(n=>n.k===k&&n.hx===x);if(dev&&!n){const p=vaga(x,y,13,NP.filter(n=>n.k!==k).map(n=>[n.x,n.y]),44,260),o={k,x:p[0],y:p[1],ox:p[0],oy:p[1],r:0,d:0,t:rnd(0,3),w:rnd(1,4),olha:0,hx:x};o.sp=await folha(...spNpc(o));if(id===m&&!NP.some(n=>n.k===k&&n.hx===x))NP.push(o)}else if(!dev&&n)NP=NP.filter(z=>z!==n)}
 if(id==='campos'&&qFeita('rb_lob4')&&!NP.some(n=>n.loba)){const sp=await folha('loba3').catch(()=>folha('lobo'));if(id==='campos'&&!NP.some(n=>n.loba)){NP.push({bicho:1,loba:1,sp,x:1672,y:1716,ox:1672,oy:1716,d:7,t:0,w:9,olha:0,r:0});const s2=await folha('lobo');for(let i=0;i<3;i++)NP.push({bicho:1,loba:1,es:.52,sp:s2,x:1690+i*19,y:1735+(i%2)*9,ox:0,oy:0,d:(i*3)%8,t:i,w:9,olha:0,r:0})}}quadro()}
// ---------- aliados ----------
// modo: olha (fica e vai embora), segue (acompanha de longe), luta (briga do seu lado), foge (corre por um caminho)
let ALI=[];const aliVivo=k=>ALI.find(a=>a.k===k);
async function aliado(o){const m=id;o.sp=await folha(o.b,o.c).catch(()=>folha(o.b2||'lobo'));if(id!==m||aliVivo(o.k))return;ALI.push(Object.assign({d:0,t:rnd(0,3),cd:rnd(.3,1),an:0,es:1,v:150,al:1},o))}
function andaAli(a,x,y,v,dt){const X=x-a.x,Y=y-a.y,q=Math.hypot(X,Y);a.an=0;if(q<4)return 1;const p=X/q*v*dt,r=Y/q*v*dt*.85;a.d=dirDe(X,Y);a.an=1;if(livre(a.x+p,a.y+r)){a.x+=p;a.y+=r}else if(livre(a.x+p,a.y))a.x+=p;else if(livre(a.x,a.y+r))a.y+=r;else{a.pr=(a.pr||0)+dt;if(a.pr>1.2){const z=perto(a.x+X/q*40,a.y+Y/q*40);a.x=z[0];a.y=z[1];a.pr=0}}return 0}
function aliUpd(dt){for(const a of ALI){a.t+=dt;a.cd-=dt;if(a.at>0)a.at-=dt;const q=dist(a,P);
  if(a.modo==='olha'){a.an=0;a.d=dirDe(P.x-a.x,P.y-a.y);a.te=(a.te||3.2)-dt;if(a.te<=0||q<105)a.modo='vai'}
  else if(a.modo==='vai'){if(!a.vx)[a.vx,a.vy]=[a.x+(a.x>P.x?1:-1)*700,a.y+(a.y>P.y?1:-1)*300];a.te=(a.te>-5?a.te:0)-dt;if(andaAli(a,a.vx,a.vy,210,dt)||q>560||a.te<-4.5)a.fim=1}
  else if(a.modo==='segue'){if(q>260)andaAli(a,P.x,P.y,q>420?230:150,dt);else if(q<110)andaAli(a,a.x*2-P.x,a.y*2-P.y,120,dt);else{a.an=0;a.d=dirDe(P.x-a.x,P.y-a.y)}}
  else if(a.modo==='luta'){let m=null,md=a.al>1?250:330;for(const z of MB)if(z.hp>0&&(z.st!=='para'||z.q===a.q)){const u=dist(z,a);if(u<md){md=u;m=z}}
   if(m&&q<460){const r=a.al>1?210:30+m.B.r;if(md>r)andaAli(a,m.x,m.y,a.v,dt);else{a.an=0;a.d=dirDe(m.x-a.x,m.y-a.y);if(a.cd<=0){a.cd=a.al>1?1.5:1.15;a.at=.34;if(a.al>1)TIA.push({x:a.x,y:a.y-24,m,t:0});else{const z=m;setTimeout(()=>z.hp>0&&fere(z,a.f||.22,0,0),170)}}}}
   else{const g=a.g||[46,20];if(q>64+Math.hypot(...g))andaAli(a,P.x+g[0],P.y+g[1],q>200?215:150,dt);else{a.an=0;a.d=P.d}}}
  else if(a.modo==='foge')fogeUpd(a,dt)}
 ALI=ALI.filter(a=>!a.fim);
 for(const f of TIA){f.t+=dt;const X=f.m.x-f.x,Y=f.m.y-20-f.y,q=Math.hypot(X,Y);f.a=Math.atan2(Y,X);if(f.m.hp<=0||f.t>1.4){f.t=9;continue}if(q<14){f.t=9;fere(f.m,.26,0,0);continue}f.x+=X/q*470*dt;f.y+=Y/q*470*dt}TIA=TIA.filter(f=>f.t<5)}
let TIA=[];
function desAli(a){const c=CELULA(a.sp),s=c[0],x=a.x,y=a.y;somb(x,y,(a.npc?11:13)*a.es);g.save();if(a.es!==1){g.translate(x-cx,y-cy);g.scale(a.es,a.es);g.translate(cx-x,cy-y);g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high'}
 const sp=!a.npc&&!a.an&&!(a.at>0)&&I[comI(a.sp)]?comI(a.sp):a.sp,C=CELULA(sp),z=C[0];
 if(a.npc){const lx=a.at>0?DV[a.d][0]*9*Math.sin(a.at/.34*Math.PI):0,ly=a.at>0?DV[a.d][1]*6*Math.sin(a.at/.34*Math.PI):0;cel(a.sp,a.an?4+Math.floor(a.t*(I[a.sp]&&I[a.sp].pv?PVR[a.d]*1.9:11))%8:Math.floor(gt*(I[a.sp]&&I[a.sp].pv?1.6:3))%4,a.d,s,s,x+lx,y+ly,s/2,c[2])}
 else cel(sp,sp!==a.sp?Math.floor(gt*3.4)%4:a.at>0?6+Math.min(3,Math.floor((.34-a.at)*12)):a.an?Math.floor(a.t*(a.k==='loba'&&a.modo!=='luta'?8.5:12))%6:0,a.d,z,z,x,y,z/2,C[2]);g.restore();g.imageSmoothingEnabled=false}
// ---------- guaxinim ----------
const GXV=[[2560,1290],[2300,1230],[2140,1120],[2230,930],[2200,700],[2060,1190],[1900,1480],[1640,1520],[1330,1520],[1200,1260],[1250,1130],[1500,1500],[1740,1740],[1720,1880],[2040,1900],[2240,1720],[2180,1560],[2420,1530],[2560,1440]];
function fogeUpd(a,dt){const q=dist(a,P),e=qAt('rb_sop2');if(!e){a.fim=1;return}
 if(a.w>0){a.w-=dt;a.an=0;a.d=dirDe(P.x-a.x,P.y-a.y);if(q<170)a.w=0;else return}
 const v=a.dis>0?300:q<230?168:110;if(a.dis>0)a.dis-=dt;const p=GXV[a.i];if(andaAli(a,p[0],p[1],v,dt)||Math.hypot(p[0]-a.x,p[1]-a.y)<16){a.i=(a.i+1)%GXV.length;if(q>260)a.w=rnd(.5,1.1)}
 if(Math.random()<dt*7)FX.push({k:'f',x:a.x,y:a.y,vx:rnd(-12,12),vy:-rnd(6,16),t:0,m:.4,c:['#e8d8b0','#c8b088','#a8906c'],s:3});
 if(q<36&&!(a.dis>.2)){const s=est(e);s.n=(s.n||0)+1;tr=Math.max(tr,3);for(let i=0;i<12;i++)pt(a.x,a.y,14,i%2?'#e8e4dc':'#8a8894',90);sfx('pancada',{v:.6,q:1.8});som(980,.25,.1,'triangle',.5);
  if(s.n>=e.o.n){a.fim=1;s.n=e.o.n-1;anda('pega',0,e);falaH('Peguei! ... A panela está cheia de bolacha.')}else{num(a.x,a.y-40,s.n===1?'Quase!':'Largou uma tampa!','#ffe27a');a.dis=1.1;a.i=(a.i+1+Math.floor(rnd(0,3)))%GXV.length;quadro();falaH(s.n===1?'Ei! Devolve!':'Agora você está sem tampa.')}}}
// ---------- objetos de colher ----------
const poliG=(x,y,c,...L)=>{g.fillStyle=c;g.beginPath();for(const[a,b]of L)g.lineTo(x+a,y+b);g.closePath();g.fill()};
const PROP={batata(x,y){g.fillStyle='rgba(30,18,16,.55)';g.beginPath();g.ellipse(x,y-1,17,7,0,0,TAU);g.fill();for(let i=0;i<7;i++){g.fillStyle=(i+Math.floor(gt*3))%3?'#e8501c':'#ffb43c';g.fillRect(x-13+i*4,y-1+(i%3)*2-2,2.6,1.8)}for(const[a,b,s]of[[-7,0,1],[6,1,.9],[0,-5,1.05]]){poliG(x+a,y+b,'#4a3226',[-7*s,0],[-5*s,-6*s],[3*s,-7*s],[8*s,-3*s],[6*s,2*s],[-4*s,3*s]);poliG(x+a,y+b,'#b88244',[-5*s,-1*s],[-3*s,-5*s],[3*s,-6*s],[6*s,-3*s],[1*s,0]);poliG(x+a,y+b,'#e8bc70',[-2*s,-3*s],[1*s,-5*s],[4*s,-4*s],[1*s,-2*s])}},
 tabua(x,y){g.save();g.translate(x,y-3);g.rotate(-.3);poliG(0,0,'#3c281c',[-20,-6],[19,-8],[21,5],[-18,7]);poliG(0,0,'#a8703c',[-18,-5],[17,-7],[18,-1],[-17,1]);poliG(0,0,'#7c4e2a',[-17,1],[18,-1],[19,4],[-17,5]);g.fillStyle='#d8d4e0';g.fillRect(-13,-2,2,2);g.fillRect(12,-3,2,2);g.restore()},
 tigela(x,y){poliG(x,y,'#3c2434',[-9,-8],[9,-8],[6,1],[-6,1]);poliG(x,y,'#d86a4a',[-8,-7],[1,-7],[0,0],[-5,0]);poliG(x,y,'#a84a38',[1,-7],[8,-7],[5,0],[0,0]);g.fillStyle='#fff0d0';g.beginPath();g.ellipse(x,y-8,8,2.6,0,0,TAU);g.fill();g.fillStyle='#e8a848';g.beginPath();g.ellipse(x,y-7.6,6,1.7,0,0,TAU);g.fill()},
 flor(x,y){g.strokeStyle='#3a7a34';g.lineWidth=2.4;for(const[a,h]of[[-6,13],[0,19],[7,14]]){g.beginPath();g.moveTo(x+a*.3,y);g.lineTo(x+a,y-h);g.stroke();for(let i=0;i<4;i++){const u=gt*.25+i*TAU/4+a;poliG(x+a,y-h,i%2?'#fff6e0':'#f4d8a0',[0,0],[Math.cos(u)*7,Math.sin(u)*6],[Math.cos(u+.9)*6,Math.sin(u+.9)*5])}g.fillStyle='#e8a020';g.fillRect(x+a-1.5,y-h-1.5,3,3)}},
 erva(x,y){for(const[a,h]of[[-9,12],[-4,18],[2,20],[7,15],[11,9]]){poliG(x,y,'#5a8a86',[a*.3-2,0],[a,-h],[a*.3+2,0]);poliG(x,y,'#c8ece8',[a*.3-1,0],[a,-h],[a*.3+.6,0])}},
 bota(x,y,e){const r=e.foge>0;g.save();g.translate(x,y);if(r)g.translate(0,-Math.abs(Math.sin(gt*22))*4);poliG(0,0,'#2c1a14',[-7,-19],[4,-19],[5,-8],[13,-5],[13,1],[-7,1]);poliG(0,0,'#8a5430',[-5,-17],[2,-17],[3,-7],[11,-4],[11,-1],[-5,-1]);poliG(0,0,'#b87a48',[-5,-17],[-1,-17],[-1,-2],[-5,-2]);poliG(0,0,'#e0c090',[-7,-20],[4,-20],[4,-16],[-7,-16]);if(r||e.rt){g.fillStyle='#6a5a5c';g.beginPath();g.ellipse(-1,-20,4,3.4,0,0,TAU);g.fill();g.fillStyle='#e8a0a0';g.fillRect(-4,-24,2.4,2.4);g.fillRect(1,-24,2.4,2.4);g.fillStyle='#111';g.fillRect(-2.6,-20.6,1.4,1.4);g.fillRect(.6,-20.6,1.4,1.4)}g.restore()}};
function propEV(e,x,y){somb(e.x,e.y+1,9);const s=(gt*1.3+e.x)%2;PROP[e.q.o.pc](x,y,e);if(s<.5){g.fillStyle='#fff';g.fillRect(x+6,y-20-s*8,2,2)}}
function evUpd(dt){for(const e of EV){const o=e.q&&e.q.o;if(!o||!o.fo||e.t>0||!qAt(e.q.id))continue;if(e.rt===undefined)e.rt=EV.filter(z=>z.q===e.q&&z.rt).length<o.fo&&(est(e.q).n||0)<4?1:0;if(e.rt&&!e.foi&&dist(e,P)<80){e.foi=1;e.foge=2.6;num(e.x,e.y-34,'A bota fugiu!','#ffe27a');som(1500,.12,.06,'square',1.4)}if(e.foge>0){e.foge-=dt;const q=dist(e,P)||1,a=(e.x-P.x)/q*150*dt,b=(e.y-P.y)/q*120*dt;if(livre(e.x+a,e.y))e.x+=a;if(livre(e.x,e.y+b))e.y+=b}}}
// ---------- noite e chuva ----------
let NT=0,NTA=0,CHVV=0,CHVA=0,DIA=0;
const noiteQ=()=>AB?AB.nt:MISS.some(q=>q.o.nt&&q.o.m===id&&est(q)&&est(q).s==='a'&&(q.o.k!=='wave'||ZN&&ZN.q===q&&ZN.on||pronta(q)&&0))?1:0;
function noiteDes(){if(NT>.01&&!M.dg&&!M.int){const k=NT,f=(a,b)=>Math.round(a+(255-a)*(1-k));g.globalCompositeOperation='multiply';g.fillStyle=`rgb(${f(90)},${f(102)},${f(168)})`;g.fillRect(0,0,VW+1,VH+1);g.globalCompositeOperation='lighter';
  const br=(X,Y,r,c,a)=>{if(X<-r||Y<-r||X>VW+r||Y>VH+r)return;const q=g.createRadialGradient(X,Y,2,X,Y,r);q.addColorStop(0,`rgba(${c},${a*k})`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.fillRect(X-r,Y-r,r*2,r*2)};
  for(const[x,y,t]of M.luz)if(t!=='f')br(x-cx,y-cy,t==='b'||t==='b2'?150:74,t==='l'?'255,206,120':'255,160,70',t==='b'?.46:.34);br(P.x-cx,P.y-cy-20,120,'150,170,255',.2);
  if(AB&&AB.fogo){const u=AB.fogo*(.9+.1*Math.sin(gt*3.1)),q=g.createLinearGradient(VW,0,VW*(1-.5-.5*u),0);q.addColorStop(0,`rgba(255,120,40,${.5*u*k})`);q.addColorStop(1,'rgba(255,90,30,0)');g.fillStyle=q;g.fillRect(0,0,VW+1,VH+1)}
  g.globalCompositeOperation='source-over'}
 if(DIA>0){g.globalCompositeOperation='multiply';g.globalAlpha=Math.min(1,DIA);g.fillStyle='#ffd2a0';g.fillRect(0,0,VW+1,VH+1);g.globalAlpha=1;g.globalCompositeOperation='source-over'}
 if(CHVV>.02){g.fillStyle=`rgba(60,80,120,${.2*CHVV})`;g.fillRect(0,0,VW+1,VH+1);g.strokeStyle=`rgba(214,232,255,${.55*CHVV})`;g.lineWidth=1.3;g.beginPath();for(let i=0;i<70;i++){const x=(i*97.3+gt*-130-cx)%VW,y=(i*61.7+gt*620-cy)%VH,X=(x+VW)%VW,Y=(y+VH)%VH;g.moveTo(X,Y);g.lineTo(X-4,Y+15)}g.stroke()}}
// ---------- depois de examinar um ponto ----------
function posExam(q,i){const o=q.o,p=o.px&&o.px[i],h=q.hr&&q.hr[CLASSE];if(h&&h.pt===i)falaH(h.t,300);if(o.ao&&o.ao[i]&&p){diz(o.cri?'Os guardas ouviram!':'Ladrões da Mão Cinzenta!','#ff7a5c');for(const l of o.ao[i])emboscada(q,p[0],p[1],[l])}if(o.cri&&p){for(let j=0;j<(i===0?2:i===1?1:0);j++)aliado({k:'cri'+i+j,b:'zeca',npc:1,es:.7,c:{roupa:[[196,90,90],[90,150,110],[200,160,70]][i+j],cab:[[90,50,36],[236,200,110],[44,36,48]][i+j]},x:p[0]+j*16,y:p[1]+8,modo:'vai',vx:p[0]-700,vy:p[1]+500-j*60})}if(o.seq&&i<o.n-1){som(620,.1,.07,'triangle',1.4);SUM=gt}if(o.to){for(let j=0;j<1;j++);}}
let SUM=0;
// ---------- objetivos novos na seta ----------
const focoQ=()=>{const A=MISS.filter(q=>est(q)&&est(q).s==='a');return A.find(q=>q.id===S.foco)||A.find(q=>pronta(q)&&q.o.k!=='talk'&&(ONDE[q.para]||[])[0]===id)||A.find(q=>q.o.m===id&&!pronta(q))||A.find(q=>q.p)||A[0]};
const doorDe=k=>{const w=ONDE[k];if(!w||w[0]!==id)return null;if(!w[1])return null;const t=w[1].replace(/\d+$/,''),n=+w[1].match(/\d+$/)[0],z=(M.portas||[]).filter(p=>p[2]===t)[n];return z&&{x:z[0],y:z[1]}};
{const r0=rumo;rumo=()=>{if(AB)return AB.alvo||null;if(!P.fan&&!M.dg){const q=focoQ();if(q&&!pronta(q)){const e=est(q);
  if(q.o.k==='fale'){const k=q.o.ps[e.n||0][0],n=NP.find(n=>n.k===k);if(n)return n;if(id==='ribeira'&&!M.int){const d=doorDe(k);if(d)return d}}
  else if(q.o.k==='pega'&&id===q.o.m)return aliVivo('guax')||null;
  else if(q.o.m==='i_taverna'&&!M.int){if(id==='ribeira')return doorDe('rosalva')}
  else if(q.o.k==='collect'&&q.o.m===id){let b=null,md=1e9;for(const w of EV)if(w.q===q&&w.t<=0){const k=dist(w,P);if(k<md){md=k;b=w}}if(b)return b}}}return r0()}}
// ---------- conversa: favores em corrente, escolhas e prêmios da história ----------
{const c0=conversa;conversa=n=>{if(AB)return;if(!n.bicho)for(const q of MISS)if(q.o.k==='fale'&&qAt(q.id)){const e=est(q),p=q.o.ps[e.n||0];if(p[0]===n.k){n.d=dirDe(P.x-n.x,P.y-n.y);n.olha=3;return cena(p[1],()=>anda('fale',0,q))}}c0(n)};
const e0=entrega;entrega=(q,n)=>{const h=q.hr&&q.hr[CLASSE];if(h&&h.fim)falaH(h.t);if(q.es&&!q.es.v)return fala(nomeNpc(n),q.t,q.es.tx,q.es.op.map(([r,gg,f],i)=>[r,()=>{q.es.v=1;q.g=gg;if(f)q.f=f;(S.esc=S.esc||{})[q.id]=i;setTimeout(()=>e0(q,n),10)},1]));e0(q,n)};
const o0=oferece;oferece=(q,n)=>{o0(q,n);};
const p0=premio;premio=q=>{const[x,o]=p0(q);const n=/^(h1p|rb_|cp_)/.test(q.id)?.42:1;return[Math.round(x*(q.xo||1)*n),Math.round(o*(q.xo||1))]};
const d0=dizM;dizM=(k,fim)=>{const q=mis(String(k));if(q&&/^(h1p|rb_|cp_)/.test(q.id)){const h=q.hr&&q.hr[CLASSE];if(h&&h.i===0&&!fim)return falaH(h.t,300);if(q.p||fim)return}d0(k,fim)}}
// ---------- depois que a missão é entregue ----------
const H_POS={h1p7(){som(150,1.6,.1,'sawtooth',1.5);setTimeout(()=>som(190,1.8,.08,'sawtooth',1.4),900)},h1p8(){setTimeout(()=>titulo('O Moinho Parou','A cinza para de sair dos Campos'),500)},h1p9(){if(!S.voo.includes('ribeira'))S.voo.push('ribeira');setTimeout(()=>{diz('Grifo de Ribeira liberado','#ffd23a');const h=HAB.find(h=>h.nv>S.lv);if(h)diz('Nível '+h.nv+': '+h.n,'#9fdcff')},1200)},
 rb_sop2(){setTimeout(()=>{S.conq.panela=1;S.tit='Pega-Panela';diz('Título novo: Pega-Panela','#ffe9a0');salva()},900)},rb_sop3(){pistaF(1)},rb_lav3(){S.broto=S.lv;salva()}};
CONQ.push({i:'panela',n:'Pega-Panela',d:'Alcance o guaxinim que levou a panela da avó da Rosalva.',t:'Pega-Panela',f:()=>qFeita('rb_sop2')?1:0,m:1});
let H_D=null;function histOlha(){const D=new Set(Object.keys(S.q).filter(i=>S.q[i].s==='d'));if(H_D)for(const i of D)if(!H_D.has(i)){const q=mis(i);if(q&&q.nvA&&S.lv<q.nvA)while(S.lv<q.nvA)xp(nec()-S.xp);if(H_POS[i])H_POS[i]()}H_D=D}
// página "O que está faltando"
const PISTF={1:['A nona cadeira','Na mesa da Rosalva cabem oito. Há nove cadeiras. "Sempre teve. Não sei de quem é."']};
function pistaF(n){S.falta=S.falta||[];if(S.falta.includes(n))return;S.falta.push(n);salva();setTimeout(()=>{titulo('O que está faltando','Uma página nova no diário');som(330,1.1,.07,'sine',.75);setTimeout(()=>som(262,1.5,.07,'sine',.7),500)},1100)}
function abreFalta(){const c=janela('O que está faltando');c.className='jc ler';const f=el('div','folha');for(const n of(S.falta||[]).slice().sort((a,b)=>a-b)){const p=PISTF[n];if(p)f.append(el('small','','Pista '+n),el('p','',p[0]+'. '+p[1]))}f.append(el('p','','Tem alguma coisa errada nisto. Ninguém mais parece notar.'));c.append(f)}
{const a0=abreDiario;abreDiario=()=>{a0();if(JAN&&S.falta&&S.falta.length)JAN.h.insertBefore(bt('O que está faltando',abreFalta),JAN.h.lastChild)}}
// ---------- cegueira (saco de cinza) ----------
let CEG=0;const cega=s=>{CEG=Math.max(CEG,s);let e=$('cegg');if(!e){e=el('div');e.id='cegg';$('app').insertBefore(e,$('hud'))}e.style.opacity=1;num(P.x,P.y-86,'Cinza nos olhos!','#d8d0d8')};
{const c0=chBate;chBate=(m,k,z)=>{const inv=P.esqI>0||P.chc>0;c0(m,k,z);if(z&&z.ceg&&!inv&&P.st!=='cai')cega(z.ceg)}}
// ---------- golpes do Vargas, do Iniciado e do Dente-Cego ----------
Object.assign(MAG,{avb_vargas:[{n:'Chuva de Moedas',d:1,i(m){ar({m,x:P.x,y:P.y,r:32,d:.95,te:'sol',cai:1,k:1});for(let i=0;i<7;i++){const p=perto_p(56,190);ar({m,x:p[0],y:p[1],r:31,d:1+i*.12,te:'sol',cai:1,k:1})}}},
 {n:'Saco de Cinza',d:1.15,i(m){ar({m,f:'cone',x:m.x,y:m.y,a:ruma(m),r:185,w:.62,te:'sombra',k:1.15,d:1.15,ceg:2})}},
 {n:'Cobrança',d:3.1,i(m){m.fio=1;m.fiT=.4;num(m.x,m.y-96,'Você me deve!','#ffd23a')},h(m){if(m.fio){m.fio=0;chBate(m,1.7);num(P.x,P.y-86,'Cobrado!','#ffd23a')}}}],
ab_iniciado:[{n:'Rastro de Brasa',d:1.15,i(m){ar({m,f:'linha',x:m.x,y:m.y,a:ruma(m),r:270,w:27,d:1.15,te:'lava',k:1.1,pos:.6})}},
 {n:'Cinza nos Olhos',d:1.25,i(m){ar({m,x:m.x,y:m.y,r:98,d:1.25,te:'sombra',k:.9,ceg:1.6})}},
 {n:'Chamado',d:2,i(m){m.qb=0;num(m.x,m.y-90,'Interrompa!','#ffd23a')},h(m){if(MB.filter(z=>z.k==='ab_seguidor'&&z.hp>0).length<3)poeMobs([0,1].map(i=>{const p=perto(m.x+(i?90:-90),m.y+50);return{k:'ab_seguidor',ox:p[0],oy:p[1],q:m.q||'ab',nv:1,caca:1,some:1}}))}}],
rb_urso:[{n:'Patada',d:.95,i(m){ar({m,f:'cone',x:m.x,y:m.y,a:ruma(m),r:130,w:.8,te:'pedra',k:1.3,d:.95,racha:1})}},{n:'Investida Cega',d:1.1,inv:1,i(m){const a=m.H.a=ruma(m);ar({m,f:'linha',x:m.x,y:m.y,a,r:270,w:32,te:'pedra',k:1.45,pos:.35,racha:1})}},{n:'Peso Morto',d:1.3,i(m){ar({m,x:m.x,y:m.y,r:110,te:'pedra',k:1.4,d:1.3,racha:1})}}]});
function fioUpd(dt){for(const m of MB){if(m.fio){if(m.hp<=0||m.st!=='zona'){m.fio=0;continue}if(dist(m,P)>225){m.fio=0;m.H=null;m.st='caca';m.cd=1.2;num(P.x,P.y-80,'O fio rompeu!','#8ef0a0');som(880,.2,.1,'square',.4);continue}if((m.fiT-=dt)<0){m.fiT=.45;num(P.x+rnd(-14,14),P.y-50,'-'+Math.ceil(rnd(2,9))+' moedas','#ffd98a');P.len=Math.max(P.len||0,.1)}}
  if(m.k==='avb_vargas'&&m.hp>0&&m.hp<m.mhp/3&&!m.fug){m.fug=1;m.st='reza';m.H=null;ARE=[];falaB(m,'Fiquem com tudo! Eu vou embora!');m.fg=[2310,3034];diz('Vargas está fugindo!','#ff9a4a')}
  if(m.fg&&m.hp>0){const q=Math.hypot(m.fg[0]-m.x,m.fg[1]-m.y);m.fgt=(m.fgt||0)+dt;if(q>26&&m.fgt<6){m.st='reza';const X=(m.fg[0]-m.x)/q*190*dt,Y=(m.fg[1]-m.y)/q*190*dt;if(livre(m.x+X,m.y+Y)){m.x+=X;m.y+=Y}else{m.x+=X*.4;m.y+=Y*.4}m.d=dirDe(X,Y);m.anF=1}else{m.fg=0;m.st='caca';m.at=3.4;m.H=null;sfx('pancada',{v:1.2});tr=7;aliado({k:'iria',npc:1,b:GENTE.capita_iria.b,c:GENTE.capita_iria.c,x:2356,y:3040,modo:'luta',f:.3,g:[-60,10],q:'h1p8'}).then(()=>{const a=aliVivo('iria');a&&falaB(a,'Jantou na minha casa.')});setTimeout(()=>m.hp>0&&falaB(m,'Vocês não entendem! Se a cinza não chegar, o Mestre Encapuzado vem buscar a minha alma!'),2600)}}
  if(m.k==='ab_iniciado'&&m.hp>0&&m.hp<m.mhp/2)m.dif=1}}
{const f0=fere;fere=(m,k,vx,vy)=>{const c=m.H&&m.H.s.n==='Chamado'&&!m.H.ok;f0(m,k,vx,vy);if(c&&m.hp>0&&m.H&&++m.qb>=3){m.H=null;m.st='caca';m.cd=1;m.at=1;num(m.x,m.y-90,'Interrompido!','#8ef0a0');som(1100,.2,.1,'square',.5)}}}
// ---------- celeiro abandonado (o da adega) ----------
{const p0=povoa;povoa=n=>{const r=p0(n);if(n==='campos'){const c=M.pecas.find(p=>p[7]==='celeiro'&&!p.ab);if(c){const k=c.slice(),x=2310,y=3020;k[2]=x-c[4]/2;k[3]=y-c[5];k[6]=y-2;k.ab=1;M.pecas=M.pecas.filter(p=>!p.ab);M.pecas.push(k);fecha_(x,y-20,118,92)}}return r}}
// ---------- desenho no chão e na fila ----------
{const c0=pedraChao;pedraChao=()=>{c0();const ve=(x,y,r=200)=>x>cx-r&&y>cy-r&&x<cx+VW+r&&y<cy+VH+r;
 if(id==='campos'){if(ve(2310,3020,400)){g.fillStyle='rgba(24,14,44,.27)';const X=2310-cx,Y=3018-cy;g.beginPath();g.moveTo(X-122,Y);g.lineTo(X+124,Y);g.lineTo(X+230,Y-90);g.lineTo(X+230,Y-190);g.lineTo(X,Y-190);g.closePath();g.fill()}
  // canteiro do Odilon: o broto cresce com o nível do herói
  if((S.broto||qTem('rb_lav3'))&&ve(620,1282)){const X=Math.round(620-cx),Y=Math.round(1282-cy);poliG(X,Y,'#4a3020',[-46,-6],[40,-12],[50,8],[-40,13]);poliG(X,Y,'#6a4630',[-42,-5],[38,-10],[40,-4],[-41,2]);for(let i=0;i<4;i++)poliG(X-30+i*20,Y,'#3a2418',[-5,-7],[3,-8],[6,8],[-2,9]);if(S.broto){const n=Math.min(1,.16+(S.lv-3)/60),h=10+60*n;g.strokeStyle='#4a8a34';g.lineWidth=2+3*n;g.beginPath();g.moveTo(X,Y);g.quadraticCurveTo(X+4,Y-h*.5,X+Math.sin(gt)*2,Y-h);g.stroke();for(let i=0;i<2+Math.floor(n*7);i++){const y=Y-h*(1-i/(3+n*7)),s=(i%2?1:-1)*(6+10*n);poliG(X,y,i%3?'#7ac84a':'#a4e868',[0,0],[s*.6,-5-3*n],[s*1.3,-3],[s*.6,2])}}}
  // barreira da Iara
  const e=S.q.rb_rec1,n=e?e.s==='d'?5:e.n||0:0;if(n&&ve(300,2000))for(const[y,q]of[[1915,Math.ceil(n/2)],[2120,Math.floor(n/2)]])for(let i=0;i<q;i++){const X=Math.round(300+i*13-cx),Y=Math.round(y+(i%2)*10-cy);if(!i){g.fillStyle='rgba(24,14,44,.26)';g.beginPath();g.moveTo(X-26,Y+3);g.lineTo(X+18+q*13,Y+5);g.lineTo(X+48+q*13,Y-12);g.lineTo(X+4,Y-16);g.closePath();g.fill()}
   const t=(c,L)=>poliG(X,Y,c,...L);t('#5a3820',[[-6,2],[-20,-35],[-15,-38],[-11,-37],[5,1]]);t('#b07a44',[[-5,1],[-19,-34],[-15,-37],[-1,1]]);t('#d09a5c',[[-5,1],[-19,-34],[-17.5,-35.6],[-3.4,1]]);t('#8a5a32',[[-1,1],[-15,-37],[-11.6,-36],[4,0]]);
   t('#54341e',[[10,2],[20,-29],[24,-32],[28,-27],[19,3]]);t('#9a6838',[[11,1],[21,-28],[24,-31],[16,2]]);t('#c08a50',[[11,1],[21,-28],[22.4,-29.4],[12.8,1.3]]);t('#7a4c2a',[[16,2],[24,-31],[27,-27],[18.4,2]]);
   t('#54341e',[[-25,-20],[31,-16],[33,-12],[31,-8],[-25,-13]]);t('#b88048',[[-24,-19],[31,-15],[31,-12],[-24,-16]]);t('#8a5a32',[[-24,-16],[31,-12],[30,-9],[-24,-14]]);g.fillStyle='#e0dce8';g.fillRect(X-13,Y-17,2,2);g.fillRect(X+21,Y-14,2,2)}
  for(const q of[mis('cp_tro2')])if(qAt(q.id)){const px=q.o.px||{},v=(est(q).v||[]).length,a=v?px[v-1]||q.o.pt[v-1]:null,b=q.o.pt[v];if(b){const de=a||[1000,1540],k=Math.max(.16,1-(gt-SUM)/26);const L=Math.hypot(b[0]-de[0],b[1]-de[1]),u=Math.atan2(b[1]-de[1],b[0]-de[0]);for(let s=26;s<L-10;s+=34){const X=de[0]+Math.cos(u)*s-cx,Y=de[1]+Math.sin(u)*s-cy;if(X<-20||Y<-20||X>VW+20||Y>VH+20)continue;g.save();g.translate(X,Y);g.rotate(u);g.globalAlpha=k*.75;g.fillStyle='#3a2a1c';g.beginPath();g.ellipse(0,0,8,4,0,0,TAU);g.fill();g.beginPath();g.ellipse(-9,0,3.6,3.2,0,0,TAU);g.fill();g.restore()}}}}
 // lavoura do vizinho queimando: mancha de palha queimada no chão
 const q3=mis('h1p3');if(id==='campos'&&q3&&qTem('h1p3'))for(const i in q3.o.px){const[a,b]=q3.o.px[i];if(!ve(a,b))continue;const X=a-cx,Y=b-cy;g.fillStyle='rgba(38,24,20,.55)';g.beginPath();for(let j=0;j<14;j++){const u=j*TAU/14,r=.8+.28*Math.sin(j*2.7+i*3);g.lineTo(X+Math.cos(u)*62*r,Y-8+Math.sin(u)*26*r)}g.closePath();g.fill();g.fillStyle='rgba(20,12,12,.5)';g.beginPath();for(let j=0;j<11;j++){const u=j*TAU/11,r=.8+.3*Math.sin(j*3.1+i);g.lineTo(X+Math.cos(u)*40*r,Y-8+Math.sin(u)*17*r)}g.closePath();g.fill();for(let j=0;j<9;j++){g.fillStyle=j%2?'#c8783a':'#6a3a22';g.fillRect(X+Math.sin(j*5.1)*44,Y-8+Math.cos(j*3.7)*17,3,1.6)}}};
 const a0=pedraAr;pedraAr=()=>{a0();for(const m of MB)if(m.fio&&m.hp>0){const X=m.x-cx,Y=m.y-cy-34,x=P.x-cx,y=P.y-cy-26,k=1-Math.min(1,dist(m,P)/225);for(const[c,w]of[['#5a3a10',5],['#ffd24a',2.6]]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(X,Y);g.quadraticCurveTo((X+x)/2,(Y+y)/2+44*k+Math.sin(gt*20)*3,x,y);g.stroke()}}
  for(const f of TIA){g.save();g.translate(f.x-cx,f.y-cy);g.rotate(f.a||0);g.strokeStyle='#6a4a2c';g.lineWidth=2.4;g.beginPath();g.moveTo(-16,0);g.lineTo(6,0);g.stroke();poliG(0,0,'#e8ecf4',[5,-3.5],[13,0],[5,3.5]);poliG(0,0,'#e84a4a',[-18,-4],[-11,0],[-18,4]);g.restore()}}}
PISTI.queimado=[0,1,1,0,46];
{const s0=segQ;segQ=E=>{s0(E);const q3=mis('h1p3');if(id==='campos'&&q3&&qAt('h1p3'))for(const i in q3.o.px)if(!(est(q3).v||[]).includes(+i)){const[a,b]=q3.o.px[i];if(a<cx-120||a>cx+VW+120||b<cy-60||b>cy+VH+120)continue;for(const[u,v,h,w]of[[-40,-14,34,12],[30,-18,40,13],[-8,-10,52,17],[46,-2,28,10],[-30,2,30,11]])E.push([b+v,7.5,()=>{chama_(a+u-cx,b+v-cy,h*(1+.12*Math.sin(gt*7+u)),w,['#5a1410','#e8501c','#ffa834','#fff0a0'],u+(+i)*3);if(Math.random()<.05)FX.push({k:'f',x:a+u,y:b-h,vx:rnd(4,14),vy:-rnd(20,40),t:0,m:1.3,c:['#5a5058','#6a6068','#7a7078'],s:5,a:.5})}])}for(const a of ALI)if(I[a.sp]&&a.x>cx-90&&a.y>cy-90&&a.x<cx+VW+90&&a.y<cy+VH+120)E.push([a.y,7.5,()=>desAli(a)])}}
{const b0=vidaBaloes;vidaBaloes=()=>{b0();const u=AW/VW;for(const o of[...NP,...ALI,...MB,...(ESC?[ESC]:[])])if(o.hb&&o.hbt>0){const x=Math.round(o.x-cx),y=Math.round(o.y-cy)-(o.B&&o.B.g?104:o.b==='loba3'?44:o.B&&o.B.es?86:62*((GENTE[o.k]||{}).es||1));if(x<-60||y<-30||x>VW+60||y>VH+60)continue;bolha(o,o.hb,x,Math.max(y,(lutaCh>0||AB?84:60)/u),Math.min(1,o.hbt*3,(o.hb0-o.hbt)*6+.2),'#ffcf5a')}}}
// ---------- relógio das cenas ----------
let h2T=0;
{const p1=perto_;perto_=()=>{p1();if(AB){$('C').hidden=true;alvoC=null}};const vc=vejaConq;vejaConq=q=>{if(AB||TITT>performance.now())return;vc(q)}}
{const m0=missoesUpd;missoesUpd=dt=>{m0(dt);aliUpd(dt);evUpd(dt);fioUpd(dt);for(const o of[...NP,...ALI,...MB,...(ESC?[ESC]:[])])if(o.hbt>0)o.hbt-=dt;
 NTA=noiteQ();NT+=(NTA-NT)*Math.min(1,dt*(AB?3:1.1));CHVV+=(CHVA-CHVV)*Math.min(1,dt*.8);if(DIA>0)DIA-=dt*.16;if(CEG>0){CEG-=dt;if(CEG<=0){const e=$('cegg');if(e)e.style.opacity=0}}
 if(!AB&&!M.dg){ // emboscada no caminho
  for(const q of MISS){const c=q.o.cil;if(!c||q.o.m!==id||q.cil||!qTem(q.id))continue;if(Math.hypot(P.x-c[0],P.y-c[1])<c[2]&&Math.hypot(P.x-c[0],P.y-c[1])>220){q.cil=1;diz(c[4],'#ff7a5c');emboscada(q,P.x,P.y,c[3])}}
  // o menino que não para de falar
  if(ESC&&ESC.on&&ESC.q.o.fl){ESC.fl=(ESC.fl===undefined?1.2:ESC.fl)-dt;if(ESC.fl<=0){const L=ESC.q.o.fl,i=ESC.fi=(ESC.fi===undefined?-1:ESC.fi)+1;if(i<L.length){falaB(ESC,L[i]);ESC.fl=tBal(L[i])+rnd(1.2,2.2)}else ESC.fl=99}}
  // Meia-Noite vem atrás: dá para lutar ou jogar o pão
  if(ESC&&ESC.on&&ESC.q.o.mn&&!ESC.mn&&1-Math.hypot(ESC.x-ESC.f[0],ESC.y-ESC.f[1])/ESC.i0>.35){ESC.mn=1;diz('O Meia-Noite vem correndo atrás do Beto!','#ffb070');emboscada(ESC.q,ESC.x,ESC.y,[['hx_campos',1]])}
 }
 $('log').classList.toggle('bx',!!BALH||TITT>performance.now());
 if((h2T-=dt)<=0){h2T=.5;histOlha();if(!AB&&!M.int&&!M.dg){poeGente();aliRegras()}
  const q=qAt('cp_fer1');if(q&&id==='campos'){const e=est(q);e.ch=(e.ch===undefined?q.o.chv:e.ch)-.5;CHVA=e.ch<=0?1:e.ch<20?.35:0;if(e.ch===20)diz('O céu está fechando...','#bfe0ff');if(e.ch===0)diz('A chuva chegou! As flores ainda servem.','#bfe0ff')}else CHVA=0}}}
// quem acompanha você em cada missão
function aliRegras(){const cam=id==='campos';const tira=k=>{for(const a of ALI)if(a.k===k)a.fim=1};
 // loba de três patas
 const l1=qAt('rb_lob1');if(cam&&l1&&(est(l1).n||0)>=4&&!est(l1).lb&&P.fora<4){est(l1).lb=1;const p=perto(P.x+(P.x>M.w/2?-230:230),P.y-60);aliado({k:'loba',b:'loba3',x:p[0],y:p[1],modo:'olha'}).then(()=>diz('Uma loba de três patas olha para você.','#d8e4f4'))}
 if(cam&&qAt('rb_lob2')){if(!aliVivo('loba')){const p=perto(P.x-240,P.y+80);aliado({k:'loba',b:'loba3',x:p[0],y:p[1],modo:'segue'})}}
 else if(cam&&qTem('rb_lob4')&&est(mis('rb_lob4')).n<1){if(!aliVivo('loba')&&Math.hypot(P.x-3600,P.y-3280)<620)aliado({k:'loba',b:'loba3',x:3690,y:3360,modo:'luta',f:.34,g:[-54,24],v:175,q:'rb_lob4'})}
 else{const a=aliVivo('loba');if(a&&a.modo!=='olha'&&a.modo!=='vai')a.modo='vai'}
 const toca=cam&&(qAt('rb_lob3')||qTem('rb_lob3')||qTem('rb_lob4')||qFeita('rb_lob3')&&!qFeita('rb_lob4'));if(toca&&!aliVivo('fi0'))for(let i=0;i<3;i++)aliado({k:'fi'+i,b:'lobo',es:.5,x:3664+i*26,y:3352+(i%2)*10,d:i*2,modo:'fica'});if(!toca)for(let i=0;i<3;i++)tira('fi'+i);
 if(cam&&qAt('rb_lob3')&&!aliVivo('mae'))aliado({k:'mae',b:'loba3',x:3650,y:3385,modo:'fica'});if(!(cam&&qTem('rb_lob3')))tira('mae');
 // Lyssa e Iara com o arco, recrutas com a bandeira
 const ly=cam&&(qAt('h1p4')&&Math.hypot(P.x-2310,P.y-3090)<560);if(ly&&!aliVivo('lyssa'))aliado({k:'lyssa',npc:1,b:'lyssa',x:2160,y:3060,modo:'luta',al:2,g:[-70,-20],q:'h1p4'}).then(()=>{const a=aliVivo('lyssa');a&&falaB(a,'Eu cuido da saída!')});if(!ly&&!(cam&&qTem('h1p4')))tira('lyssa');
 const ia=cam&&qAt('rb_rec2')&&ZN&&ZN.on;if(ia&&!aliVivo('iara'))aliado({k:'iara',npc:1,b:'iara',x:330,y:1990,modo:'luta',al:2,g:[-80,-10],q:'rb_rec2'}).then(()=>{const a=aliVivo('iara');a&&falaB(a,'Daqui ninguém passa!')});if(!ia)tira('iara');
 const rc=cam&&qAt('cp_tro4')&&Math.hypot(P.x-820,P.y-2860)<1700;for(let i=0;i<4;i++){if(rc&&!aliVivo('rec'+i))aliado({k:'rec'+i,npc:1,b:'guarda',x:P.x-40+i*26,y:P.y+40,modo:'luta',f:.12,g:[-60+i*40,38+(i%2)*16],v:170,q:'cp_tro4',ban:i===0}).then(()=>{if(i===0){const a=aliVivo('rec0');a&&falaB(a,'Tropa! Para a frente! Para a FRENTE!')}});if(!rc)tira('rec'+i)}
 // Odilon plantando
 const od=cam&&qAt('rb_lav3');if(od&&!aliVivo('odil'))aliado({k:'odil',npc:1,b:'odilon',x:672,y:1288,d:6,modo:'fica'}).then(()=>{const a=aliVivo('odil');a&&falaB(a,'Me dê o minuto.')});if(!od)tira('odil');
 // guaxinim
 if(id==='ribeira'&&qAt('rb_sop2')&&!aliVivo('guax'))aliado({k:'guax',b:'guaxinim',b2:'raposa',x:2560,y:1290,i:1,w:.6,modo:'foge',es:1});
 // Iria some depois do Vargas
 if(!qTem('h1p8'))tira('iria')}
{const v0=vai;vai=async function(n,op){ALI=[];TIA=[];CHVA=0;const r=await v0(n,op);if(M&&!AB&&!M.int&&!M.dg)await poeGente();return r}}
// jogar o pão para o Meia-Noite
{const p0=perto_;perto_=()=>{p0();if(AB||conv)return;const m=ESC&&ESC.q.o.mn&&MB.find(m=>m.k==='hx_campos'&&m.hp>0&&m.q===ESC.q.id);if(m&&dist(m,P)<230&&!m.comeu){const pao=['pao','pao_beto','batata_assada','torta'].find(k=>S.inv.some(s=>s[0]===k));if(!pao)return;$('C').textContent='Jogar pão';$('C').hidden=false;alvoC={t:'Jogar pão',o:m,f:()=>{const s=S.inv.find(s=>s[0]===pao);if(--s[1]<1)S.inv.splice(S.inv.indexOf(s),1);m.comeu=1;m.st='reza';m.q=null;m.some=1;num(m.x,m.y-50,'Nhoc!','#ffe27a');falaB(ESC,'Ele gostou! Joga outro depois.');som(300,.2,.1,'square',.6);const q=ESC.q;setTimeout(()=>{MB=MB.filter(z=>z!==m);aliado({k:'mnoite',b:'lobo_g',x:m.x,y:m.y,modo:'segue'})},1500)}}}}}
