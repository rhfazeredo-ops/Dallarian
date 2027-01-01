// Heróis em low poly liso (Dallarian e Lyandra iniciais) e os efeitos novos das habilidades deles.
// Folhas compactas: lpt.js diz onde está cada quadro (feito por jogo_lp/junta.py). O resto do jogo continua pedindo os recortes antigos (138/160) e aqui eles são traduzidos.
const LPX=!FORA||LY,LPN={parado:8,correr:12,g1:14,g2:14,h2:8,h3:9,h4:8,h5:6,h6:10};
// tempo da habilidade -> ponto do movimento, para a pose-chave cair no instante do efeito
const LPW=LY?{2:[.2,.5,.56],3:[.3,.58,.62],4:[.27,.54,.72],6:[.32,.58,1]}:{2:[.17,.63,.52],3:[.35,.7,.62],4:[.2,.5,.56],6:[.3,.63,1]};
let LPH=null,lpGol=()=>{},lpPart=()=>{};
const lpI=()=>{const s=I[SP()];return s&&s.pk?s.pk:null};
// volta à guarda: três quadros curtos depois que o golpe termina (só se a pessoa ficar parada)
let lpU=null,lpUt=-9;
function lpAgora(){const r=lpCru();if(P.st==='atk'){lpU=P.s<2||P.s===2||P.s===4||P.s===6?'v'+r[0]:null;lpUt=gt}else if(P.st==='idle'&&lpU){const i=Math.floor((gt-lpUt)/.05);if(i<3)return[lpU,Math.max(0,i)];lpU=null}else lpU=null;return r}
function lpCru(){if(P.st==='run')return['correr',Math.floor(P.t*(correndo()?28.5:21))%12];if(P.st==='atk'){if(P.s<2)return[P.s||P.gv?'g2':'g1',Math.min(13,Math.floor(P.t/.64*13+.5))];if(P.s===5)return['h5',Math.floor(P.t*18)%6];const w=LPW[P.s],T=P.t,x=T<w[0]?T/w[0]*w[1]:w[1]+(1-w[1])*Math.min(1,(T-w[0])/(w[2]-w[0])),n=LPN['h'+P.s];return['h'+P.s,Math.min(n-1,Math.round(x*(n-1)))]}return['parado',Math.floor(gt*4)%8]}
const lpVelho=(c,a,b)=>{const col=a/c|0,l=b/c|0;if(c===138){const q=l%2*14+col;return[q<4?['parado',q*2]:q<12?['correr',Math.floor((q-4)*1.5)]:q<20?['g1',[0,2,4,6,7,8,9,12][q-12]]:['g2',[0,2,4,6,7,8,9,12][(q-20)%8]],l>>1]}const q=l%2*12+col;return[q<5?['h2',Math.round(q*7/4)]:q<11?['h3',Math.round((q-5)*8/5)]:q<16?['h4',Math.round((q-11)*7/4)]:q<19?['h5',(q-16)*2]:['h6',Math.round((q-19)*9/4)],l>>1]};
{const K=CanvasRenderingContext2D.prototype,f=K.drawImage;K.drawImage=function(i,a,b,c,d,e,h,l,m){const k=i.pk;
 if(!k||l===undefined){if(!i.liso)return f.apply(this,arguments);const v=this.imageSmoothingEnabled;this.imageSmoothingEnabled=true;f.apply(this,arguments);this.imageSmoothingEnabled=v;return}
 const z=i.pz||1,H=LPH&&!k.sela?LPH:null,o=k.sela?[['sela',0],b/c|0]:lpVelho(c,a,b),n=H||o[0],p=k.pai||k,q=p.c[n[0]+'_'+n[1]+'_'+o[1]];if(!q)return;let im=i;if(q[6]!==k.pg){im=i.alma?i.alma[q[6]]:I[q[6]];if(!im)return}
 const s=l/c,S_=s/2.5,ax=c===160?80:69,ay=c===160?109:91,v=this.imageSmoothingEnabled;this.imageSmoothingEnabled=true;const hd=im.hd,pk=im.pk;im.hd=im.pk=undefined;
 f.call(this,im,q[0]*z,q[1]*z,q[2]*z,q[3]*z,e+ax*s+q[4]*S_,h+ay*s+q[5]*S_,q[2]*S_,q[3]*S_);im.hd=hd;im.pk=pk;this.imageSmoothingEnabled=v}}
// ---- cópia azulada (rastro da corrida e espírito): uma folha pequena por página ----
{const v0=veste;veste=async()=>{
 // o modelo novo aparece sozinho uma vez, mesmo para quem já usava outra roupa (depois a pessoa troca à vontade)
 if(LPX&&!S.lpv){S.lpv=1;S.roupa=0}await v0();const s=I[SP()];if(!s||!s.pk)return;const A={};for(const n of[SP(),SP()+'_hab']){const o=I[n],a=document.createElement('canvas');a.width=Math.ceil(o.width*.62);a.height=Math.ceil(o.height*.62);const h=a.getContext('2d'),hd=o.hd,pk=o.pk;o.hd=o.pk=undefined;h.imageSmoothingEnabled=true;h.drawImage(o,0,0,a.width,a.height);o.hd=hd;o.pk=pk;h.globalCompositeOperation='source-atop';h.fillStyle='rgba(120,190,255,.62)';h.fillRect(0,0,a.width,a.height);a.pk=pk;a.pz=.62;a.alma=A;A[n]=a}window.ALMA=A[SP()]}}
const EFL={};
{
// ================= efeitos lisos =================
const P_=(a,b,c,d,e)=>({a,b,c,d,e}),C0=LY?P_('#fffbe6','#ffd76a','#ff9a34','#ef4a26','#8a1c1c'):GU?P_('#fff0d8','#ffb070','#ff6a3c','#d8302c','#5a0c1c'):KZ?P_('#f2ffff','#a8ecff','#4cc0ff','#2a6ae8','#1c3a8a'):DR?P_('#fbffe0','#c8f48a','#7ed24e','#3a9a4c','#1c5a34'):AQ?P_('#fffbe0','#ffd86a','#ff9f30','#e8702c','#7a3010'):AR?P_('#fff4ff','#e4b0ff','#b45cff','#7a2ee0','#3a1470'):MF?P_('#fff6c8','#ffce50','#ff922a','#ee4a1e','#8c1c1c'):GL?P_('#f6feff','#b8ecff','#6cc0fa','#3a80dc','#23509c'):BX?P_('#fbeeff','#d09aff','#9a48f0','#5f1eb0','#2a0c52'):FL?P_('#fffaff','#e4c8ff','#b884f0','#7e48c8','#42206e'):P_('#fffdf0','#ffe48a','#ffc23c','#f0901c','#8a4a10'),CAZ=P_('#e8fcff','#9cecff','#3ea4ff','#2a6af0','#1a3a8a'),QU='#ffffff';let C_=C0,cM=null;
// skin Carmesim, Estelar etc.: as mesmas luzes na cor da skin (regra do corskin.js)
const hexT=c=>{const m=/(\d+)\D+(\d+)\D+(\d+)/.exec(csTx(c));return m?'#'+m.slice(1).map(n=>(+n).toString(16).padStart(2,'0')).join(''):c},TXM=new Map(),tx=c=>{if(!CSK)return c;let o=TXM.get(c);if(!o)TXM.set(c,o=hexT(c));return o};
const tinge=()=>{const k=CSK||(MF&&HEROI.art[roupa()]==='maga_azul'?'az':0);if(k===cM)return;cM=k;TXM.clear();C_=CSK?Object.fromEntries(Object.entries(C0).map(([k,v])=>[k,k==='c'?mixc(hexT(v),'#ffffff',.2):k==='b'?mixc(hexT(v),'#ffffff',.14):hexT(v)])):k?CAZ:C0};
const rgba=(h,a)=>`rgba(${parseInt(h.slice(1,3),16)},${parseInt(h.slice(3,5),16)},${parseInt(h.slice(5,7),16)},${a})`,sv=k=>k*k*(3-2*k),l1=v=>Math.max(0,Math.min(1,v)),sm=(i,k=1)=>{const v=Math.sin(i*127.1*k+i*i*3.7)*43758.5453;return v-Math.floor(v)};
const mixc=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-t)+parseInt(b.slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join(''),CB={},MXM=new Map(),mix=(a,b,t)=>{t=Math.round(l1(t)*24)/24;const k=a+b+t;let o=MXM.get(k);if(!o){if(MXM.size>3000)MXM.clear();MXM.set(k,o=mixc(a,b,t))}return o};const bola=c=>CB[c]||(CB[c]=(()=>{const a=document.createElement('canvas');a.width=a.height=64;const h=a.getContext('2d'),q=h.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,rgba(c,1));q.addColorStop(.35,rgba(c,.45));q.addColorStop(.7,rgba(c,.11));q.addColorStop(1,rgba(c,0));h.fillStyle=q;h.fillRect(0,0,64,64);a.liso=1;return a})());
const coluna=c=>CB['|'+c]||(CB['|'+c]=(()=>{const a=document.createElement('canvas');a.width=64;a.height=256;const h=a.getContext('2d'),q=h.createLinearGradient(0,0,64,0);for(const[p,v]of[[0,0],[.2,.1],[.36,.45],[.5,1],[.64,.45],[.8,.1],[1,0]])q.addColorStop(p,rgba(c,v));h.fillStyle=q;h.fillRect(0,0,64,256);h.globalCompositeOperation='destination-in';const w=h.createLinearGradient(0,0,0,256);w.addColorStop(0,'rgba(0,0,0,0)');w.addColorStop(.35,'rgba(0,0,0,.7)');w.addColorStop(.92,'#000');w.addColorStop(1,'rgba(0,0,0,.2)');h.fillStyle=w;h.fillRect(0,0,64,256);a.liso=1;return a})());
let BR_=0;const brilha=f=>{BR_=1;try{acende(f)}finally{BR_=0}};
const luz=(x,y,r,c,a,sy=1)=>{a*=.62;if(BR_||a<=.01||r<=0)return;g.globalCompositeOperation='lighter';g.globalAlpha=Math.min(1,a);g.drawImage(bola(c),x-r,y-r*sy,r*2,r*2*sy);g.globalCompositeOperation='source-over';g.globalAlpha=1};
const facho=(x,y,w,h,c,a)=>{a*=.8;if(BR_||a<=.01||w<=0)return;g.globalCompositeOperation='lighter';g.globalAlpha=Math.min(1,a);g.drawImage(coluna(c),x-w,y-h,w*2,h);g.globalCompositeOperation='source-over';g.globalAlpha=1};
const poli=(L,c,a=1)=>{g.globalAlpha=a;g.fillStyle=c;g.beginPath();for(const p of L)g.lineTo(p[0],p[1]);g.closePath();g.fill();g.globalAlpha=1};
// lasca facetada de luz (losango com um lado claro e outro escuro)
const lasca=(x,y,s,r,a,c1=C_.a,c2=C_.c)=>{if(a<=.01)return;const q=Math.cos(r),z=Math.sin(r),p=(u,v)=>[x+(q*u-z*v)*s,y+(z*u+q*v)*s];poli([p(0,-1.5),p(.62,0),p(0,1.5)],c2,a);poli([p(0,-1.5),p(-.62,0),p(0,1.5)],c1,a)};
// faixa em volta de um ponto no chão (rosca achatada), com a borda de fora viva e a de dentro sumindo
const aro=(x,y,r,w,c,a,ry=.64)=>{if(a<=.01||r<=1)return;const i=Math.max(0,r-w);g.save();g.translate(x,y);g.scale(1,ry);g.globalAlpha=Math.min(1,a);const q=g.createRadialGradient(0,0,i,0,0,r);q.addColorStop(0,rgba(c,0));q.addColorStop(.72,rgba(c,.6));q.addColorStop(.93,rgba(c,1));q.addColorStop(1,rgba(c,.25));g.fillStyle=q;g.beginPath();g.arc(0,0,r,0,TAU);g.arc(0,0,i,0,TAU,true);g.fill();g.restore()};
// desenha na tela de verdade (liso) e repete na camada de brilho
const lisa=f=>{tinge();const cs=CSN;CSN=0;const o=g,B_=typeof gP!=='undefined'?gP:g;g=B_;g.save();g.imageSmoothingEnabled=true;try{f()}finally{g.restore();g=o}try{if(BRI)brilha(f)}finally{CSN=cs}};
const FL_=[[0,-1],[.2,-.62],[.25,-.3],[.13,.06],[.1,.22],[-.1,.22],[-.13,.06],[-.25,-.3],[-.2,-.62]],FL2=[[.1,.14],[.2,-.16],[.4,-.38],[.62,-.36],[.76,-.16],[.72,.08],[.56,.16],[.46,.05],[.56,0],[.55,-.13],[.44,-.14],[.33,.02],[.26,.22]],FL3=[[-.12,.36],[.12,.36],[.1,.66],[0,.92],[-.1,.66]],FL4=[[-.34,.2],[.34,.2],[.34,.36],[-.34,.36]];
const flor=(s,c,a)=>{for(const L of[FL_,FL2,FL2.map(([x,y])=>[-x,y]),FL3,FL4])poli(L.map(([x,y])=>[x*s,y*s]),c,a)};
const FNX=[[0,-1],[.1,-.86],[.12,-.7],[.05,-.52],[.24,-.4],[.5,-.52],[.72,-.8],[.96,-1],[.9,-.6],[.98,-.5],[.82,-.26],[.86,-.14],[.62,0],[.6,.1],[.34,.12],[.14,.1],[.12,.3],[.3,.62],[.12,.56],[0,1],[-.12,.56],[-.3,.62],[-.12,.3],[-.14,.1],[-.34,.12],[-.6,.1],[-.62,0],[-.86,-.14],[-.82,-.26],[-.98,-.5],[-.9,-.6],[-.96,-1],[-.72,-.8],[-.5,-.52],[-.24,-.4],[-.05,-.52],[-.12,-.7]];
const selo=(s,c,a)=>LY?poli(FNX.map(([x,y])=>[x*s,y*s]),c,a):flor(s,c,a);
const FXL={
 // onda no chão
 anel(x,y,p){const e=1-(1-p)**3,r=18+92*e,a=1-p;luz(x,y,70*(1-p*.5),C_.b,.75*(1-p*2.4),.64);aro(x,y,r,12+34*(1-p),C_.c,a*.95);aro(x,y,r*.98,5+6*(1-p),C_.a,a);aro(x,y,r*.66,8,C_.b,a*.5);
  for(let i=0;i<14;i++){const q=i/14*TAU+sm(i)*.4,d=r*(.72+.4*sm(i,2)),z=Math.sin(p*Math.PI)*(10+26*sm(i,3));lasca(x+Math.cos(q)*d,y+Math.sin(q)*d*.64-z,2.2+2.6*sm(i,4),q+p*7,a*1.3)}},
 // pilar de luz
 raio(x,y,p){const v=(p<.14?p/.14:(1-(p-.14)/.86)**.8)*(EFX.some(e=>e.n==='cura')?.42:1),w=(p<.14?1.5-.5*p/.14:1)*v;luz(x,y,86*v,C_.c,.6*v,.6);facho(x,y+5,46*w,330,C_.d,.6*v);facho(x,y+4,25*w,330,C_.c,.55*v);facho(x,y+3,9*w,330,C_.a,.6*v);aro(x,y,22+48*p,12,C_.a,v);
  for(let i=0;i<12;i++){const k=(p*1.2+sm(i))%1,q=sm(i,2)*TAU,d=12+20*sm(i,3);lasca(x+Math.cos(q+p*3)*d,y+Math.sin(q+p*3)*d*.5-k*150,2+2.4*sm(i,4),0,v*(1-k)*1.4)}},
 // cura: anéis que sobem e cruzes de luz
 cura(x,y,p){const v=l1(p*6)*l1((1-p)*2.4),V='#a8f59a';luz(x,y,54,V,.5*v,.6);facho(x,y+4,38,110,'#9be07a',.4*v);facho(x,y+4,14,130,C_.b,.25*v);
  for(let i=0;i<3;i++){const k=p*1.5-i*.22;if(k<0||k>1)continue;aro(x,y-k*70,30-7*k,9,i%2?V:C_.b,Math.sin(k*Math.PI)*.95,.5)}
  for(let i=0;i<9;i++){const k=(p*1.25+sm(i)*.7)%1,q=i*2.4+p*2,X=x+Math.cos(q)*(27+13*sm(i,2)),Y=y-6-k*72,s=2.6+2*sm(i,3),a=Math.sin(k*Math.PI)*v;cruzL(X,Y,s*1.5,i%3?'#c9ffb0':QU,i%3?'#7fe08a':'#c9ffb0',a)}},
 // acerto
 faisca(x,y,p){const e=1-(1-p)**2,a=1-p,r0=sm(x|0)*TAU;luz(x,y,34*(1-p*.4),C_.c,a*1.1);luz(x,y,13*(1-p),QU,a);for(let i=0;i<7;i++){const q=r0+i/7*TAU+sm(i)*.5,L=(14+20*sm(i,2))*(.45+.75*e),w=3.4*(1-p),o=4+16*e,X=Math.cos(q),Y=Math.sin(q);poli([[x+X*o-Y*w,y+Y*o+X*w],[x+X*(o+L*(1-p*.5)),y+Y*(o+L*(1-p*.5))],[x+X*o+Y*w,y+Y*o-X*w],[x+X*o*.4,y+Y*o*.4]],i%2?C_.b:C_.a,Math.min(1,a*1.5))}for(let i=0;i<5;i++){const q=r0+i*1.3,d=10+30*e;lasca(x+Math.cos(q)*d,y+Math.sin(q)*d*.8+14*p*p,1.6+1.6*sm(i,3),q+p*8,a)}},
 estrela(x,y){const s=4.6,r=gt*3+x;const L=[];for(let i=0;i<10;i++){const q=r+i*TAU/10,d=i%2?s*.45:s;L.push([x+Math.cos(q)*d,y+Math.sin(q)*d])}poli(L,'#ffdf5a',1);luz(x,y,8,'#ffe27a',.5)}};
// ---- cúpula do Escudo de Luz (icosaedro dividido, só as faces que aparecem) ----
const DOM=(()=>{const t=(1+Math.sqrt(5))/2,n=v=>{const h=Math.hypot(...v);return v.map(c=>c/h)};let V=[[-1,t,0],[1,t,0],[-1,-t,0],[1,-t,0],[0,-1,t],[0,1,t],[0,-1,-t],[0,1,-t],[t,0,-1],[t,0,1],[-t,0,-1],[-t,0,1]].map(n),F=[[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]];const G=[];for(const[a,b,c]of F){const m=(p,q)=>n(V[p].map((v,i)=>v+V[q][i])),A=V[a],B=V[b],D=V[c],x=m(a,b),y=m(b,c),z=m(c,a);G.push([A,x,z],[x,B,y],[z,y,D],[x,y,z])}return G})();
const cupula=(x,y,R,a,k)=>{if(BR_)a*=.35;const w=gt*.35,cw=Math.cos(w),sw=Math.sin(w);luz(x,y-26,R*1.5,C_.c,.28*a);aro(x,y,R*1.02,9,C_.b,.8*a);for(const T of DOM){const L=[];let nx=0,ny=0,nz=0;for(const[u,v,z]of T){const X=u*cw-v*sw,Y=u*sw+v*cw;nx+=X/3;ny+=Y/3;nz+=z/3;L.push([X,Y,z])}const f=-ny*.766+nz*.643;if(f<.02||nz<-.62)continue;const P_=L.map(([X,Y,z])=>{const Z_=Math.max(0,24+z*R);return[x+X*R,y-Z_*.766-Y*R*.643*(z<-.6?.8:1)]}),fr=(1-f)**1.7,br=l1(1-Math.abs(((nz+1)*.5-(gt*.45)%1.5))*7);poli(P_,br>.05||k>.3?C_.a:C_.b,Math.min(.85,(.035+.34*fr+.2*br+.16*k)*a));g.globalAlpha=(.14+.5*fr)*a;g.strokeStyle=C_.a;g.lineWidth=.7;g.beginPath();for(const p of P_)g.lineTo(p[0],p[1]);g.closePath();g.stroke();g.globalAlpha=1}};
// ---- Terra Santa ----
const terra=(x,y,R,v)=>{luz(x,y,R*1.25,C_.c,.42*v,.64);aro(x,y,R,R*.34,C_.c,.75*v);aro(x,y,R,5,C_.a,v);aro(x,y,R*.64,4,C_.b,.9*v);const k=(gt*1.43)%1;aro(x,y,R*(.2+.8*k),14*(1-k)+3,C_.a,(1-k)*.7*v);
 g.save();g.translate(x,y);g.scale(1,.64);g.save();g.rotate(gt*.3);for(let i=0;i<16;i++){g.rotate(TAU/16);const b=i%2;poli([[R*.68,-(b?2.4:4)],[R*(b?.8:.95),0],[R*.68,b?2.4:4]],b?C_.b:C_.a,.9*v)}g.restore();g.save();g.rotate(-gt*.45);g.strokeStyle=C_.b;g.lineWidth=1.6;g.globalAlpha=.75*v;for(const o of[0,.5]){g.beginPath();for(let i=0;i<4;i++){const q=(i+o)*TAU/4;g.lineTo(Math.cos(q)*R*.6,Math.sin(q)*R*.6)}g.closePath();g.stroke()}g.restore();selo(R*.36,C_.d,.55*v);selo(R*.31,C_.a,(.8+.2*Math.sin(gt*5))*v);g.restore()};
const terraAr=(x,y,R,v)=>{for(let i=0;i<11;i++){const k=(gt*.7+sm(i))%1,q=sm(i,2)*TAU,d=R*(.25+.7*sm(i,3)),X=x+Math.cos(q)*d,Y=y+Math.sin(q)*d*.64,a=Math.sin(k*Math.PI)*v;facho(X,Y,4,26+20*sm(i,4),C_.b,.55*a);lasca(X,Y-k*44,1.8+1.6*sm(i,5),0,a)}};
// ---- peças de luz em 3D (folhas do modelador) ----
const cruzL=(x,y,s,c,c2,a)=>{const w=s*.34,f=q=>{const X=Math.cos(q),Y=Math.sin(q),m=(u,v)=>[x+X*u-Y*v,y+Y*u+X*v];poli([[x,y],m(w,-w),m(s,-w),m(s,0)],c,a);poli([[x,y],m(s,0),m(s,w),m(w,w)],c2,a)};for(let i=0;i<4;i++)f(i*Math.PI/2)};
const peca=(n,q,l,x,y,a=1,s=1)=>{let i=I[n];if(i&&CSK)i=csImg(i);const t=typeof LPP==='undefined'?0:LPP[n];if(!i||!t||a<=.01)return;if(BR_)a*=.28;const[w,h]=t.c,[ax,ay]=t.a,e=s/2.5;g.globalAlpha=Math.min(1,a);g.drawImage(i,q*w,l*h,w,h,x-ax*e,y-ay*e,w*e,h*e);g.globalAlpha=1};
// ---- rastro da arma: fita entre a ponta e o meio da arma, seguindo os quadros ----
const ptArma=u=>{if(h3V())return EFL.ponta?EFL.ponta():null;const k=lpI();if(!k||P.st!=='atk')return null;const n=lpAgora()[0],m=LPN[n]-1,i=Math.max(0,Math.min(m,Math.floor(u))),f=l1(u-i),q=w=>k.t[n+'_'+Math.max(0,Math.min(m,w))+'_'+P.d],a=q(i-1),b=q(i),c=q(i+1),d=q(i+2);return a&&b&&c&&d?b.map((v,z)=>v+.5*f*(c[z]-a[z]+f*(2*a[z]-5*v+4*c[z]-d[z]+f*(3*(v-c[z])+d[z]-a[z])))):null};
const rastroArma=()=>{if(P.st!=='atk'||P.s>1||!lpI())return;const u=P.t/.64*13,L=[];for(let i=0;i<=30;i++){const w=u-i*.12;if(w<3.6)break;const p=ptArma(Math.min(w,8.6));if(p)L.push(p)}if(L.length<3||u>11.5)return;const X=P.x-cx,Y=P.y-cy-altoAv(),som=l1((11.5-u)/2.6),fogo=P.av>0;
 for(let i=0;i<L.length-1;i++){const a=L[i],b=L[i+1],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d<.7)continue;const k=(1-i/L.length)**1.4*som*l1(d/2.4),me=(p,f)=>[X+p[2]+(p[0]-p[2])*f,Y+p[3]+(p[1]-p[3])*f];poli([me(a,1.04),me(b,1.04),me(b,.25),me(a,.25)],fogo?C_.d:C_.c,k*.34);poli([me(a,1.04),me(b,1.04),me(b,.62),me(a,.62)],C_.b,k*.5);poli([me(a,1.04),me(b,1.04),me(b,.86),me(a,.86)],C_.a,k*.9)}
 const p=L[0];if(p&&u<9)luz(X+p[0],Y+p[1],P.s?26:16,C_.b,som*(P.s?.9:.5))};
// arma acesa enquanto conjura
const armaAcesa=()=>{if(P.st!=='atk'||P.s<2||P.s===5||!lpI()&&!h3V())return;const[n,i]=lpAgora(),p=ptArma(i),w=LPW[P.s];if(!p)return;const k=sv(l1(P.t/w[0]))*l1((w[2]-P.t)*5),X=P.x-cx,Y=P.y-cy-altoAv();if(LY&&(P.s===2||P.s===3))return;for(const f of[1,.72,.44])luz(X+p[2]+(p[0]-p[2])*f,Y+p[3]+(p[1]-p[3])*f,(LY?15:22)*(.7+.3*k),f>.9?C_.a:C_.b,k*.55);for(let j=0;j<5;j++){const q=(gt*1.6+sm(j))%1;lasca(X+p[0]+(sm(j,2)-.5)*22,Y+p[1]-q*22,1.6+1.4*sm(j,3),0,(1-q)*k)}};
// ---- pancada do golpe de cima do Dallarian: rachadura e poeira onde o martelo bate ----
let PAN=[];const racha=(x,y,t,T,R)=>{const v=l1((T-t)*2.4),e=sv(l1(t*9));g.save();g.translate(x,y);g.scale(1,.64);for(let i=0;i<8;i++){let q=i/8*TAU+sm(i+(x|0)%7)*.5,X=0,Y=0,w=3.4;const n=4,L=R*(.6+.5*sm(i,2))*e/n;for(let j=0;j<n;j++){const a=q+(sm(i*5+j,3)-.5)*.9,X2=X+Math.cos(a)*L,Y2=Y+Math.sin(a)*L,nx=-Math.sin(a)*w/2,ny=Math.cos(a)*w/2;poli([[X+nx,Y+ny],[X2+nx*.6,Y2+ny*.6],[X2-nx*.6,Y2-ny*.6],[X-nx,Y-ny]],'#3a2414',.55*v);poli([[X+nx*.5,Y+ny*.5],[X2+nx*.3,Y2+ny*.3],[X2-nx*.3,Y2-ny*.3],[X-nx*.5,Y-ny*.5]],C_.b,v*l1(1.2-t*1.6));X=X2;Y=Y2;w*=.72}}g.restore()};
const chaoPan=()=>{for(const p of PAN){racha(p.x-cx,p.y-cy,p.t,p.T,p.R);const k=l1(p.t/.4);aro(p.x-cx,p.y-cy,p.R*(.4+1.1*k),14*(1-k)+2,'#f4e6c0',(1-k)*.9)}};
const arPan=()=>{for(const p of PAN){const t=p.t,a=l1(1-t/.55);if(a<=0)continue;luz(p.x-cx,p.y-cy,p.R*1.1,C_.b,a*a*.9,.7);for(let i=0;i<10;i++){const q=sm(i,2)*TAU,v=p.R*(1.2+1.6*sm(i,3)),z=Math.max(0,(70+70*sm(i,4))*t-260*t*t);lasca(p.x-cx+Math.cos(q)*v*t,p.y-cy+Math.sin(q)*v*t*.64-z,2+2.4*sm(i,5),t*10+i,a*1.4,i%3?'#cdbb96':C_.a,i%3?'#8a7656':C_.c)}}};
// partículas: lascas facetadas no lugar dos quadradinhos
lpPart=()=>lisa(()=>{let i=0;for(const f of FX){const k=f.t/f.m,j=i++;if(f.k==='p'){const s=2.3*(1-k*.75),a=Math.atan2(f.vx,-(f.vy-f.vz*.77))||0;lasca(f.x-cx,f.y-cy-f.z*.77,s,a+k*2.4*(j%2?1:-1),l1((1-k)*3),QU,f.c);continue}
 const q=Math.min(2,Math.floor(k*3)),al=(f.a||1)*(k>.6?(1-k)/.4:1),x=f.x-cx,y=f.y-cy;if(f.s>=5){const r=(f.s===6?3+k*6:f.s)*.62,L=[];for(let n=0;n<6;n++){const b=n*TAU/6+j+k;L.push([x+Math.cos(b)*r,y+Math.sin(b)*r*.8])}poli(L,f.c[q],al*.8);poli([L[3],L[4],L[5],L[0]],f.c[Math.max(0,q-1)],al*.6)}else lasca(x,y,(f.s===3?2.4*(1-k*.8):f.s*.8),k*5+j,al,f.c[Math.max(0,q-1)],f.c[q])}});
// corte curvo onde o golpe acerta, na direção da pancada
lpGol=()=>lisa(()=>{for(const e of GOL){const p=e.t/.26;if(p>=1)continue;const x=e.x-cx,y=e.y-cy,al=l1((1-p)*2.2),h=sv(l1(p*2.6)),R=30*e.s,q=Math.cos(e.a),s=Math.sin(e.a),N=9,E=(v,b)=>{const a=v*1.15,r=R+b*(1-v*v),u=Math.cos(a)*r-R*.72+p*12,w=Math.sin(a)*r*e.v*1.15;return[x+q*u-s*w,y+s*u+q*w]};
 for(let i=0;i<N;i++){const v0=i/N*2-1,v1=(i+1)/N*2-1;if((v0+1)/2>h||(v1+1)/2<p*1.3-.5)continue;const d=11*e.s;poli([E(v0,0),E(v1,0),E(v1,-d),E(v0,-d)],mix(C_.d,C_.c,.35+.4*i/N+(i%2)*.14),al*.85);poli([E(v0,0),E(v1,0),E(v1,-d*.5),E(v0,-d*.5)],mix(C_.b,C_.a,.2+.5*i/N+(i%2)*.16),al)}}});
Object.assign(EFL,{cruz:cruzL,luz,facho,poli,lasca,aro,lisa,brilha,mix,rgba,sv,l1,sm,FXL,cupula,terra,terraAr,peca,racha,tinge,tx,coluna,bola,DOM,br:()=>BR_,get C(){return C_}});Object.defineProperty(EFL,'C',{get:()=>C_});
if(LPX){
// ---- atualização: pancada, sorteio ----
{const u0=habUpd;habUpd=dt=>{u0(dt);for(const p of PAN)p.t+=dt;PAN=PAN.filter(p=>p.t<p.T);if(!LY&&P.st==='atk'&&P.s<2&&(P.s||P.gv)&&P.t>.325&&P.pan!==P.cg){P.pan=P.cg;const p=ptArma(7),dv=DV[P.d];PAN.push({x:P.x+(p?p[0]:dv[0]*44),y:P.y+(p?p[1]+8:dv[1]*30),t:0,T:.9,R:P.s?46:30});tr=Math.max(tr,P.s?7:3.5)}}}
{const l0=limpaHab;limpaHab=()=>{l0();PAN=[]}}
// ---- desenho ----
const fxLista=chao=>{for(const e of EFX)if(!!e.chao===chao&&FXL[e.n])FXL[e.n](e.x-cx,e.y-cy-(e.z||0),l1(e.t*e.fps/FXP[e.n][0]))};
const sombra=(x,y,a,b)=>{g.fillStyle='rgba(18,12,28,.26)';g.beginPath();g.ellipse(x-cx,y-cy,a,b,0,0,TAU);g.fill()};
const orbita=f=>{if(!P.esc||P.fan)return;const e=P.esc,k=Math.min(1,P.egt*5);if(e.t<1.2&&Math.floor(gt*10)%2)return;for(let i=0;i<3;i++){const a=gt*2.6+i*TAU/3,s=Math.sin(a);if(s>0!==f)continue;const x=P.x-cx+Math.cos(a)*37*k,y=P.y-cy-27-altoAv()+s*16*k;for(let j=1;j<6;j++){const b=a-j*.13;luz(P.x-cx+Math.cos(b)*37*k,P.y-cy-27-altoAv()+Math.sin(b)*16*k,13-j*1.5,j>2?C_.d:C_.c,.34*(1-j/6))}luz(x,y,22,C_.d,.3);peca('lp_escudo',((Math.round((a-Math.PI/2)/(TAU/16))%16)+16)%16,0,x,y,.94,1.05+.12*s)}};
desHabChao=()=>lisa(()=>{
 if(LZ&&LZ.R)terra(LZ.x-cx,LZ.y-cy,LZ.R,l1(LZ.t*5)*l1((LZ.m-LZ.t)*3));chaoPan();fxLista(true);
 for(const m of MS){const x=m.x-cx,y=m.y-cy,k=l1(m.t/.3);if(m.t<.3){aro(x,y,60-34*k,8,C_.c,.9*k);aro(x,y,26,26,C_.b,.5*k);sombra(m.x,m.y,8+16*k,5+10*k)}else racha(x,y,m.t-.3,.75,m.q?40:66)}
 for(const r of RAS){g.globalAlpha=.42*(1-r.t/.26);const H=LPH;LPH=lpI()?['h5',Math.floor(r.t*18)%6]:null;heroiHab(r.q,r.d,r.x,r.y);LPH=H;g.globalAlpha=1;luz(r.x-cx,r.y-cy-24,30,C_.c,.3*(1-r.t/.26))}
 if(!LY)return;
 if(P.esr&&!P.fan){const k=l1(P.esr.t*2)*l1((P.votm-P.esr.t)*3),x=P.x-cx,y=P.y-cy;luz(x,y,66,C_.c,.4*k,.64);aro(x,y,42,7,C_.b,k);aro(x,y,42,2.5,C_.a,k);g.save();g.translate(x,y);g.scale(1,.64);g.rotate(gt*.8);for(let i=0;i<12;i++){g.rotate(TAU/12);const b=i%2;poli([[45,-3.6],[b?54:63,0],[45,3.6]],b?C_.c:C_.a,.95*k)}g.restore()}
 if(P.av>0&&!P.fan){const k=l1(P.av)*l1((P.avm-P.av)*2);luz(P.x-cx,P.y-cy,62+5*Math.sin(gt*7),C_.d,.6*k,.64);aro(P.x-cx,P.y-cy,46+3*Math.sin(gt*5),16,C_.c,.55*k)}
 for(const c of CTL)sombra(c.x,c.y+20,14,6);for(const a of AVE)sombra(a.x,a.y+26,13,5);orbita(false)});
// asas: folha nova, atrás ou na frente conforme a direção
asas=f=>{if(!(P.av>0)||[3,4,5].includes(P.d)!==!!f||P.av<2&&Math.floor(gt*8)%2)return;const x=P.x-cx,y=P.y-cy-altoAv(),k=l1((P.avm-P.av)*2.6),q=Math.floor(gt*(P.st==='run'?12:7))%6,h=()=>{tinge();luz(x,y-40,52,C_.c,.34*k);peca(LY?'lp_asas_fenix':'lp_asas_sol',q,P.d,x,y,k,.55+.45*sv(k))};h();if(BRI)brilha(h)};
leaoLuz=()=>{if(LY||P.st!=='atk'||P.s!==5||!P.dj)return;const k=l1(P.t*12)*l1((ANH[5][2]-P.t)*8),x=P.x-cx+P.dj.x*26,y=P.y-cy+P.dj.y*19,h=()=>{tinge();luz(x,y-26,66,C_.d,.35*k);peca('lp_leao',Math.floor(P.t*20)%8,P.d,x,y,.78*k)};h();if(BRI)brilha(h)};
desHabAr=()=>{lisa(()=>{
 if(LZ&&LZ.R)terraAr(LZ.x-cx,LZ.y-cy,LZ.R,l1(LZ.t*4)*l1((LZ.m-LZ.t)*3));arPan();rastroArma();armaAcesa();
 if(P.esc&&!P.fan&&!LY){const e=P.esc;if(e.t>1.2||Math.floor(gt*10)%2){P.eh=Math.max(0,(P.eh||0)-.08);if(e.v<(P.ev||e.v))P.eh=1;P.ev=e.v;cupula(P.x-cx,P.y-cy-altoAv(),39,l1((e.m0=(e.m0||0)+.08)),P.eh)}}
 for(const m of MS){const t=m.t,k=Math.min(1,t/.3),z=(1-k*k)*250,x=m.x-cx,y=m.y-cy-z,s=m.q?.62:1,v=l1((.95-t)*4);if(t<.34){facho(x,y+6,34*s,190,C_.d,.7*k);facho(x,y+6,16*s,220,C_.a,.8*k)}luz(x,y-34*s,64*s,C_.c,.55*v);peca('lp_martelo',0,0,x,y,v,s);if(t>.3&&t<.62){const q=(t-.3)/.32;luz(x,m.y-cy,96*s,C_.a,(1-q)**2*1.2,.7);for(let i=0;i<12;i++){const a=sm(i,2)*TAU,d=(30+60*sm(i,3))*q*s,h=Math.sin(q*Math.PI)*(16+30*sm(i,4));lasca(x+Math.cos(a)*d,m.y-cy+Math.sin(a)*d*.64-h,2.4+2.6*sm(i,5),q*9+i,1-q)}}}
 fxLista(false);
 for(const m of MB)if(m.at>0&&m.hp>0)for(let i=0;i<3;i++){const a=gt*5+i*TAU/3;FXL.estrela(m.x-cx+Math.cos(a)*14,m.y-cy-(m.B.g?84:46)+Math.sin(a)*5)}
 if(!LY)return;orbita(true);
 // Corte Divino (d) e corte de fogo (f): meia-lua de luz com facetas
 for(const c of CTL){const x=c.x-cx,y=c.y-cy,q=Math.cos(c.a),s=Math.sin(c.a),k=l1(c.t*14),al=l1((c.m-c.t)*9),W=c.W*k*1.08,f=c.tp==='f',p=(u,v)=>[x+q*u-s*v,y+s*u+q*v],N=10,b1=f?17:28,b0=f?4:7;luz(x,y,W*1.5,f?C_.d:C_.c,.6*al);const E=(v,b)=>[-22*k+(1-v*v)*(22+b),v*W];
  for(let i=0;i<N;i++){const v0=i/N*2-1,v1=(i+1)/N*2-1,A=E(v0,b1),B_=E(v1,b1),D=E(v1,b0),F=E(v0,b0),m=(P1,P2,t)=>[P1[0]+(P2[0]-P1[0])*t,P1[1]+(P2[1]-P1[1])*t],t=(L,c_,a)=>poli(L.map(z=>p(...z)),c_,a);t([A,B_,D,F],mix(C_.d,C_.c,.42+(i%2)*.16),al*.85);t([A,B_,m(B_,D,.62),m(A,F,.62)],mix(C_.c,C_.b,.5+(i%2)*.18),al*.95);t([A,B_,m(B_,D,.3),m(A,F,.3)],mix(C_.a,QU,.2+(i%2)*.4),al);t([F,D,[D[0]-(10+22*sm(i+Math.floor(c.t*24)))*(1-Math.abs(v0+v1)/2.6),(D[1]+F[1])/2]],C_.d,al*.4)}}
 for(const a of AVE){const n=a.R.length;a.R.forEach(([x,y],i)=>{luz(x-cx,y-cy,7+i*1.6,i>n*.6?C_.c:C_.d,.1+.05*i);if(i%2)lasca(x-cx+(sm(i)-.5)*9,y-cy+(sm(i,2)-.5)*9,1.4+i*.2,gt*6+i,.09*i,C_.b,C_.d)});luz(a.x-cx,a.y-cy,36,C_.c,.6);peca('lp_fenix',Math.floor(a.t*14)%6,((Math.round(a.a/(TAU/16))%16)+16)%16,a.x-cx,a.y-cy)}
 })};
}}
// sorteio do golpe básico: de lado ou de cima, nunca o mesmo mais de 2 vezes seguidas
function lpSorteia(){let v=Math.random()<.5?0:1;if(v===P.gv&&(P.gs||0)>=2)v=1-v;P.gs=v===P.gv?(P.gs||0)+1:1;P.gv=v;P.cg=(P.cg||0)+1}
