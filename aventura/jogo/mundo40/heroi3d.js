// Heróis em 3D no jogo: I[skin] vira um "carimbo" (.g3) e quem pede um recorte da folha antiga recebe o herói desenhado na hora pelo her3.js.
// H3S (h3t.js): skin -> arquivo de poses do herói. Skin que não está lá continua nas folhas antigas.
const H3K=41,H3C={},h3Base=n=>n.replace(/_(hab|sela)$/,''),h3Tem=n=>!!H3S[h3Base(n)]&&H3.liga(),h3V=()=>{const s=I[SP()];return!!(s&&s.g3)};
const h3Pega=async(f,poe)=>{if(H3C[f])return H3C[f];return H3C[f]=fetch(f+'.txt'+vq).then(r=>{if(!r.ok)throw f;return r.arrayBuffer()}).then(poe).catch(e=>{delete H3C[f];throw f})};
const h3Selo=(sp,t,al)=>{const c=document.createElement('canvas');c.width=c.height=1;c.g3={sp,po:H3S[sp],t,al};return c};
async function h3Carga(n){const sp=h3Base(n);await Promise.all([h3Pega('h3_'+sp,b=>H3.malha(sp,b)),h3Pega('h3p_'+H3S[sp],b=>H3.poses(H3S[sp],b))]);I[n]=h3Selo(sp,n===sp?'':n.slice(sp.length+1));
 // guarda na placa só as 3 últimas skins usadas
 h3Carga.u=(h3Carga.u||[]).filter(x=>x!==sp);h3Carga.u.push(sp);while(h3Carga.u.length>3){const v=h3Carga.u.shift();if(v===SP())continue;H3.larga(v);delete H3C['h3_'+v];for(const t of['','_hab','_sela'])delete I[v+t]}}
const h3Alma=sp=>h3Selo(sp,'',1);
// ---- o que o herói está fazendo agora ----
let H3L=null,H3A=null,H3U=null,H3F=0,H3M=0;const H3T={g:0,cl:'parado',f:0,cl2:null,f2:0,w:0,tw:.13,a:0,gt:0,passo:0,ng:0,at:0,pe:0};
const h3Cl=n=>{const p=H3.POS[I[SP()].g3.po];return p&&p.c[n]};
function h3Agora(modo){const T=H3T,dt=Math.min(.1,Math.max(0,gt-T.gt));T.gt=gt;let cl='parado',f,lento=0;
 const r=(n,t)=>{const c=h3Cl(n);return c?(c[3]?t*c[2]%c[1]:Math.min(c[1]-1,t*c[2])):0};
 if(P.st==='cai'){cl='cai';f=r(cl,P.t)}
 else if(modo==='sela'||modo==='senta'){cl=modo;f=r(cl,gt)}
 else if(P.esq>0){cl='rola';f=r(cl,ESQ.T-P.esq)}
 else if(P.st==='atk'){if(P.s<2){const nv=P.t<T.at||T.ps!==P.s;if(nv)T.ng++;const G=['g1','g2','g3'].filter(h3Cl),d=.64/durAtk();cl=P.s&&h3Cl('m1')?'m1':G[T.ng%G.length];f=r(cl,P.t*d)}else{cl='h'+P.s;f=r(cl,P.t)}}
 else if(P.st==='run'){cl='correr';T.passo+=dt*(correndo()?1.42:1)*(P.conf>0?.8:1);f=r(cl,T.passo)}
 else f=r(cl,gt);
 T.at=P.st==='atk'?P.t:0;T.ps=P.s;
 if(cl!==T.cl){T.cl2=T.cl;T.f2=T.f;T.w=1;T.tw=cl==='rola'?.05:cl[0]==='g'||cl[0]==='h'||cl==='m1'?.07:T.cl==='correr'||cl==='correr'?.12:.17}
 T.cl=cl;T.f=f;if(T.w>0)T.w=Math.max(0,T.w-dt/T.tw);
 // vira o corpo suave em vez de pular de 45 em 45 graus
 let a=P.d*45;if(P.esq>0)a=Math.atan2(P.ex,P.ey)*180/Math.PI;else if(P.st==='run'&&(P.mx||P.my)&&!(P.conf>0))a=Math.atan2(P.mx,P.my)*180/Math.PI;
 let q=((a-T.a)%360+540)%360-180;const m=dt*1150;T.a=Math.abs(q)<=m||Math.abs(q)>179&&0?a:T.a+Math.sign(q)*m;
 T.pe+=((P.ant>0&&P.st==='atk'&&cl!=='h3'?1:0)-T.pe)*Math.min(1,dt*14);if(T.pe>.02)T.passo+=dt*.72;
 const o={sp:I[SP()].g3.sp,po:I[SP()].g3.po,cl,f,g:T.a};if(T.w>0&&T.cl2){o.cl2=T.cl2;o.f2=T.f2;const w=T.w;o.w=w*w*(3-2*w)}if(T.pe>.02){o.pcl='correr';o.pf=r('correr',T.passo);o.pw=T.pe}return o}
const h3Ao=m=>{H3L=h3V()?h3Agora(m):null};
const h3Morto=()=>{const c=H3.POS[I[SP()].g3.po].c.cai;H3L={sp:I[SP()].g3.sp,po:I[SP()].g3.po,cl:'cai',f:c[1]-1,g:45}};
// recorte da folha antiga -> pose parecida (fantasmas, retratos)
const h3Velho=(G,a,b,c)=>{const o={sp:G.sp,po:G.po,f:0},C=H3.POS[G.po].c,x=a/c|0,y=b/c|0;if(G.t==='sela'){o.cl='sela';o.g=y*45;return o}o.g=(y>>1)*45;if(c===160){const q=y%2*12+x,[n,i,t]=q<5?['h2',q,5]:q<11?['h3',q-5,6]:q<16?['h4',q-11,5]:q<19?['h5',q-16,3]:['h6',q-19,5];o.cl=C[n]?n:'parado';o.f=i/t*C[o.cl][1];return o}
 const q=y%2*14+x,[n,i,t]=q<4?['parado',q,4]:q<12?['correr',q-4,8]:q<20?['g1',q-12,8]:['g2',q-20,8];o.cl=C[n]?n:'parado';o.f=i/t*C[o.cl][1];return o};
const H3R=2.5,H3W=230;let h3U='',h3Cv=null;
function h3Pinta(x,o,X,Y,s,al){ // X,Y = pé na tela
 const tint=o.tint||(al?[.47,.75,1,.62]:P.fl>0&&H3L===o?[1,.25,.2,.25]:null),k=[o.sp,o.cl,(+o.f).toFixed(2),(+o.g).toFixed(1),o.cl2||'',(o.w||0).toFixed(2),(o.pw||0).toFixed(2),o.pw?(+o.pf).toFixed(1):'',tint?tint.join():''].join('|');
 if(k!==h3U){const S=Math.round(H3W*H3R);h3Cv=H3.desenha({...o,k:H3K*H3R,tam:S,ax:.5,ay:.64,tint});h3U=h3Cv?k:''}if(!h3Cv)return;
 const v=x.imageSmoothingEnabled;x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(h3Cv,X-H3W/2*s,Y-H3W*.64*s,H3W*s,H3W*s);x.imageSmoothingEnabled=v}
{const K=CanvasRenderingContext2D.prototype,f=K.drawImage;K.drawImage=function(i,a,b,c,d,e,h,l,m){const G=i.g3;if(!G)return f.apply(this,arguments);if(l===undefined||H3M)return;const s=l/c,o=H3L||h3Velho(G,a,b,c);h3Pinta(this,o,e+(c===160?80:69)*s,h+(c===160?109:91)*s,s,G.al)}}
// ---- rastro: cópias pequenas tiradas do próprio herói, em vez de desenhar de novo ----
const H3B=[];let h3Tr=0;function h3Foto(dt){if(!h3V()||!h3Cv||FL&&P.forma&&!EFL.forma3())return;const at=correndo()||P.esq>0||P.st==='atk'&&P.s===5;if(at&&(h3Tr-=dt)<=0){h3Tr=.05;let q=H3B.length<6?(H3B.push({c:document.createElement('canvas')}),H3B[H3B.length-1]):H3B.reduce((a,b)=>a.t>b.t?a:b);const n=H3W;if(q.c.width!==n){q.c.width=q.c.height=n}const x=q.c.getContext('2d');x.globalCompositeOperation='copy';x.drawImage(h3Cv,0,0,n,n);x.globalCompositeOperation='source-atop';x.fillStyle='rgba(120,190,255,.62)';x.fillRect(0,0,n,n);q.t=0;q.x=P.x;q.y=P.y-(FL&&P.forma?altoF():altoAv())}}
const h3Rastro=()=>{const v=g.imageSmoothingEnabled;g.imageSmoothingEnabled=true;for(const q of H3B)if(q.t<.26){g.globalAlpha=.34*(1-q.t/.26);g.drawImage(q.c,q.x-cx-H3W/2,q.y-cy-H3W*.64)}g.globalAlpha=1;g.imageSmoothingEnabled=v};
// ligado no fim da página, quando o resto do jogo já existe
addEventListener('DOMContentLoaded',()=>{
 const d0=desCorre;desCorre=()=>{if(!h3V()||FL&&P.forma&&!EFL.forma3())return d0();H3M=1;try{d0()}finally{H3M=0}h3Rastro()};
 const c0=desHabChao;desHabChao=()=>{const r=RAS;if(h3V())RAS=[];try{c0()}finally{if(h3V())RAS=r}};
 const u0=upd;upd=dt=>{u0(dt);for(const q of H3B)q.t+=dt;h3Foto(dt)};
 const s0=desSentado;desSentado=()=>{h3Ao('senta');s0();H3L=null};
 const v0=cavaleiro;cavaleiro=(...a)=>{h3Ao('sela');v0(...a);H3L=null}});
