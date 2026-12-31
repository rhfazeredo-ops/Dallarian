// Mapa novo do continente (n3): o chão é desenhado pela placa de vídeo, na definição da tela (distâncias em n3_<mapa>_d, cores em _c, sombras em _s, flores e pontes em _z).
// As peças (árvores, casas, pedras) são folhas n3_<mapa>_<k>.webp em 2,5x e entram na lista M.pecas como as outras folhas avulsas (p[8]=folha, p[9]=escala).
let N3=null;const n3Fo=48;
const n3De=n=>D[n]&&D[n].n3,n3Lista=(n,o)=>[...o.fo.map(k=>'n3_'+n+'_'+k),'n3_'+n+'_d','n3_'+n+'_c','n3_'+n+'_s',...(o.z?['n3_'+n+'_z']:[]),'n3_det','n3_det2','n3_ru'];
function n3Liga(){
 const cv=document.createElement('canvas'),gl=cv.getContext('webgl',{alpha:false,antialias:false,depth:false,stencil:false,premultipliedAlpha:true});if(!gl)return N3={ruim:1};
 const V=`attribute vec2 a;varying vec2 p;uniform vec4 cam;void main(){p=cam.xy+(a*vec2(.5,-.5)+.5)*cam.zw;gl_Position=vec4(a,0.,1.);}`,
 F1=`precision highp float;varying vec2 p;uniform sampler2D d,c,t1,t2,ru,sh;uniform vec2 tam,qz;uniform float ba,ag,lj;
vec3 pal(vec2 o){vec2 k=clamp(p/16.,vec2(2.),qz-2.);return texture2D(c,(k+o*qz)/(qz*2.)).rgb;}
void main(){vec3 D=(texture2D(d,p/tam).rgb*255.-128.)/.7;float n1=texture2D(ru,p/736.).r,n2=texture2D(ru,p/240.+.3).r;vec3 L=texture2D(ru,p/8320.+.17).rgb,T=texture2D(t1,p/410.).rgb,Q=texture2D(t2,p/410.).rgb;
 float e=D.r+(n1-.5)*26.+(n2-.5)*13.,g=D.g+(n1-.5)*12.+(n2-.5)*6.,l=D.b+(n2-.5)*2.,mata=smoothstep(.42,.62,L.r+(n1-.5)*.35);
 vec3 b=pal(vec2(0.));float dt=ba<1.5?T.r:ba<2.5?T.b:mix(Q.g,Q.b,.45);b*=1.+(dt*1.9922-1.)*(ba<1.5?1.25:1.1);
 if(ba<1.5)b*=mix(vec3(1.06,1.04,.98),vec3(.80,.86,.88),mata);else b*=mix(vec3(1.03,1.02,1.),vec3(.93,.95,.99),mata);
 b*=mix(vec3(1.),ba<1.5?vec3(.96,.90,.80):vec3(.95,.93,.93),smoothstep(-26.,0.,e)*.8);vec3 k=b,ter=pal(vec2(1.,0.))*(1.+(T.g*1.9922-1.)*1.15);
 if(e>-4.){vec3 r=ter*mix(.80,1.05,smoothstep(0.,15.,e));r*=1.-.09*smoothstep(8.,0.,abs(e-30.+(n1-.5)*10.));k=mix(b,r,smoothstep(-2.,2.,e));}
 if(l>-3.){vec3 q=pal(vec2(1.))*(lj>.5?mix(Q.b,T.g,.5):texture2D(t2,p/250.).r)*2.02;q*=mix(.72,1.,smoothstep(0.,7.,l));k=mix(k,q,smoothstep(-1.2,1.2,l));}
 float s=1.;
 if(g>-20.){k*=mix(1.,.86,smoothstep(-16.,0.,g)*step(g,0.));if(g>0.){float a=(texture2D(d,(p-vec2(0.,15.))/tam).g*255.-128.)/.7+(texture2D(ru,(p-vec2(0.,15.))/736.).r-.5)*12.,f=clamp(g/80.,0.,1.);vec3 w=pal(vec2(0.,1.));
  if(ag>2.5){w=mix(w*.55,w*1.12,smoothstep(0.,.16,f));if(a>0.)s=0.;}
  else if(ag>1.5){w=w*(1.+(T.b*1.9922-1.)*1.2)*mix(1.06,.92,f);float z=texture2D(ru,p/520.).g;w+=z*z*vec3(.20,.22,.24);w=mix(vec3(.93,.96,1.),w,smoothstep(0.,9.,g));}
  else{w=mix(w*1.12+vec3(.02,.06,.04),w*vec3(.60,.70,.82),smoothstep(.05,1.,f));w=mix(ter*vec3(.62,.80,.76),w,smoothstep(0.,.22,f)*.72+.28);if(a>0.)s=0.;}
  if(a<=0.&&ag<1.5||a<=0.&&ag>2.5){float z=clamp(-a/15.,0.,1.);w=ter*mix(vec3(.80,.74,.70),vec3(.50,.48,.52),1.-z)*(.86+.28*n2);}
  k=mix(k,w,smoothstep(-.8,.8,g));}}
 k*=mix(vec3(.95,.97,1.03),vec3(1.04,1.01,.96),L.b);float o=texture2D(sh,p/tam).r;k*=mix(vec3(1.),ba>1.5&&ba<2.5?vec3(.56,.62,.78):vec3(.50,.53,.62),o);gl_FragColor=vec4(k,s);}`,
 F3=`precision highp float;varying vec2 p;uniform sampler2D ch,d,ru;uniform vec2 tam;uniform vec4 gu;uniform float t,ag;
void main(){vec2 k=(p-gu.xy)/gu.zw;vec4 b=texture2D(ch,vec2(k.x,1.-k.y));vec3 c=b.rgb;
 if(b.a<.5){float n1=texture2D(ru,p/736.).r,n2=texture2D(ru,p/240.+.3).r,g=(texture2D(d,p/tam).g*255.-128.)/.7+(n1-.5)*12.+(n2-.5)*6.;vec2 z=vec2(p.x,p.y*1.5)/330.+(vec2(n1,n2)-.5)*.05;
  float a=texture2D(ru,z+vec2(t*.010,-t*.016)).g,e=texture2D(ru,z*.83+vec2(-t*.012,-t*.009)+.4).g,o=texture2D(ru,p/900.+vec2(t*.012,-t*.010)).b;
  if(ag>3.5){c+=(a*.7+e*.5)*smoothstep(.3,.75,o)*(c*.7+.12);c*=.84+.36*o+.06*sin(t*.9+p.x*.01);}
  else if(ag>2.5){c=mix(c*vec3(.62,.34,.30),c*vec3(1.25,1.12,.9)+vec3(.16,.07,0.),smoothstep(.10,.55,a+e*.8+o*.35-.18));c*=.92+.10*sin(t*.8+n1*9.);}
  else{c+=(a*.55+e*.35+a*e)*smoothstep(.35,.75,o)*vec3(.13,.18,.16);c*=.95+.13*o;c=mix(c,vec3(.88,.95,.93),smoothstep(3.,1.,abs(g-19.-1.8*sin(t*1.3+p.x*.035)))*.55);}}
 gl_FragColor=vec4(c,1.);}`,
 V2=`attribute vec4 a;varying vec2 v;uniform vec4 cam;void main(){v=a.zw;vec2 s=(a.xy-cam.xy)/cam.zw;gl_Position=vec4(s.x*2.-1.,1.-s.y*2.,0.,1.);}`,F2=`precision mediump float;varying vec2 v;uniform sampler2D z;void main(){gl_FragColor=texture2D(z,v);}`;
 const pr=(v,f)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.bindAttribLocation(p,0,'a');gl.linkProgram(p);const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name;u[n]=gl.getUniformLocation(p,n)}return{p,u}};
 const N={cv,gl,T:{},m:'',p1:pr(V,F1),p3:pr(V,F3),p2:pr(V2,F2),B:gl.createBuffer(),Q:gl.createBuffer(),G:gl.createTexture(),F:gl.createFramebuffer(),gu:[0,0,1,1],gw:0,gh:0,sujo:1};gl.bindBuffer(gl.ARRAY_BUFFER,N.B);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,1,1,1,-1,-1,1,-1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.disable(gl.DEPTH_TEST);
 N.tex=(i,rep,pre)=>{const t=gl.createTexture();gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!!pre);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);const w=rep?gl.REPEAT:gl.CLAMP_TO_EDGE;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,w);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,w);if(rep)gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,rep?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);return t};
 cv.addEventListener('webglcontextlost',e=>{e.preventDefault();N3=null});return N3=N}
function n3Mapa(){const N=N3||n3Liga();if(N.ruim)return N;if(N.m===id&&N.o===M.n3)return N;const{gl,T}=N,o=M.n3,s='n3_'+id+'_',S=n=>N.tex(I[s+n]);for(const k of['d','c','s','z'])if(T[k]){gl.deleteTexture(T[k]);T[k]=null}T.d=S('d');T.c=S('c');T.s=S('s');if(o.z)T.z=N.tex(I[s+'z'],0,1);if(!T.t1){T.t1=N.tex(I.n3_det,1);T.t2=N.tex(I.n3_det2,1);T.ru=N.tex(I.n3_ru,1)}
 // flores, capim e pontes: por quadrado de 512, para achar depressa
 N.gr={};const poe=(x,y,q)=>{const k=(x>>9)+'_'+(y>>9);(N.gr[k]=N.gr[k]||[]).push(q)};if(o.z){for(let i=0;i<o.de.length;i+=3){const r=o.dz[o.de[i]];poe(o.de[i+1],o.de[i+2],[o.de[i+1]-r[4],o.de[i+2]-r[5],r[2]/2.5,r[3]/2.5,r[0],r[1],r[2],r[3],o.de[i+2]])}}
 N.m=id;N.o=o;N.sujo=1;return N}
const n3Tex=(N,L)=>{const gl=N.gl;L.forEach(([u,n,t],i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);gl.uniform1i(u[n],i)})};
const n3Ag={rio:1,mar:1,frio:1,brejo:1,gelo:2,lava:3,arcano:4,aurora:4};
function n3Parado(N,R){const{gl,T,p1,p2}=N,o=M.n3;gl.useProgram(p1.p);gl.bindBuffer(gl.ARRAY_BUFFER,N.B);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.uniform4f(p1.u.cam,...R);gl.uniform2f(p1.u.tam,M.w,M.h);gl.uniform2f(p1.u.qz,o.q[0],o.q[1]);gl.uniform1f(p1.u.ba,o.b);gl.uniform1f(p1.u.lj,/^(caldeira|garganta)$/.test(id)?1:0);gl.uniform1f(p1.u.ag,n3Ag[M.tipoagua]||1);n3Tex(N,[[p1.u,'d',T.d],[p1.u,'c',T.c],[p1.u,'t1',T.t1],[p1.u,'t2',T.t2],[p1.u,'ru',T.ru],[p1.u,'sh',T.s]]);gl.disable(gl.BLEND);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
 if(!o.z)return;const A=[],W=I['n3_'+id+'_z'].width,H=I['n3_'+id+'_z'].height,q=(x,y,w,h,u,v,a,b)=>{const L=[[x,y,u/W,v/H],[x+w,y,(u+a)/W,v/H],[x,y+h,u/W,(v+b)/H],[x+w,y+h,(u+a)/W,(v+b)/H]];A.push(...L[0],...L[1],...L[2],...L[2],...L[1],...L[3])};
 for(const[r,x,y,e]of o.ch||[]){const z=o.dz[r];if(x<R[0]+R[2]&&x+z[2]/2.5*e>R[0]&&y<R[1]+R[3]&&y+z[3]/2.5*e>R[1])q(x,y,z[2]/2.5*e,z[3]/2.5*e,...z.slice(0,4))}
 const D_=[];for(let j=R[1]-60>>9;j<=R[1]+R[3]+60>>9;j++)for(let i=R[0]-60>>9;i<=R[0]+R[2]+60>>9;i++)for(const d of N.gr[i+'_'+j]||[])if(d[0]<R[0]+R[2]&&d[0]+d[2]>R[0]&&d[1]<R[1]+R[3]&&d[1]+d[3]>R[1])D_.push(d);D_.sort((a,b)=>a[8]-b[8]);if(R[2]<3000)for(const d of D_)q(...d);
 if(!A.length)return;gl.useProgram(p2.p);gl.uniform4f(p2.u.cam,...R);n3Tex(N,[[p2.u,'z',T.z]]);gl.bindBuffer(gl.ARRAY_BUFFER,N.Q);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(A),gl.DYNAMIC_DRAW);gl.vertexAttribPointer(0,4,gl.FLOAT,false,0,0);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.drawArrays(gl.TRIANGLES,0,A.length/4);gl.disable(gl.BLEND)}
// (x,y,w,h) do mapa em pw x ph pontos da tela. vivo: guarda o chão parado com folga e só refaz quando a câmera anda
function n3Tela(x,y,w,h,pw,ph,vivo){const N=n3Mapa();if(N.ruim)return null;const{gl,cv,T,p3}=N;let R=[x,y,w,h],GW=pw,GH=ph;if(vivo){const z=pw/w,f=Math.round(n3Fo*z)/z;GW=pw+Math.round(f*z)*2;GH=ph+Math.round(f*z)*2;const a=x-N.gu[0],b=y-N.gu[1];if(!N.sujo&&N.gw===GW&&N.gh===GH&&a>=0&&b>=0&&a+w<=N.gu[2]+.01&&b+h<=N.gu[3]+.01)R=null;else R=[x-f,y-f,GW/z,GH/z]}
 if(cv.width!==pw||cv.height!==ph){cv.width=pw;cv.height=ph}
 if(R){if(N.gw!==GW||N.gh!==GH){gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,N.G);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,GW,GH,0,gl.RGBA,gl.UNSIGNED_BYTE,null);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.NEAREST],[gl.TEXTURE_MAG_FILTER,gl.NEAREST],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);gl.bindFramebuffer(gl.FRAMEBUFFER,N.F);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,N.G,0);N.gw=GW;N.gh=GH}
  gl.bindFramebuffer(gl.FRAMEBUFFER,N.F);gl.viewport(0,0,GW,GH);n3Parado(N,R);N.gu=R;N.sujo=!vivo}
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,pw,ph);gl.useProgram(p3.p);gl.bindBuffer(gl.ARRAY_BUFFER,N.B);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.uniform4f(p3.u.cam,x,y,w,h);gl.uniform4f(p3.u.gu,...N.gu);gl.uniform2f(p3.u.tam,M.w,M.h);gl.uniform1f(p3.u.t,gt);gl.uniform1f(p3.u.ag,n3Ag[M.tipoagua]||1);n3Tex(N,[[p3.u,'ch',N.G],[p3.u,'d',T.d],[p3.u,'ru',T.ru]]);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);return cv}
function n3Fundo(h,x,y,w,hh,dx,dy,e){const a=h.getTransform().a*e,x0=Math.max(0,x),y0=Math.max(0,y),x1=Math.min(M.w,x+w),y1=Math.min(M.h,y+hh);if(x1<=x0||y1<=y0)return;const vivo=h===g&&!VOO&&e===1,pw=Math.min(4096,Math.round((x1-x0)*a)),ph=Math.min(4096,Math.round((y1-y0)*a)),c=n3Tela(x0,y0,x1-x0,y1-y0,pw,ph,vivo);if(c)h.drawImage(c,dx+(x0-x)*e,dy+(y0-y)*e,(x1-x0)*e,(y1-y0)*e);else{h.fillStyle=M.n3.b===2?'#cfdcf0':M.n3.b===3?'#c79a62':'#5b8a45';h.fillRect(dx+(x0-x)*e,dy+(y0-y)*e,(x1-x0)*e,(y1-y0)*e)}}
