// Floresta de Aldren em low poly: chão num shader (dados do continente novo) e peças desenhadas em lote, na ordem de profundidade.
{const $=i=>document.getElementById(i),cv=$('c'),gl=cv.getContext('webgl',{antialias:false,alpha:false,depth:true,stencil:false,powerPreference:'high-performance'}),TAU=Math.PI*2,lim=(v,a,b)=>Math.max(a,Math.min(b,v));
const aviso=t=>{$('av').style.display='grid';$('av').style.opacity=1;$('tx').textContent=t};
let feitos=0;const passo=()=>{$('bar').firstChild.style.width=(++feitos)/13*100+'%'};
const im=n=>new Promise((r,j)=>{const i=new Image;i.onload=()=>{passo();r(i)};i.onerror=()=>j(n);i.src=n}),js=n=>fetch(n).then(r=>r.json()).then(j=>(passo(),j));
// ---- shaders ----
const V1=`attribute vec2 a;varying vec2 p;uniform vec4 cam;void main(){p=cam.xy+(a*vec2(.5,-.5)+.5)*cam.zw;gl_Position=vec4(a,.999,1);}`;
// o ruído vem pronto de uma imagem: o chão inteiro custa umas dez leituras por ponto
const F1=`precision highp float;varying vec2 p;uniform sampler2D d1,re,ma,te,ro,ru;uniform vec2 tam;
void main(){float sec=1.;vec3 D=texture2D(d1,p/tam).rgb*255.;float n1=texture2D(ru,p/736.).r,n2=texture2D(ru,p/240.+.3).r;vec3 L=texture2D(ru,p/8320.+.17).rgb;
 float mata=smoothstep(.40,.62,L.r+(n1-.5)*.35);vec2 u=p/410.;
 vec3 c=mix(texture2D(re,u).rgb*mix(vec3(.90,.94,.96),vec3(1.05,.99,.93),texture2D(ru,p/2400.).b),texture2D(ma,u).rgb,mata);
 float e=D.r+(n1-.5)*34.+(n2-.5)*16.,s=D.b*4.+(n1-.5)*150.,g=D.g-128.,gb=g+(n1-.5)*14.+(n2-.5)*7.;
 if(e<100.||gb<20.){vec3 ter=texture2D(te,u).rgb;
  c=mix(c,c*vec3(1.06,1.0,.86),smoothstep(100.,60.,e)*.7);vec3 tr=ter*(1.-.10*smoothstep(9.,0.,abs(D.r-25.+(n1-.5)*8.)));tr*=mix(.84,1.05,smoothstep(58.,34.,e));c=mix(c,tr,smoothstep(58.,53.,e));
  c=mix(c,ter*vec3(.98,.95,.86),smoothstep(17.,12.,gb)*.95);c*=mix(1.,.80,smoothstep(7.,0.,gb)*step(0.,gb));
  if(gb<0.){vec2 q=p-vec2(0.,20.);float a=texture2D(d1,q/tam).g*255.-128.+(texture2D(ru,q/736.).r-.5)*14.,pf=clamp(-gb/70.,0.,1.);
   vec3 w=mix(vec3(.36,.66,.62),vec3(.13,.42,.52),smoothstep(0.,.55,pf));w=mix(w,vec3(.07,.27,.40),smoothstep(.45,1.,pf));w=mix(ter*vec3(.62,.80,.72),w,smoothstep(0.,.30,pf)*.75+.25);
   w*=.96;w*=mix(.62,1.,smoothstep(0.,16.,-gb)*.6+.4*step(a,0.));c=w;if(a<=0.)sec=0.;
   if(a>0.){float k=clamp(a/20.,0.,1.);c=mix(ter*mix(vec3(.50,.46,.44),vec3(.80,.72,.62),k)*(.86+.28*n2),w,smoothstep(.16,.0,k)*.6);}
  }}
 if(s<270.)c=mix(c,texture2D(ro,u).rgb*vec3(.98,.97,.92),smoothstep(270.,235.,s));
 c*=mix(vec3(.93,.96,1.04),vec3(1.05,1.02,.95),L.b);gl_FragColor=vec4(c,sec);}`;
// a cada quadro: copia o chão guardado; só onde é água calcula as luzes e a espuma
const F3=`precision highp float;varying vec2 p;uniform sampler2D ch,d1,ru;uniform vec2 tam;uniform vec4 gu;uniform float t;
void main(){vec2 k=(p-gu.xy)/gu.zw;vec4 b=texture2D(ch,vec2(k.x,1.-k.y));vec3 c=b.rgb;
 if(b.a<.5){float n1=texture2D(ru,p/736.).r,n2=texture2D(ru,p/240.+.3).r,gb=texture2D(d1,p/tam).g*255.-128.+(n1-.5)*14.+(n2-.5)*7.;
  vec2 z=vec2(p.x,p.y*1.5)/330.+(vec2(n1,n2)-.5)*.05;float l1=texture2D(ru,z+vec2(t*.010,-t*.016)).g,l2=texture2D(ru,z*.83+vec2(-t*.012,-t*.009)+.4).g,o=texture2D(ru,p/900.+vec2(t*.012,-t*.010)).b;
  c+=(l1*.55+l2*.35+l1*l2)*smoothstep(.35,.75,o)*vec3(.13,.18,.16);c*=.95+.13*o;c=mix(c,vec3(.86,.94,.90),smoothstep(3.2,1.2,abs(gb+5.+1.6*sin(t*1.3+p.x*.035)))*.62);}
 c*=1.-.13*smoothstep(.50,.68,texture2D(ru,p/9000.+vec2(t*.0008,t*.0004)).r);gl_FragColor=vec4(c,1.);}`;
// peças: malha fixa na placa. q=posição e recorte, e=(y do pé, altura acima do pé, tipo de vento, fase)
const V2=`attribute vec4 q,e;uniform vec4 cam;uniform vec3 pe;uniform float t;varying vec2 v;void main(){v=q.zw;vec2 w=q.xy;
 if(e.z>1.5){float k=e.y/20.;w.x+=sin(t*1.7+e.w*3.)*1.4*k;vec2 d=pe.xy-vec2(e.w*0.+q.x,e.x);if(abs(d.x)<30.&&abs(d.y)<18.)w.x-=sign(d.x)*5.*min(k,1.5);}
 else if(e.z>.5)w.x+=(sin(t*.9+e.w)+.5*sin(t*2.1+e.w*2.))*1.5*e.y/230.;
 vec2 s=(w-cam.xy)/cam.zw;gl_Position=vec4(s.x*2.-1.,1.-s.y*2.,.95-1.8*clamp((e.x-cam.y+60.)/(cam.w+560.),0.,1.),1);}`;
const F2=`precision mediump float;varying vec2 v;uniform sampler2D tx;uniform float al;void main(){gl_FragColor=texture2D(tx,v)*al;}`;
const prog=(a,b)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,a],[gl.FRAGMENT_SHADER,b]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(h);gl.attachShader(p,h)}gl.bindAttribLocation(p,0,a===V1?'a':'q');if(a!==V1)gl.bindAttribLocation(p,1,'e');gl.linkProgram(p);const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name;u[n]=gl.getUniformLocation(p,n)}return{p,u}};
const tex=(i,rep,pre,uni)=>{const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0+uni);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,pre);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);const w=rep?gl.REPEAT:gl.CLAMP_TO_EDGE;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,w);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,w);if(rep){gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)}else gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);return t};
// ---- mundo ----
const H=(x,y,s=0)=>{let h=Math.imul(x|0,374761393)+Math.imul(y|0,668265263)+Math.imul(s|0,1274126177)|0;h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296};
const vn=(x,y,s)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const a=H(i,j,s),b=H(i+1,j,s),c=H(i,j+1,s),d=H(i+1,j+1,s);return a+(b-a)*f+(c-a)*g+(a-b-c+d)*f*g},fbm=(x,y,s)=>vn(x,y,s)*.6+vn(x*2.1,y*2.1,s+1)*.28+vn(x*4.3,y*4.3,s+2)*.12;
let DJ,D1,NT,HJ,W,HH;const GR=256,GC=new Map,SOL=new Map;
const dado=(x,y)=>{const i=lim(x/DJ.p|0,0,D1.width-1),j=lim(y/DJ.p|0,0,D1.height-1),k=(j*D1.width+i)*4;return[D1.data[k],D1.data[k+1]-128,D1.data[k+2]*4]};
const RAIO={carv1:20,carv2:20,carv3:24,carv4:16,anciao:74,am_rosa:22,am_ouro:20,am_outono:20,am_teal:22,pin1:14,pin2:16,pin3:12,bet1:10,bet2:10,morta1:14,toco1:20,tronco1:0,roc1:34,roc2:52,roc4:84,lenha1:36,ruina1:0,placa1:6,lamp1:6};
const poe=(n,x,y,o={})=>{const k=(x/GR|0)+'_'+(y/GR|0);(GC.get(k)||GC.set(k,[]).get(k)).push({n,x,y,i:0,v:/^(carv|pin|bet|anc|am_)/.test(n)?1:/^(cap|flo|junco|sam|arb)/.test(n)?2:0,f:H(x,y,5)*6.28,a:1,...o});const r=o.r??RAIO[n];if(r)solido(x,y,r);if(n==='tronco1')for(const d of[-55,-18,18,55])solido(x+d,y-d*.08,18);if(n==='ruina1'){solido(x-55,y,18);solido(x+55,y,18)}if(/^par/.test(n))for(const d of[-80,-40,0,40,80])solido(x+d,y-14,44)},solido=(x,y,r)=>{for(let i=(x-r)/GR|0;i<=((x+r)/GR|0);i++)for(let j=(y-r)/GR|0;j<=((y+r)/GR|0);j++){const k=i+'_'+j;(SOL.get(k)||SOL.set(k,[]).get(k)).push([x,y,r])}};
const eixo=(x,y,[a,b,g])=>{const t=g*Math.PI/180,q=1/.643,c=Math.cos(t),s=Math.sin(t)*q,n=Math.hypot(c,s),X=x-a,Y=(y-b)*q;return[Math.abs((X*c+Y*s)/n),Math.abs((Y*c-X*s)/n)]},naPonte=(x,y)=>DJ.pontes.some(p=>{const[u,v]=eixo(x,y,p);return u<125&&v<56}),beira=(x,y)=>DJ.pontes.some(p=>{const[u,v]=eixo(x,y,p);return u<112&&v>=52&&v<74}),pertoPonte=(x,y)=>DJ.pontes.some(p=>{const[u,v]=eixo(x,y,p);return u<205&&v<120});
function planta(){const[vx,vy]=DJ.vila,[lx,ly]=DJ.lago,T=[];const longe=(x,y,r)=>T.every(t=>Math.hypot(t[0]-x,(t[1]-y)*1.4)>t[2]+r),tr=(n,x,y,r)=>{T.push([x,y,r]);poe(n,x,y)};
 const vila=(x,y)=>Math.hypot(x-vx,(y-vy)*1.3)<430,clar=(x,y)=>Math.hypot(x-lx-640,(y-ly-110)*1.4)<330;
 // marcos: árvore anciã, ruína, vila sem casas ainda (só lenha e lampiões)
 DJ.pontes.forEach(([a,b],i)=>poe('ponte'+(i+1),a,b,{chao:1}));
 tr('anciao',lx+650,ly+70,190);for(const[x,y]of[[lx+330,ly-250],[lx-420,ly+210],[vx+330,vy+120]]){const[e,g]=dado(x,y);if(e>110&&g>60)tr('am_rosa',x,y,90)}const R=[[lx-560,ly+300],[vx-1500,vy-820]];for(const[x,y]of R){const[e,g]=dado(x,y);if(e>120&&g>90)tr('ruina1',x,y,130)}
 for(const[dx,dy,n]of[[-190,-120,'lenha1'],[-90,-150,'lenha1'],[150,-160,'lenha1'],[230,120,'lamp1'],[-260,90,'lamp1'],[60,190,'toco1'],[-120,170,'toco1'],[300,-60,'toco1'],[-330,-60,'tronco1']])if(dado(vx+dx,vy+dy)[0]>85)tr(n,vx+dx,vy+dy,50);
 // placa e lampiões na beira da estrada
 const px=DJ.pontes[1]||DJ.pontes[0]||[W/2,HH/2];for(const[dx,dy,n]of[[-230,-105,'placa1'],[-190,100,'lamp1'],[190,-95,'lamp1']]){let x=px[0]+dx,y=px[1]+dy;for(let i=0;i<14&&dado(x,y)[0]<78;i++)y+=Math.sign(dy)*10;if(dado(x,y)[1]>25)tr(n,x,y,30)}
 // serra
 for(let y=60;y<HH;y+=104)for(let x=40;x<W;x+=150){const X=x+(y/104&1)*75+(H(x,y,1)-.5)*40,Y=y+(H(x,y,2)-.5)*30,[e,g,s]=dado(X,Y);if(s<215&&e>150&&g>120)tr(['par1','par2','par3'][H(x,y,3)*3|0],X,Y,96)}
 // árvores
 for(let y=30;y<HH;y+=74)for(let x=30;x<W;x+=74){const X=x+(H(x,y,11)-.5)*66,Y=y+(H(x,y,12)-.5)*66,[e,g,s]=dado(X,Y),m=fbm(X/620,Y/620,40),q=H(x,y,13);if(e<112||g<52||dado(X,Y-95)[0]<105||dado(X,Y-190)[0]<70||pertoPonte(X,Y-120)||vila(X,Y)||vila(X,Y-150)||clar(X,Y)||s<150)continue;const bord=Math.min(X,Y,W-X,HH-Y)<260,p=bord?.95:m>.56?.60:m>.45?.24:.05;if(q>p)continue;const pin=fbm(X/800+9,Y/800,60),b=H(x,y,14);let n;if(g<150&&b<.30)n=b<.15?'bet1':'bet2';else if(pin>.53+b*.12)n=['pin1','pin2','pin3'][H(x,y,15)*3|0];else n=b>.97?'morta1':b>.93?'am_outono':b>.90?'am_ouro':['carv1','carv2','carv3','carv4'][H(x,y,15)*4|0];const r=n[0]==='c'||n[0]==='a'?112:n[0]==='p'?86:96;if(longe(X,Y,r*.62))tr(n,X,Y,r*.62)}
 // pedras, troncos, arbustos
 for(let y=20;y<HH;y+=92)for(let x=20;x<W;x+=92){const X=x+(H(x,y,21)-.5)*84,Y=y+(H(x,y,22)-.5)*84,[e,g,s]=dado(X,Y),q=H(x,y,23),b=H(x,y,24);if(e<92||g<34||vila(X,Y))continue;if(s<430&&s>200&&q<.42){const n=b<.3?'roc4':b<.65?'roc2':'roc1';if(longe(X,Y,RAIO[n]))tr(n,X,Y,RAIO[n]);continue}if(q<.05){const n=b<.22?'roc2':b<.5?'roc1':b<.75?'tronco1':'toco1';if(longe(X,Y,50))tr(n,X,Y,46)}else if(q<.34&&longe(X,Y,20)){T.push([X,Y,20]);poe('arb'+(1+(H(x,y,25)*4|0)),X,Y)}}
 // miudezas: moitas, flores, cogumelos, samambaias, juncos e ninfeias
 for(let y=8;y<HH;y+=30)for(let x=8;x<W;x+=30){const X=x+(H(x,y,31)-.5)*28,Y=y+(H(x,y,32)-.5)*28,[e,g,s]=dado(X,Y),q=H(x,y,33),b=H(x,y,34),m=fbm(X/520+3,Y/520+3,70),fl=fbm(X/190,Y/190,80);
  if(g>-30&&g<4&&!pertoPonte(X,Y)){if(q<.34&&fbm(X/160,Y/160,90)>.45)poe('junco1',X,Y);continue}if(g<-34){if(q<.10&&fbm(X/200,Y/200,95)>.5)poe('ninf1',X,Y,{chao:1});continue}if(g<14||s<190||pertoPonte(X,Y))continue;if(e<66){if(q<.03)poe('roc5',X,Y);continue}
  if(fl>.60&&q<.55)poe('flo'+(1+((fbm(X/420,Y/420,85)*1.7+b*.25)*4|0)%4),X,Y);else if(m>.52&&q<.16)poe(b<.5?'sam1':'sam2',X,Y);else if(m>.5&&q<.185)poe(b<.6?'cogu1':'cogu2',X,Y);else if(q<.46)poe('cap'+(1+(b*4|0)),X,Y);else if(q<.475)poe(b<.5?'roc3':'roc5',X,Y)}
}
// ---- herói ----
const P={x:0,y:0,d:0,st:'parado',t:0,g:0,s:0},mv={x:0,y:0},DIR=(x,y)=>(Math.round(Math.atan2(x,y)/(TAU/8))+8)%8;let gt=0,zo=1,VW=0,VH=0,Z=1,cx=0,cy=0,PAR=[],BOR=[],abana=0;
const livre=(x,y)=>{if(x<150||y<190||x>W-150||y>HH-120)return false;if(!naPonte(x,y)&&dado(x,y)[1]<6||beira(x,y))return false;for(const[a,b,r]of SOL.get((x/GR|0)+'_'+(y/GR|0))||[])if(((x-a)/(r+9))**2+((y-b)/((r+9)*.66))**2<1)return false;return true};
function golpe(){if(P.st==='bate')return;let v=Math.random()<.5?1:2;if(v===P.g&&P.s>1)v=3-v;P.s=v===P.g?P.s+1:1;P.g=v;P.st='bate';P.t=0;P.ac=0}
function upd(dt){gt+=dt;P.t+=dt;const m=Math.hypot(mv.x,mv.y);if(P.st==='bate'){if(P.t>.33&&!P.ac){P.ac=1;if(P.g===2)abana=.18;const[a,b]=[[0,1],[.7,.7],[1,0],[.7,-.7],[0,-1],[-.7,-.7],[-1,0],[-.7,.7]][P.d];for(let i=0;i<12;i++)PAR.push({x:P.x+a*46,y:P.y+b*30,z:4,vx:(Math.random()-.5)*130,vy:(Math.random()-.5)*80,vz:50+Math.random()*70,t:0,m:.6,k:1,f:Math.random()*6})}if(P.t>=.64){P.st='parado';P.t=0}}
 else if(m>.18){if(P.st!=='correr'){P.st='correr';P.t=0}P.d=DIR(mv.x,mv.y);const v=140*Math.min(1,m*1.15)*dt/m,a=mv.x*v,b=mv.y*v*.82;if(livre(P.x+a,P.y+b)){P.x+=a;P.y+=b}else if(livre(P.x+a,P.y))P.x+=a;else if(livre(P.x,P.y+b))P.y+=b}else if(P.st==='correr'){P.st='parado';P.t=0}
 abana=Math.max(0,abana-dt);
 if(Math.random()<dt*2.2)PAR.push({x:cx+Math.random()*VW*1.2,y:cy+Math.random()*VH*1.1,z:150+Math.random()*60,vx:-14-Math.random()*16,vy:5,vz:-22-Math.random()*10,t:0,m:9,k:0,f:Math.random()*6});
 for(const p of PAR){p.t+=dt;p.x+=p.vx*dt+(p.k?0:Math.sin(p.t*2.2+p.f)*18*dt);p.y+=p.vy*dt;p.z+=p.vz*dt;if(p.k)p.vz-=260*dt;if(p.z<0){p.z=0;p.vx=p.vy=p.vz=0;if(!p.k&&p.m>p.t+1.5)p.m=p.t+1.5}}PAR=PAR.filter(p=>p.t<p.m);
 while(BOR.length<7){const a=Math.random()*TAU;BOR.push({x:P.x+Math.cos(a)*500,y:P.y+Math.sin(a)*300,z:22+Math.random()*20,a,f:Math.random()*6,c:Math.random()*4|0})}for(const b of BOR){b.a+=(Math.random()-.5)*5*dt;b.x+=Math.cos(b.a)*30*dt;b.y+=Math.sin(b.a)*20*dt;if(Math.hypot(b.x-P.x,b.y-P.y)>900)b.fim=1}BOR=BOR.filter(b=>!b.fim);
 const s=1-Math.exp(-dt*7);cx+=(P.x-VW/2-cx)*s;cy+=(P.y-26-VH/2-cy)*s;cx=lim(cx,0,W-VW);cy=lim(cy,40,HH-VH)}
// ---- desenho ----
// Tudo o que é parado vive na placa de vídeo. A cada passo da câmera só se escolhe a lista do que aparece:
// 1) miolo opaco das copas e pedras, da frente para trás (o que está tapado nem é pintado); 2) chão; 3) sombras; 4) bordas e miudezas, de trás para a frente.
const K=2.8,KH=2.5;let AN,AS,AH,AT,MI,EX,TD,FS,TS,sw=0,sh=0,VB,IO,IM,SB,SI,DB,DI,B1,p1,p2,p3,OBJ=[],GU=[0,0,1,1],TG,FG,gw=0,gh=0,sujo=1;const FO=56;const FL=8;
const vert=(A,k,x,y,u,v,py,h,tp,f)=>{A[k]=x;A[k+1]=y;A[k+2]=u;A[k+3]=v;A[k+4]=py;A[k+5]=h;A[k+6]=tp;A[k+7]=f},caixa=(A,n,x,y,w,h,u,v,uw,vh,TW,TH,py,tp,f)=>{let k=n*4*FL;for(const[a,b]of[[0,0],[1,0],[1,1],[0,1]]){vert(A,k,x+w*a,y+h*b,(u+uw*a)/TW,(v+vh*b)/TH,py,py-(y+h*b),tp,f);k+=FL}};
function monta(){let n=0,ns=0;OBJ=[];for(const L of GC.values())for(const o of L){o.i=OBJ.length;OBJ.push(o);const t=NT[o.n];o.p=n;o.no=t.c.length;o.nb=t.b.length;n+=o.no+o.nb;if(t.s&&!(o.chao&&o.n[0]==='p')){o.s=ns++}else o.s=-1}
 const A=new Float32Array(n*4*FL),S=new Float32Array(ns*4*FL);for(const o of OBJ){const t=NT[o.n],q=t.o,X=o.x-q[4]/K,Y=o.y-q[5]/K;let k=o.p;for(const[a,b,w,h]of[...t.c,...t.b])caixa(A,k++,X+a/K,Y+b/K,w/K,h/K,q[0]+a,q[1]+b,w,h,AT.width,AT.height,o.chao?-9999:o.y,o.chao?0:o.v,o.f);if(o.s>=0){const z=t.s;caixa(S,o.s,o.x-z[4],o.y-z[5],z[2],z[3],z[0],z[1],z[2],z[3],AS.width,AS.height,o.y,0,0)}
  o.l=X;o.t=Y;o.r=X+q[2]/K;o.b=Y+q[3]/K;if(t.s)o.sb=[o.x-t.s[4],o.y-t.s[5],o.x-t.s[4]+t.s[2],o.y-t.s[5]+t.s[3]]}
 const cria=(d,m)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,d,m);return b};VB=cria(A,gl.STATIC_DRAW);SB=cria(S,gl.STATIC_DRAW);DB=cria(DV_.byteLength,gl.DYNAMIC_DRAW);B1=cria(new Float32Array([-1,1,1,1,-1,-1,1,-1]),gl.STATIC_DRAW);IO=gl.createBuffer();IM=gl.createBuffer();SI=gl.createBuffer();DI=gl.createBuffer();const ix=new Uint32Array(400*6);for(let i=0;i<400;i++)seis(ix,i*6,i);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,DI);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,ix,gl.STATIC_DRAW)}
const DV_=new Float32Array(400*4*FL);let nd=0;const seis=(I,k,q)=>{q*=4;I[k]=q;I[k+1]=q+1;I[k+2]=q+2;I[k+3]=q;I[k+4]=q+2;I[k+5]=q+3};
const quad=(x,y,w,h,u,v,uw,vh,TW,TH,py)=>{if(nd<400)caixa(DV_,nd++,x,y,w,h,u,v,uw,vh,TW,TH,py,0,0)};
const liga=b=>{gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.vertexAttribPointer(0,4,gl.FLOAT,false,32,0);gl.vertexAttribPointer(1,4,gl.FLOAT,false,32,16)};
const solta=(u,al=1)=>{if(!nd)return;liga(DB);gl.bufferSubData(gl.ARRAY_BUFFER,0,DV_.subarray(0,nd*4*FL));gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,DI);gl.uniform1i(p2.u.tx,u);gl.uniform1f(p2.u.al,al);gl.drawElements(gl.TRIANGLES,nd*6,gl.UNSIGNED_INT,0);nd=0};
let LX=1e9,LY=0,LW=0,cor=0,co=0,cs=0,FR=[],CH=[],COL=[];const IX=new Uint32Array(1<<17),faixa=(L,buf,de)=>{let k=0;for(const o of L)k=de(o,k);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,buf);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,IX.subarray(0,k),gl.DYNAMIC_DRAW);return k};
// lista do que aparece, com folga: refeita só quando a câmera anda 60 un ou quando muda a árvore transparente
function lista(X,Y){LX=X;LY=Y;LW=VW;const m=70,V=[],S=[];for(let j=Math.max(0,(Y-240)/GR|0);j<=(Y+VH+520)/GR;j++)for(let i=Math.max(0,(X-460)/GR|0);i<=(X+VW+340)/GR;i++)for(const o of GC.get(i+'_'+j)||[]){if(o.r>X-m&&o.l<X+VW+m&&o.b>Y-m&&o.t<Y+VH+m)V.push(o);if(o.s>=0&&o.sb[2]>X-m&&o.sb[0]<X+VW+m&&o.sb[3]>Y-m&&o.sb[1]<Y+VH+m)S.push(o)}
 CH=V.filter(o=>o.chao).sort((a,b)=>(a.n[0]==='p'?0:1)-(b.n[0]==='p'?0:1));const A=V.filter(o=>!o.chao).sort((a,b)=>a.y-b.y);COL=A.filter(o=>o.b-o.t>110);const D=A.filter(o=>!(o.a<1));
 co=0;for(let i=D.length-1;i>=0;i--){const o=D[i];for(let q=0;q<o.no;q++){seis(IX,co,o.p+q);co+=6}}gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,IO);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,IX.subarray(0,co),gl.DYNAMIC_DRAW);
 let k=0;for(const o of CH)for(let q=0;q<o.no+o.nb;q++){seis(IX,k,o.p+q);k+=6}cor=k;FR=[];for(const o of D){FR.push([o.y,k]);for(let q=0;q<o.nb;q++){seis(IX,k,o.p+o.no+q);k+=6}}FR.push([1e9,k]);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,IM);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,IX.subarray(0,k),gl.DYNAMIC_DRAW);
 cs=faixa(S,SI,(o,k)=>(seis(IX,k,o.s),k+6))}
// resolução: a do aparelho até 1080 linhas; só desce se ele não der conta
let esc=1,som=0,qtd=0,qps=60;function mede(){const L=Math.min(innerWidth,innerHeight),d=Math.min(devicePixelRatio||1,1080/L)*esc;cv.width=Math.round(innerWidth*d);cv.height=Math.round(innerHeight*d);const b=L*d/430;Z=b*[1.12,.86,.64][zo-1];VW=cv.width/Z;VH=cv.height/Z;LX=1e9;sujo=1;
 if(!p2)return;EX=EX||gl.getExtension('EXT_blend_minmax');const f=Math.round(FO*Z);gw=cv.width+2*f;gh=cv.height+2*f;sw=Math.ceil(gw/3);sh=Math.ceil(gh/3);const alvo=(T,F,w,h,fl)=>{gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,T);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null);for(const[a,c]of[[gl.TEXTURE_MIN_FILTER,fl],[gl.TEXTURE_MAG_FILTER,fl],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,c);gl.bindFramebuffer(gl.FRAMEBUFFER,F);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,T,0)};if(!TS){TS=gl.createTexture();FS=gl.createFramebuffer();TG=gl.createTexture();FG=gl.createFramebuffer()}alvo(TS,FS,sw,sh,gl.LINEAR);alvo(TG,FG,gw,gh,gl.NEAREST);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.bindTexture(gl.TEXTURE_2D,TD)}
// chão guardado: terra, água parada, sombras, ponte e ninfeias. Refeito só quando a câmera anda quase toda a folga
function guarda(X,Y){sujo=0;const f=Math.round(FO*Z)/Z;GU=[X-f,Y-f,gw/Z,gh/Z];const cam=u=>gl.uniform4f(u,...GU);gl.disable(gl.DEPTH_TEST);gl.disable(gl.BLEND);
 gl.bindFramebuffer(gl.FRAMEBUFFER,FG);gl.viewport(0,0,gw,gh);tela(p1,cam);
 gl.useProgram(p2.p);cam(p2.u.cam);gl.uniform1f(p2.u.t,0);gl.uniform3f(p2.u.pe,-9e3,-9e3,0);gl.enableVertexAttribArray(1);gl.enable(gl.BLEND);gl.colorMask(true,true,true,false);if(cor){liga(VB);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,IM);gl.uniform1i(p2.u.tx,5);gl.uniform1f(p2.u.al,1);const m=CH.filter(o=>o.n[0]==='p').reduce((a,o)=>a+(o.no+o.nb)*6,0);if(m<cor)gl.drawElements(gl.TRIANGLES,cor-m,gl.UNSIGNED_INT,m*4);
  // a ponte tapa a água: aí o alfa volta a 1 para a luz da água não passar por cima
  if(m){gl.drawElements(gl.TRIANGLES,m,gl.UNSIGNED_INT,0);gl.colorMask(false,false,false,true);gl.drawElements(gl.TRIANGLES,m,gl.UNSIGNED_INT,0)}if(m<cor){gl.colorMask(false,false,false,true);gl.drawElements(gl.TRIANGLES,cor-m,gl.UNSIGNED_INT,m*4)}}
 gl.colorMask(true,true,true,true);gl.bindFramebuffer(gl.FRAMEBUFFER,FS);gl.viewport(0,0,sw,sh);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);if(EX)gl.blendEquation(EX.MAX_EXT);liga(SB);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,SI);gl.uniform1i(p2.u.tx,6);gl.uniform1f(p2.u.al,.88);gl.drawElements(gl.TRIANGLES,cs,gl.UNSIGNED_INT,0);if(EX)gl.blendEquation(gl.FUNC_ADD);
 gl.bindFramebuffer(gl.FRAMEBUFFER,FG);gl.viewport(0,0,gw,gh);gl.colorMask(true,true,true,false);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,TS);quad(GU[0],GU[1],GU[2],GU[3],0,sh,sw,-sh,sw,sh,-9999);solta(0);gl.colorMask(true,true,true,true);gl.bindTexture(gl.TEXTURE_2D,TD);gl.bindFramebuffer(gl.FRAMEBUFFER,null)}
const tela=(q,cam)=>{gl.useProgram(q.p);gl.bindBuffer(gl.ARRAY_BUFFER,B1);gl.disableVertexAttribArray(1);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);cam(q.u.cam);gl.uniform2f(q.u.tam,W,HH);if(q.u.t)gl.uniform1f(q.u.t,gt);for(const[n,i]of[['d1',0],['re',1],['ma',2],['te',3],['ro',4],['ru',7],['ch',1]])if(q.u[n])gl.uniform1i(q.u[n],i);if(q.u.gu)gl.uniform4f(q.u.gu,...GU);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
function ritmo(ms){som+=ms;if(++qtd<60)return;const m=som/qtd;som=qtd=0;qps=Math.round(1000/m);$('q').textContent=qps+' quadros';if(m>21&&esc>.7){esc=Math.max(.7,esc-.1);mede()}}
const losango=(x,y,r,u,a)=>{const s=Math.abs(Math.sin(a)),q=MI[u];quad(x-r*s-.6,y-r*.6,r*2*s+1.2,r*1.2,...q,AT.width,AT.height,y+400)};
const tapa=o=>o.y>P.y+2&&P.x>o.l+14&&P.x<o.r-14&&P.y-54>o.t-14&&P.y-34<o.b-24;
function des(){const sx=abana?Math.sin(gt*90)*abana*14:0,X=Math.round((cx+sx)*Z)/Z,Y=Math.round((cy+sx*.6)*Z)/Z;
 let muda=Math.abs(X-LX)>60||Math.abs(Y-LY)>60||LW!==VW;if(muda)lista(X,Y);let F=[];muda=false;for(const o of COL){const q=tapa(o)?.34:1,a0=o.a;if(q!==o.a){o.a+=(q-o.a)*.16;if(Math.abs(q-o.a)<.02)o.a=q}if(a0<1!==o.a<1)muda=true;if(o.a<1)F.push(o)}if(muda)lista(X,Y);if(sujo||Math.abs(X-GU[0]-Math.round(FO*Z)/Z)>FO-6||Math.abs(Y-GU[1]-Math.round(FO*Z)/Z)>FO-6){if(LX!==X||LY!==Y)lista(X,Y);guarda(X,Y)}
 const cam=u=>gl.uniform4f(u,X,Y,VW,VH);
 gl.useProgram(p2.p);cam(p2.u.cam);gl.uniform1f(p2.u.t,gt);gl.uniform3f(p2.u.pe,P.x,P.y,0);gl.enableVertexAttribArray(1);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.clearColor(0,0,0,0);
 gl.viewport(0,0,cv.width,cv.height);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.depthMask(true);gl.clear(gl.DEPTH_BUFFER_BIT|gl.COLOR_BUFFER_BIT);
 // miolos opacos
 gl.disable(gl.BLEND);liga(VB);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,IO);gl.uniform1i(p2.u.tx,5);gl.uniform1f(p2.u.al,1);gl.drawElements(gl.TRIANGLES,co,gl.UNSIGNED_INT,0);gl.depthMask(false);
 // chão
 gl.activeTexture(gl.TEXTURE1);const tr_=TG;gl.bindTexture(gl.TEXTURE_2D,tr_);tela(p3,cam);gl.bindTexture(gl.TEXTURE_2D,TR_);
 gl.useProgram(p2.p);gl.enableVertexAttribArray(1);gl.enable(gl.BLEND);const trecho=(a,b)=>{if(b<=a)return;liga(VB);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,IM);gl.uniform1i(p2.u.tx,5);gl.uniform1f(p2.u.al,1);gl.drawElements(gl.TRIANGLES,b-a,gl.UNSIGNED_INT,a*4)};
 {const q=NT.roc3.s;quad(P.x-21,P.y-11,46,23,...q.slice(0,4),AS.width,AS.height,-9999)}for(const b of BOR){const q=NT.roc5.s;quad(b.x-3,b.y-2,7,4,...q.slice(0,4),AS.width,AS.height,-9999)}solta(6);
 let c=0,d=FR.length-1;while(c<d){const m=c+d>>1;if(FR[m][0]>P.y)d=m;else c=m+1}const meio=FR[c][1],fim=FR[FR.length-1][1];trecho(cor,meio);
 const n=P.st==='correr'?['correr',Math.floor(P.t*21)%12]:P.st==='bate'?['g'+P.g,Math.min(13,Math.floor(P.t/.64*13+.5))]:['parado',Math.floor(gt*4)%8],h=HJ[n[0]+'_'+n[1]+'_'+P.d],eu=(a,py)=>{quad(P.x+h[4]/KH,P.y+h[5]/KH,h[2]/KH,h[3]/KH,h[0],h[1],h[2],h[3],AH.width,AH.height,py);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,TH_);solta(0,a);gl.bindTexture(gl.TEXTURE_2D,TD)};eu(1,P.y);trecho(meio,fim);
 // árvore na frente do herói: inteira e transparente, e ele de leve por cima
 for(const o of F.sort((a,b)=>a.y-b.y)){const q=NT[o.n].o;quad(o.l,o.t,q[2]/K,q[3]/K,q[0],q[1],q[2],q[3],AT.width,AT.height,o.y);solta(5,o.a)}if(F.length)eu(.5,P.y+500);
 for(const p of PAR)losango(p.x,p.y-p.z,p.k?2.4:3.2,p.k?0:1+(p.f|0)%3,p.t*(p.k?14:3)+p.f);for(const b of BOR){const w=.35+.65*Math.abs(Math.sin(gt*13+b.f)),y=b.y-b.z-Math.sin(gt*3+b.f)*5,q=MI[4+b.c];for(const s of[-1,1])quad(b.x+(s<0?-4.2*w:0),y-3,4.2*w,6,...q,AT.width,AT.height,b.y+400)}solta(5)}
let TH_,TR_;
// ---- controles ----
const J=$('joy'),jb=J.firstChild;let jid=null;const jm=e=>{const r=J.getBoundingClientRect();let x=(e.clientX-r.left-62)/50,y=(e.clientY-r.top-62)/50;const m=Math.hypot(x,y);if(m>1){x/=m;y/=m}mv.x=x;mv.y=y;jb.style.transform=`translate(${x*36}px,${y*36}px)`},jf=()=>{jid=null;mv.x=mv.y=0;jb.style.transform=''};
addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;if(e.clientX<innerWidth*.55&&jid===null){jid=e.pointerId;J.style.left=lim(e.clientX-62,6,innerWidth-130)+'px';J.style.top=lim(e.clientY-62,6,innerHeight-130)+'px';J.style.bottom='auto';jm(e)}});addEventListener('pointermove',e=>{if(e.pointerId===jid)jm(e)});for(const n of['pointerup','pointercancel'])addEventListener(n,e=>{if(e.pointerId===jid)jf()});
$('g').addEventListener('pointerdown',e=>{e.preventDefault();golpe()});$('z').onclick=()=>{zo=zo%3+1;mede();cx=P.x-VW/2;cy=P.y-VH/2};
const TC={};const tc=()=>{mv.x=(TC.d||TC.arrowright?1:0)-(TC.a||TC.arrowleft?1:0);mv.y=(TC.s||TC.arrowdown?1:0)-(TC.w||TC.arrowup?1:0)};addEventListener('keydown',e=>{const k=e.key.toLowerCase();if(k===' ')golpe();TC[k]=1;tc()});addEventListener('keyup',e=>{TC[e.key.toLowerCase()]=0;tc()});addEventListener('resize',()=>{mede()});addEventListener('contextmenu',e=>e.preventDefault());
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();aviso('A tela perdeu o desenho. Abra a página de novo.')});
// ---- início ----
async function ini(){if(!gl)return aviso('Este aparelho não abriu o modo de desenho 3D do navegador.');
 const[d1,ru,re,ma,te,ro,an,as,ah,dj,nt,hj]=await Promise.all([...['dados1.png','ruido.png','relva.jpg','mata.jpg','terra.jpg','rocha.jpg','natureza.webp','sombras.webp','heroi.png'].map(im),...['dados.json','natureza.json','heroi.json'].map(js)]);DJ=dj;NT=nt;HJ=hj;W=dj.w;HH=dj.h;AN=an;AS=as;AH=ah;
 const c=document.createElement('canvas');c.width=d1.width;c.height=d1.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(d1,0,0);D1=x.getImageData(0,0,c.width,c.height);
 // cores miúdas (folhas, poeira, borboletas) num cantinho do atlas
 const at=document.createElement('canvas');at.width=an.width;at.height=an.height+16;const y=at.getContext('2d');y.drawImage(an,0,0);const CO=['#b08a5c','#c9973f','#a9772f','#8fae48','#f4a93c','#7fb2f0','#f3f0e6','#e87a96'];MI=CO.map((k,i)=>{y.fillStyle=k;const X=i*16+2,Y=an.height+2;y.beginPath();if(i<4){y.moveTo(X,Y+6);y.lineTo(X+6,Y+1);y.lineTo(X+12,Y+6);y.lineTo(X+6,Y+11)}else y.ellipse(X+6,Y+6,6,6,0,0,7);y.fill();return[X,Y,12,12]});
 const mx=gl.getParameter(gl.MAX_TEXTURE_SIZE);if(mx<4096)return aviso('A placa de vídeo deste aparelho não aguenta o tamanho das imagens.');
 gl.getExtension('OES_element_index_uint');AT=at;p1=prog(V1,F1);p2=prog(V2,F2);p3=prog(V1,F3);TD=tex(d1,0,false,0);TR_=tex(re,1,false,1);tex(ma,1,false,2);tex(te,1,false,3);tex(ro,1,false,4);tex(at,0,true,5);tex(as,0,true,6);tex(ru,1,false,7);TH_=tex(ah,0,true,0);gl.enableVertexAttribArray(0);planta();monta();passo();const b=DJ.pontes[1]||DJ.pontes[0];[P.x,P.y]=[b[0]-330,b[1]+20];for(let r=0;r<400&&!livre(P.x,P.y);r+=10)[P.x,P.y]=[b[0]-330+Math.cos(r)*r,b[1]+20+Math.sin(r)*r*.6];mede();cx=P.x-VW/2;cy=P.y-VH/2;
 $('av').style.opacity=0;setTimeout(()=>$('av').style.display='none',500);let u=performance.now(),uu=u;const loop=n=>{const dt=lim((n-u)/1000,0,.05);u=n;if(!window.PARA){if(dt>0)ritmo(Math.min(200,n-uu));uu=n;upd(dt);des()}requestAnimationFrame(loop)};requestAnimationFrame(loop);
 window.TESTE={GC,P,mv,livre,upd,des,golpe,dado,mede,get DJ(){return DJ},vai(x,y){P.x=x;P.y=y;cx=x-VW/2;cy=y-26-VH/2},zoom(z){zo=z;mede()},n:()=>[...GC.values()].reduce((a,b)=>a+b.length,0)}}
ini().catch(e=>{console.error(e);aviso('Não consegui carregar. Feche e abra de novo.')})}
