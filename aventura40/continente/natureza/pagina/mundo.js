// Floresta de Aldren em low poly: chão num shader (dados do continente novo) e peças desenhadas em lote, na ordem de profundidade.
{const $=i=>document.getElementById(i),cv=$('c'),gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'high-performance'}),TAU=Math.PI*2,lim=(v,a,b)=>Math.max(a,Math.min(b,v));
const aviso=t=>{$('av').style.display='grid';$('av').style.opacity=1;$('tx').textContent=t};
let feitos=0;const passo=()=>{$('bar').firstChild.style.width=(++feitos)/12*100+'%'};
const im=n=>new Promise((r,j)=>{const i=new Image;i.onload=()=>{passo();r(i)};i.onerror=()=>j(n);i.src=n}),js=n=>fetch(n).then(r=>r.json()).then(j=>(passo(),j));
// ---- shaders ----
const RUIDO=`float h2(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float rn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return rn(p)*.5+rn(p*2.03+7.)*.27+rn(p*4.1+3.)*.15+rn(p*8.3)*.08;}`;
const V1=`attribute vec2 a;varying vec2 p;uniform vec4 cam;void main(){p=cam.xy+(a*vec2(.5,-.5)+.5)*cam.zw;gl_Position=vec4(a,0,1);}`;
const F1=`precision highp float;varying vec2 p;uniform sampler2D d1,re,ma,te,ro;uniform vec2 tam;uniform float t;${RUIDO}
vec3 dd(vec2 q){return texture2D(d1,q/tam).rgb*255.;}
vec2 vz(vec2 q){vec2 i=floor(q),f=fract(q),o;float a=9.,b=9.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y);vec2 k=vec2(h2(i+g),h2(i+g+17.));k=.5+.42*sin(t*.55+6.28*k);float d=length(g+k-f);if(d<a){b=a;a=d;}else if(d<b)b=d;}return vec2(a,b-a);}
void main(){vec3 D=dd(p);float n1=fb(p/46.),n2=fb(p/15.+9.),n3=rn(p/420.);
 float mata=smoothstep(.40,.62,fb(p/520.+3.)+(n1-.5)*.35);
 vec2 u=p/410.;vec3 rv=texture2D(re,u).rgb,mt=texture2D(ma,u).rgb,ter=texture2D(te,u).rgb,roc=texture2D(ro,u).rgb;
 rv*=mix(vec3(.90,.94,.96),vec3(1.05,.99,.93),rn(p/300.));
 vec3 c=mix(rv,mt,mata);
 // estrada: borda irregular, dois sulcos de carroça, relva pisada em volta
 float e=D.r+(n1-.5)*34.+(n2-.5)*16.;c=mix(c,c*vec3(1.06,1.0,.86),smoothstep(100.,60.,e)*.7);
 vec3 tr=ter*(1.-.10*smoothstep(9.,0.,abs(D.r-25.+(n1-.5)*8.)));tr*=mix(.84,1.05,smoothstep(58.,34.,e));c=mix(c,tr,smoothstep(58.,53.,e));
 // pé da serra
 float s=D.b*4.;float sr=s+(n1-.5)*150.;c=mix(c,roc*vec3(.98,.97,.92),smoothstep(270.,235.,sr));
 // margem e água
 float g=D.g-128.,gb=g+(n1-.5)*14.+(n2-.5)*7.;
 c=mix(c,ter*vec3(.98,.95,.86),smoothstep(17.,12.,gb)*.95);c*=mix(1.,.80,smoothstep(7.,0.,gb)*step(0.,gb));
 if(gb<0.){vec3 N=dd(p-vec2(0.,20.));float a=N.g-128.+(fb((p-vec2(0.,20.))/46.)-.5)*14.;
  float pf=clamp(-gb/70.,0.,1.);vec3 w=mix(vec3(.36,.66,.62),vec3(.13,.42,.52),smoothstep(0.,.55,pf));w=mix(w,vec3(.07,.27,.40),smoothstep(.45,1.,pf));
  vec3 fundo=ter*vec3(.62,.80,.72);w=mix(fundo,w,smoothstep(0.,.30,pf)*.75+.25);
  vec2 q=vec2(p.x,p.y*1.5)/44.+vec2(t*.05,-t*.10);vec2 z=vz(q+(n1-.5)*.5);float li=smoothstep(.085,.0,z.y)*smoothstep(.42,.72,rn(p/70.+vec2(t*.16,-t*.10)));w+=li*vec3(.10,.15,.14);w+=smoothstep(.30,.02,z.x)*.05*rn(p/40.-t*.2);w*=.95+.10*rn(q*.7+4.);
  float es=smoothstep(3.2,1.2,abs(gb+5.+1.6*sin(t*1.3+p.x*.035)));w=mix(w,vec3(.88,.96,.92),es*.65);
  w*=mix(.62,1.,smoothstep(0.,16.,-gb)*.6+.4*step(a,0.));c=w;
  if(a>0.){float k=clamp(a/20.,0.,1.);vec3 b=ter*mix(vec3(.50,.46,.44),vec3(.80,.72,.62),k);b*=.88+.24*h2(floor(vec2(p.x/13.+n2*2.,p.y/9.)));c=mix(b,w,smoothstep(.16,.0,k)*.6);}
 }
 // sombra de nuvem, bem de leve
 c*=1.-.13*smoothstep(.52,.72,fb(p/900.+vec2(t*.012,t*.006)));
 c*=mix(vec3(.93,.96,1.04),vec3(1.05,1.02,.95),n3);
 gl_FragColor=vec4(c,1.);}`;
const V2=`attribute vec4 q;attribute vec2 e;uniform vec4 cam;varying vec2 v;varying float al;void main(){v=q.zw;al=e.x;vec2 s=(q.xy-cam.xy)/cam.zw;gl_Position=vec4(s.x*2.-1.,1.-s.y*2.,0,1);}`;
const F2=`precision mediump float;varying vec2 v;varying float al;uniform sampler2D tx;void main(){gl_FragColor=texture2D(tx,v)*al;}`;
const prog=(a,b)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,a],[gl.FRAGMENT_SHADER,b]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(h);gl.attachShader(p,h)}gl.linkProgram(p);const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name;u[n]=gl.getUniformLocation(p,n)}return{p,u}};
const tex=(i,rep,pre,uni)=>{const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0+uni);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,pre);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);const w=rep?gl.REPEAT:gl.CLAMP_TO_EDGE;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,w);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,w);if(rep){gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)}else gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);return t};
// ---- mundo ----
const H=(x,y,s=0)=>{let h=Math.imul(x|0,374761393)+Math.imul(y|0,668265263)+Math.imul(s|0,1274126177)|0;h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296};
const vn=(x,y,s)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const a=H(i,j,s),b=H(i+1,j,s),c=H(i,j+1,s),d=H(i+1,j+1,s);return a+(b-a)*f+(c-a)*g+(a-b-c+d)*f*g},fbm=(x,y,s)=>vn(x,y,s)*.6+vn(x*2.1,y*2.1,s+1)*.28+vn(x*4.3,y*4.3,s+2)*.12;
let DJ,D1,NT,HJ,W,HH;const GR=256,GC=new Map,SOL=new Map;
const dado=(x,y)=>{const i=lim(x/DJ.p|0,0,D1.width-1),j=lim(y/DJ.p|0,0,D1.height-1),k=(j*D1.width+i)*4;return[D1.data[k],D1.data[k+1]-128,D1.data[k+2]*4]};
const RAIO={carv1:20,carv2:20,carv3:24,carv4:16,anciao:62,pin1:14,pin2:16,pin3:12,bet1:10,bet2:10,morta1:14,toco1:20,tronco1:0,roc1:34,roc2:52,roc4:84,lenha1:36,ruina1:0,placa1:6,lamp1:6};
const poe=(n,x,y,o={})=>{const k=(x/GR|0)+'_'+(y/GR|0);(GC.get(k)||GC.set(k,[]).get(k)).push({n,x,y,v:/^(carv|pin|bet|anc)/.test(n)?1:/^(cap|flo|junco|sam|arb)/.test(n)?2:0,f:H(x,y,5)*6.28,a:1,...o});const r=o.r??RAIO[n];if(r)solido(x,y,r);if(n==='tronco1')for(const d of[-55,-18,18,55])solido(x+d,y-d*.08,18);if(n==='ruina1'){solido(x-55,y,18);solido(x+55,y,18)}if(/^par/.test(n))for(const d of[-80,-40,0,40,80])solido(x+d,y-14,44)},solido=(x,y,r)=>{for(let i=(x-r)/GR|0;i<=((x+r)/GR|0);i++)for(let j=(y-r)/GR|0;j<=((y+r)/GR|0);j++){const k=i+'_'+j;(SOL.get(k)||SOL.set(k,[]).get(k)).push([x,y,r])}};
const eixo=(x,y,[a,b,g])=>{const t=g*Math.PI/180,q=1/.643,c=Math.cos(t),s=Math.sin(t)*q,n=Math.hypot(c,s),X=x-a,Y=(y-b)*q;return[Math.abs((X*c+Y*s)/n),Math.abs((Y*c-X*s)/n)]},naPonte=(x,y)=>DJ.pontes.some(p=>{const[u,v]=eixo(x,y,p);return u<125&&v<56}),beira=(x,y)=>DJ.pontes.some(p=>{const[u,v]=eixo(x,y,p);return u<112&&v>=52&&v<74}),pertoPonte=(x,y)=>DJ.pontes.some(p=>{const[u,v]=eixo(x,y,p);return u<205&&v<120});
function planta(){const[vx,vy]=DJ.vila,[lx,ly]=DJ.lago,T=[];const longe=(x,y,r)=>T.every(t=>Math.hypot(t[0]-x,(t[1]-y)*1.4)>t[2]+r),tr=(n,x,y,r)=>{T.push([x,y,r]);poe(n,x,y)};
 const vila=(x,y)=>Math.hypot(x-vx,(y-vy)*1.3)<430,clar=(x,y)=>Math.hypot(x-lx-640,(y-ly-110)*1.4)<330;
 // marcos: árvore anciã, ruína, vila sem casas ainda (só lenha e lampiões)
 DJ.pontes.forEach(([a,b],i)=>poe('ponte'+(i+1),a,b,{chao:1}));
 tr('anciao',lx+650,ly+70,190);const R=[[lx-560,ly+300],[vx-1500,vy-820]];for(const[x,y]of R){const[e,g]=dado(x,y);if(e>120&&g>90)tr('ruina1',x,y,130)}
 for(const[dx,dy,n]of[[-190,-120,'lenha1'],[-90,-150,'lenha1'],[150,-160,'lenha1'],[230,120,'lamp1'],[-260,90,'lamp1'],[60,190,'toco1'],[-120,170,'toco1'],[300,-60,'toco1'],[-330,-60,'tronco1']])if(dado(vx+dx,vy+dy)[0]>85)tr(n,vx+dx,vy+dy,50);
 // placa e lampiões na beira da estrada
 const px=DJ.pontes[1]||DJ.pontes[0]||[W/2,HH/2];for(const[dx,dy,n]of[[-230,-105,'placa1'],[-190,100,'lamp1'],[190,-95,'lamp1']]){let x=px[0]+dx,y=px[1]+dy;for(let i=0;i<14&&dado(x,y)[0]<78;i++)y+=Math.sign(dy)*10;if(dado(x,y)[1]>25)tr(n,x,y,30)}
 // serra
 for(let y=60;y<HH;y+=104)for(let x=40;x<W;x+=150){const X=x+(y/104&1)*75+(H(x,y,1)-.5)*40,Y=y+(H(x,y,2)-.5)*30,[e,g,s]=dado(X,Y);if(s<215&&e>150&&g>120)tr(['par1','par2','par3'][H(x,y,3)*3|0],X,Y,96)}
 // árvores
 for(let y=30;y<HH;y+=74)for(let x=30;x<W;x+=74){const X=x+(H(x,y,11)-.5)*66,Y=y+(H(x,y,12)-.5)*66,[e,g,s]=dado(X,Y),m=fbm(X/620,Y/620,40),q=H(x,y,13);if(e<112||g<52||dado(X,Y-95)[0]<105||dado(X,Y-190)[0]<70||pertoPonte(X,Y-120)||vila(X,Y)||vila(X,Y-150)||clar(X,Y)||s<150)continue;const bord=Math.min(X,Y,W-X,HH-Y)<260,p=bord?.95:m>.56?.60:m>.45?.24:.05;if(q>p)continue;const pin=fbm(X/800+9,Y/800,60),b=H(x,y,14);let n;if(g<150&&b<.45)n=b<.22?'bet1':'bet2';else if(pin>.53+b*.12)n=['pin1','pin2','pin3'][H(x,y,15)*3|0];else n=b<.03?'morta1':['carv1','carv2','carv3','carv4'][H(x,y,15)*4|0];const r=n[0]==='c'?62:n[0]==='p'?46:40;if(longe(X,Y,r*.62))tr(n,X,Y,r*.62)}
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
// ---- desenho em lote ----
const MAXQ=5000,buf=new Float32Array(MAXQ*4*6);let nq=0;let B1,B2,IB,p1,p2,TX={};
const quad=(x,y,w,h,u,v,uw,vh,TW,TH,al,ba=0)=>{if(nq>=MAXQ)return;let k=nq++*24;const X=x+w,Y=y+h,a=u/TW,b=v/TH,c=(u+uw)/TW,d=(v+vh)/TH;for(const q of[x+ba,y,a,b,al,0,X+ba,y,c,b,al,0,X,Y,c,d,al,0,x,Y,a,d,al,0])buf[k++]=q};
const solta=u=>{if(!nq)return;gl.bindBuffer(gl.ARRAY_BUFFER,B2);gl.bufferSubData(gl.ARRAY_BUFFER,0,buf.subarray(0,nq*24));gl.uniform1i(p2.u.tx,u);gl.drawElements(gl.TRIANGLES,nq*6,gl.UNSIGNED_SHORT,0);nq=0};
let AN,AS,AH;const K=2.5;
const peca=(o,al)=>{const q=NT[o.n].o;let b=0;if(o.v===1)b=(Math.sin(gt*.9+o.f)+.5*Math.sin(gt*2.1+o.f*2))*1.5;else if(o.v===2){b=Math.sin(gt*1.7+o.x*.02)*1.4;const d=P.x-o.x;if(Math.abs(d)<26&&Math.abs(P.y-o.y)<18)b-=Math.sign(d||1)*5}quad(o.x-q[4]/K,o.y-q[5]/K,q[2]/K,q[3]/K,q[0],q[1],q[2],q[3],AN.width,AN.height,al,b)};
const sombra=o=>{const q=NT[o.n].s,k=1;if(q)quad(o.x-q[4]/k,o.y-q[5]/k,q[2]/k,q[3]/k,q[0],q[1],q[2],q[3],AS.width,AS.height,o.v===2?.7:.86)};
function mede(){const d=Math.min(devicePixelRatio||1,3);cv.width=Math.round(innerWidth*d);cv.height=Math.round(innerHeight*d);const b=innerWidth>innerHeight?cv.height/430:cv.width/430;Z=b*[.86,.64,1.12][zo-1];fazSombra();VW=cv.width/Z;VH=cv.height/Z}
let TD,FS,TS,sw=0,sh=0,EX;const fazSombra=()=>{if(!gl||!p2)return;EX=EX||gl.getExtension('EXT_blend_minmax');sw=cv.width>>1;sh=cv.height>>1;if(!TS){TS=gl.createTexture();FS=gl.createFramebuffer()}gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,TS);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,sw,sh,0,gl.RGBA,gl.UNSIGNED_BYTE,null);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);gl.bindFramebuffer(gl.FRAMEBUFFER,FS);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,TS,0);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.bindTexture(gl.TEXTURE_2D,TD)};
const losango=(x,y,r,u,a)=>{const s=Math.sin(a),q=MI[u];quad(x-r*Math.abs(s)-.6,y-r*.6,r*2*Math.abs(s)+1.2,r*1.2,q[0],q[1],q[2],q[3],AN.width,AN.height,1)};let MI;
function des(){const sx=abana?Math.sin(gt*90)*abana*14:0,X=Math.round((cx+sx)*Z)/Z,Y=Math.round((cy+sx*.6)*Z)/Z;gl.viewport(0,0,cv.width,cv.height);gl.disable(gl.BLEND);
 gl.useProgram(p1.p);gl.bindBuffer(gl.ARRAY_BUFFER,B1);gl.enableVertexAttribArray(0);gl.disableVertexAttribArray(1);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.uniform4f(p1.u.cam,X,Y,VW,VH);gl.uniform2f(p1.u.tam,W,HH);gl.uniform1f(p1.u.t,gt);for(const[n,i]of[['d1',0],['re',1],['ma',2],['te',3],['ro',4]])gl.uniform1i(p1.u[n],i);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
 gl.useProgram(p2.p);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.bindBuffer(gl.ARRAY_BUFFER,B2);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(0,4,gl.FLOAT,false,24,0);gl.vertexAttribPointer(1,2,gl.FLOAT,false,24,16);gl.uniform4f(p2.u.cam,X,Y,VW,VH);
 const V=[],C=[];for(let j=Math.max(0,(Y-240)/GR|0);j<=(Y+VH+480)/GR;j++)for(let i=Math.max(0,(X-420)/GR|0);i<=(X+VW+300)/GR;i++)for(const o of GC.get(i+'_'+j)||[]){const q=NT[o.n].o,l=o.x-q[4]/K,t=o.y-q[5]/K,s=NT[o.n].s;const sv=s&&o.x-s[4]<X+VW&&o.x-s[4]+s[2]>X&&o.y-s[5]<Y+VH&&o.y-s[5]+s[3]>Y;if(sv)C.push(o);if(l<X+VW+8&&l+q[2]/K>X-8&&t<Y+VH&&t+q[3]/K>Y)V.push(o)}
 // no chão: ponte, ninfeias e sombras
 for(const o of V)if(o.chao)peca(o,1);solta(5);gl.bindFramebuffer(gl.FRAMEBUFFER,FS);gl.viewport(0,0,sw,sh);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);if(EX)gl.blendEquation(EX.MAX_EXT);for(const o of C)if(!o.chao||o.n[0]!=='p')sombra(o);{const q=NT.roc3.s;quad(P.x-21,P.y-11,46,23,q[0],q[1],q[2],q[3],AS.width,AS.height,.95)}for(const b of BOR){const q=NT.roc5.s;quad(b.x-3,b.y-2,7,4,q[0],q[1],q[2],q[3],AS.width,AS.height,.6)}solta(6);if(EX)gl.blendEquation(gl.FUNC_ADD);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,cv.width,cv.height);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,TS);quad(X,Y,VW,VH,0,sh,sw,-sh,sw,sh,1);solta(0);gl.bindTexture(gl.TEXTURE_2D,TD);
 const A=V.filter(o=>!o.chao).sort((a,b)=>a.y-b.y);let i=0;const frente=o=>{const q=NT[o.n].o,l=o.x-q[4]/K,t=o.y-q[5]/K;return o.y>P.y+2&&q[3]>300&&P.x>l+18&&P.x<l+q[2]/K-18&&P.y-52>t-10&&P.y-34<t+q[3]/K-26};
 let tapa=0,eu;const um=o=>{const al=frente(o)?(tapa=1,.34):1;o.a+=(al-o.a)*.14;peca(o,o.a)};
 for(;i<A.length&&A[i].y<=P.y;i++)um(A[i]);solta(5);
 {const n=P.st==='correr'?['correr',Math.floor(P.t*21)%12]:P.st==='bate'?['g'+P.g,Math.min(13,Math.floor(P.t/.64*13+.5))]:['parado',Math.floor(gt*4)%8],q=HJ[n[0]+'_'+n[1]+'_'+P.d];eu=a=>{quad(P.x+q[4]/K,P.y+q[5]/K,q[2]/K,q[3]/K,q[0],q[1],q[2],q[3],AH.width,AH.height,a);solta(7)};eu(1)}
 for(;i<A.length;i++)um(A[i]);if(tapa){solta(5);eu(.5)}
 for(const p of PAR)losango(p.x,p.y-p.z,p.k?2.4:3.2,p.k?0:1+(p.f|0)%3,p.t*(p.k?14:3)+p.f);for(const b of BOR){const w=.35+.65*Math.abs(Math.sin(gt*13+b.f)),y=b.y-b.z-Math.sin(gt*3+b.f)*5,q=MI[4+b.c];for(const s of[-1,1])quad(b.x+(s<0?-4.2*w:0),y-3,4.2*w,6,q[0],q[1],q[2],q[3],AN.width,AN.height,1)}solta(5)}
// ---- controles ----
const J=$('joy'),jb=J.firstChild;let jid=null;const jm=e=>{const r=J.getBoundingClientRect();let x=(e.clientX-r.left-62)/50,y=(e.clientY-r.top-62)/50;const m=Math.hypot(x,y);if(m>1){x/=m;y/=m}mv.x=x;mv.y=y;jb.style.transform=`translate(${x*36}px,${y*36}px)`},jf=()=>{jid=null;mv.x=mv.y=0;jb.style.transform=''};
addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;if(e.clientX<innerWidth*.55&&jid===null){jid=e.pointerId;J.style.left=lim(e.clientX-62,6,innerWidth-130)+'px';J.style.top=lim(e.clientY-62,6,innerHeight-130)+'px';J.style.bottom='auto';jm(e)}});addEventListener('pointermove',e=>{if(e.pointerId===jid)jm(e)});for(const n of['pointerup','pointercancel'])addEventListener(n,e=>{if(e.pointerId===jid)jf()});
$('g').addEventListener('pointerdown',e=>{e.preventDefault();golpe()});$('z').onclick=()=>{zo=zo%3+1;mede();cx=P.x-VW/2;cy=P.y-VH/2};
const TC={};const tc=()=>{mv.x=(TC.d||TC.arrowright?1:0)-(TC.a||TC.arrowleft?1:0);mv.y=(TC.s||TC.arrowdown?1:0)-(TC.w||TC.arrowup?1:0)};addEventListener('keydown',e=>{const k=e.key.toLowerCase();if(k===' ')golpe();TC[k]=1;tc()});addEventListener('keyup',e=>{TC[e.key.toLowerCase()]=0;tc()});addEventListener('resize',()=>{mede()});addEventListener('contextmenu',e=>e.preventDefault());
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();aviso('A tela perdeu o desenho. Abra a página de novo.')});
// ---- início ----
async function ini(){if(!gl)return aviso('Este aparelho não abriu o modo de desenho 3D do navegador.');
 const[d1,re,ma,te,ro,an,as,ah,dj,nt,hj]=await Promise.all([...['dados1.png','relva.jpg','mata.jpg','terra.jpg','rocha.jpg','natureza.webp','sombras.webp','heroi.png'].map(im),...['dados.json','natureza.json','heroi.json'].map(js)]);DJ=dj;NT=nt;HJ=hj;W=dj.w;HH=dj.h;AN=an;AS=as;AH=ah;
 const c=document.createElement('canvas');c.width=d1.width;c.height=d1.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(d1,0,0);D1=x.getImageData(0,0,c.width,c.height);
 // cores miúdas (folhas, poeira, borboletas) num cantinho do atlas
 const at=document.createElement('canvas');at.width=an.width;at.height=an.height+16;const y=at.getContext('2d');y.drawImage(an,0,0);const CO=['#b08a5c','#c9973f','#a9772f','#8fae48','#f4a93c','#7fb2f0','#f3f0e6','#e87a96'];MI=CO.map((k,i)=>{y.fillStyle=k;const X=i*16+2,Y=an.height+2;y.beginPath();if(i<4){y.moveTo(X,Y+6);y.lineTo(X+6,Y+1);y.lineTo(X+12,Y+6);y.lineTo(X+6,Y+11)}else y.ellipse(X+6,Y+6,6,6,0,0,7);y.fill();return[X,Y,12,12]});AN=at;
 const mx=gl.getParameter(gl.MAX_TEXTURE_SIZE);if(mx<4096)return aviso('A placa de vídeo deste aparelho não aguenta o tamanho das imagens.');
 p1=prog(V1,F1);p2=prog(V2,F2);for(const p of[p1,p2]){gl.bindAttribLocation(p.p,0,p===p1?'a':'q');if(p===p2)gl.bindAttribLocation(p.p,1,'e');gl.linkProgram(p.p);for(const n in p.u)p.u[n]=gl.getUniformLocation(p.p,n)}
 TD=tex(d1,0,false,0);tex(re,1,false,1);tex(ma,1,false,2);tex(te,1,false,3);tex(ro,1,false,4);tex(at,0,true,5);tex(as,0,true,6);tex(ah,0,true,7);
 B1=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,B1);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,1,1,1,-1,-1,1,-1]),gl.STATIC_DRAW);B2=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,B2);gl.bufferData(gl.ARRAY_BUFFER,buf.byteLength,gl.DYNAMIC_DRAW);IB=gl.createBuffer();const ix=new Uint16Array(MAXQ*6);for(let i=0;i<MAXQ;i++)ix.set([0,1,2,0,2,3].map(k=>k+i*4),i*6);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,IB);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,ix,gl.STATIC_DRAW);
 planta();passo();const b=DJ.pontes[1]||DJ.pontes[0];[P.x,P.y]=[b[0]-330,b[1]+20];for(let r=0;r<400&&!livre(P.x,P.y);r+=10)[P.x,P.y]=[b[0]-330+Math.cos(r)*r,b[1]+20+Math.sin(r)*r*.6];mede();cx=P.x-VW/2;cy=P.y-VH/2;
 $('av').style.opacity=0;setTimeout(()=>$('av').style.display='none',500);let u=performance.now();const loop=n=>{const dt=lim((n-u)/1000,0,.05);u=n;if(!window.PARA){upd(dt);des()}requestAnimationFrame(loop)};requestAnimationFrame(loop);
 window.TESTE={P,mv,livre,upd,des,golpe,dado,mede,get DJ(){return DJ},vai(x,y){P.x=x;P.y=y;cx=x-VW/2;cy=y-26-VH/2},zoom(z){zo=z;mede()},n:()=>[...GC.values()].reduce((a,b)=>a+b.length,0)}}
ini().catch(e=>{console.error(e);aviso('Não consegui carregar. Feche e abra de novo.')})}
