// Heróis em 3D de verdade: malha .h3 (corpo+roupa com ossos) e poses .p3; a placa de vídeo desenha o herói num canvas que o jogo usa como figura.
const H3=(()=>{
 let gl=null,cv=null,P1,P2,U1,U2,fb,sh;const SH=1024,MAL={},POS={};
 const VS=`#version 300 es
precision highp float;precision highp int;layout(location=0)in ivec3 p;layout(location=1)in uvec4 b;layout(location=2)in vec4 w;layout(location=3)in vec4 c;uniform vec4 B[192];uniform mat4 M,S;uniform mat3 G;out vec3 x;out vec4 s;flat out vec4 k;
void main(){vec4 q=vec4(vec3(p)/8000.,1.);vec3 r=vec3(0.);for(int i=0;i<4;i++){int j=int(b[i])*3;r+=w[i]*vec3(dot(B[j],q),dot(B[j+1],q),dot(B[j+2],q));}x=G*r;s=S*vec4(x,1.);k=c;gl_Position=M*vec4(x,1.);}`,
 FS=`#version 300 es
precision highp float;in vec3 x;in vec4 s;flat in vec4 k;uniform highp sampler2DShadow sm;uniform vec3 L,E;uniform vec4 T;out vec4 o;
void main(){vec3 n=normalize(cross(dFdx(x),dFdy(x)));if(dot(n,E)<0.)n=-n;float f=k.a*255.,em=f>127.5?(f-128.)/100.:0.,me=f<=127.5?f/100.:0.;
 float d=dot(n,L),b=max(.0016*(1.-d),.0007);vec3 q=s.xyz*.5+.5;float z=0.;for(int i=0;i<4;i++)z+=texture(sm,vec3(q.xy+vec2(float(i&1)-.5,float(i>>1)-.5)*1.3/1024.,q.z-b-.0012));z*=.25;
 float l=max(d,0.)*z;vec3 C=k.rgb;vec3 a=mix(vec3(.41,.38,.39),vec3(.65,.64,.67),n.z*.5+.5);float bo=pow(1.-max(dot(n,E),0.),3.)*max(n.z,0.)*.22;
 vec3 r=C*(a+vec3(.74,.70,.62)*l)+bo*vec3(.9,.95,1.)*(.25+C);
 if(me>0.){vec3 R=reflect(-E,n);float h=smoothstep(-.1,.75,R.z),sp=pow(max(dot(R,L),0.),14.)*z;r=mix(r,C*(.42+.80*h)+C*l*.28,me*.7)+me*sp*(vec3(.55)+C*.5)*.55;}
 r=mix(r,C*1.12,em);r=mix(r,T.rgb,T.a);o=vec4(r,1.);}`,
 FS0=`#version 300 es
precision mediump float;flat in vec4 k;out vec4 o;void main(){o=vec4(1.);}`;
 const prog=(v,f)=>{const p=gl.createProgram();for(const[t,c]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const s=gl.createShader(t);gl.shaderSource(s,c);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error('her3 '+gl.getShaderInfoLog(s));gl.attachShader(p,s)}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error('her3 '+gl.getProgramInfoLog(p));return p};
 const loc=p=>{const r={};for(const n of['B','M','S','G','sm','L','E','T'])r[n]=gl.getUniformLocation(p,n);return r};
 function liga(){if(gl&&!gl.isContextLost())return true;cv=document.createElement('canvas');cv.width=cv.height=512;gl=cv.getContext('webgl2',{alpha:true,antialias:true,depth:true,premultipliedAlpha:true,preserveDrawingBuffer:true});if(!gl)return false;for(const k in MAL)MAL[k].vao=null;
  P1=prog(VS,FS0);P2=prog(VS,FS);U1=loc(P1);U2=loc(P2);sh=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,sh);gl.texStorage2D(gl.TEXTURE_2D,1,gl.DEPTH_COMPONENT24,SH,SH);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE]])gl.texParameteri(gl.TEXTURE_2D,a,b);
  fb=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,sh,0);gl.drawBuffers([gl.NONE]);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.enable(gl.DEPTH_TEST);return true}
 const abre=b=>{const d=new DataView(b),n=d.getUint32(4,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(b,8,n)));let o=8+n;const p=(T,q)=>{const a=new T(b.slice(o,o+q*T.BYTES_PER_ELEMENT));o+=(q*T.BYTES_PER_ELEMENT+3)&~3;return a};return[h,p]};
 const malha=(nome,buf)=>{const[h,p]=abre(buf),V=p(Int16Array,h.v*3),B=p(Uint8Array,h.v*4),W=p(Uint8Array,h.v*4),T=p(Uint16Array,h.t*3),C=p(Uint8Array,h.t*4);return MAL[nome]={h,V,B,W,T,C,vao:null}};
 const poses=(nome,buf)=>{const[h,p]=abre(buf);let n=0;for(const k in h.c)n=Math.max(n,h.c[k][0]+h.c[k][1]);h.D=p(Int16Array,n*h.o.length*7);return POS[nome]=h};
 function sobe(m){const n=m.h.t*3,a=new ArrayBuffer(n*20),i=new Int16Array(a),u=new Uint8Array(a);for(let k=0;k<n;k++){const v=m.T[k],t=k/3|0;i.set(m.V.subarray(v*3,v*3+3),k*10);u.set(m.B.subarray(v*4,v*4+4),k*20+8);u.set(m.W.subarray(v*4,v*4+4),k*20+12);u.set(m.C.subarray(t*4,t*4+4),k*20+16)}
  m.vao=gl.createVertexArray();gl.bindVertexArray(m.vao);gl.bindBuffer(gl.ARRAY_BUFFER,m.bf=gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,a,gl.STATIC_DRAW);for(let j=0;j<4;j++)gl.enableVertexAttribArray(j);gl.vertexAttribIPointer(0,3,gl.SHORT,20,0);gl.vertexAttribIPointer(1,4,gl.UNSIGNED_BYTE,20,8);gl.vertexAttribPointer(2,4,gl.UNSIGNED_BYTE,true,20,12);gl.vertexAttribPointer(3,4,gl.UNSIGNED_BYTE,true,20,16);gl.bindVertexArray(null);m.n=n}
 const larga=nome=>{const m=MAL[nome];if(m&&m.vao&&gl){gl.deleteBuffer(m.bf);gl.deleteVertexArray(m.vao)}delete MAL[nome]};
 // ossos no quadro f (fração) do clipe, com mistura opcional com outro clipe
 const Q=new Float32Array(64*7),Q2=new Float32Array(64*7),BU=new Float32Array(192*4);
 // cada osso é guardado como giro + afastamento da junta em relação ao osso pai (prende); na hora de desenhar volta para o corpo (monta).
 // Assim a mão não descola do braço entre dois quadros nem na passagem de um movimento para outro.
 const A1=new Float32Array(64*7),A2=new Float32Array(64*7),gv=(Z,z,a,b,c,i)=>{const x=Z[z],y=Z[z+1],q=Z[z+2],w=Z[z+3]*i,l=2/(x*x+y*y+q*q+w*w),u=(y*c-q*b)*l,v=(q*a-x*c)*l,t=(x*b-y*a)*l,k=w;R3[0]=a+k*u+y*t-q*v;R3[1]=b+k*v+q*u-x*t;R3[2]=c+k*t+x*v-y*u},R3=[0,0,0],JP=new Float32Array(64*3);
 const prende=(ps,D,a,Z)=>{const nb=ps.o.length;for(let o=0;o<nb;o++){const z=o*7,u=a+z,J=ps.J[o];const l=1/Math.hypot(D[u],D[u+1],D[u+2],D[u+3]);for(let k=0;k<4;k++)Z[z+k]=D[u+k]*l;gv(Z,z,J[0],J[1],J[2],1);for(let k=0;k<3;k++)JP[o*3+k]=R3[k]+D[u+4+k]/8000;for(let k=0;k<3;k++)Z[z+4+k]=D[u+4+k]/8000}
  for(const[o,p]of ps.pa){const z=o*7;if(p<0){for(let k=0;k<3;k++)Z[z+4+k]=JP[o*3+k];continue}const q=p*7,J=ps.J[o],u=a+q;gv(Z,q,J[0],J[1],J[2],1);gv(Z,q,JP[o*3]-R3[0]-D[u+4]/8000,JP[o*3+1]-R3[1]-D[u+5]/8000,JP[o*3+2]-R3[2]-D[u+6]/8000,-1);for(let k=0;k<3;k++)Z[z+4+k]=R3[k]}};
 const monta=(ps,Z)=>{for(const[o,p]of ps.pa){const z=o*7,J=ps.J[o],l=1/Math.hypot(Z[z],Z[z+1],Z[z+2],Z[z+3]);for(let k=0;k<4;k++)Z[z+k]*=l;let a=Z[z+4],b=Z[z+5],c=Z[z+6];if(p>=0){const q=p*7;gv(Z,q,J[0]+a,J[1]+b,J[2]+c,1);a=R3[0]+Z[q+4];b=R3[1]+Z[q+5];c=R3[2]+Z[q+6]}gv(Z,z,J[0],J[1],J[2],1);Z[z+4]=a-R3[0];Z[z+5]=b-R3[1];Z[z+6]=c-R3[2]}};
 const mist=(Z,Y,z,w)=>{let s=0;for(let k=0;k<4;k++)s+=Z[z+k]*Y[z+k];s=s<0?-w:w;for(let k=0;k<4;k++)Z[z+k]=Z[z+k]*(1-w)+Y[z+k]*s;for(let k=4;k<7;k++)Z[z+k]=Z[z+k]*(1-w)+Y[z+k]*w};
 const le=(ps,cl,f,Z)=>{if(!ps.J)ps.J=ps.o.map(n=>ps.j[n]);const c=ps.c[cl]||ps.c.parado,n=c[1],nb=ps.o.length;if(c[3])f=((f%n)+n)%n;else f=Math.max(0,Math.min(n-1,f));const i=Math.floor(f),g=f-i,j=c[3]?(i+1)%n:Math.min(i+1,n-1);prende(ps,ps.D,(c[0]+i)*nb*7,Z);if(g>.001&&j!==i){prende(ps,ps.D,(c[0]+j)*nb*7,A1);for(let o=0;o<nb;o++)mist(Z,A1,o*7,g)}};
 const une=(nb,w)=>{for(let o=0;o<nb;o++)mist(Q,Q2,o*7,w)};
 // pernas de um clipe com o tronco de outro (andar atacando)
 const pernas=(ps,cl,f,w)=>{le(ps,cl,f,Q2);ps.PN=ps.PN||ps.o.map((n,i)=>/^(thigh|calf|foot|ball)_/.test(n)?i*7:-1).filter(i=>i>=0);for(const z of ps.PN)mist(Q,Q2,z,w);const p=ps.o.indexOf('pelvis')*7+6;Q[p]+=(Q2[p]-Q[p])*w*.75};
 const ossos=(ps,m)=>{const mp=m.mp&&m.mpp===ps?m.mp:(m.mpp=ps,m.mp=m.h.o.map(n=>{const i=ps.o.indexOf(n);return i<0?ps.o.indexOf('spine_03'):i}));mp.forEach((i,j)=>{const z=i*7;let x=Q[z],y=Q[z+1],q=Q[z+2],w=Q[z+3];const l=1/Math.hypot(x,y,q,w);x*=l;y*=l;q*=l;w*=l;BU.set([1-2*(y*y+q*q),2*(x*y-q*w),2*(x*q+y*w),Q[z+4],2*(x*y+q*w),1-2*(x*x+q*q),2*(y*q-x*w),Q[z+5],2*(x*q-y*w),2*(y*q+x*w),1-2*(x*x+y*y),Q[z+6]],j*12)})};
 const nz=v=>{const l=Math.hypot(...v);return v.map(a=>a/l)},LZ=nz([-.50,-.52,.72]);
 // o: {sp,po,cl,f,cl2,f2,w,g (graus), k (px por metro), tam (px), ax, ay (fração da âncora), el (elevação da câmera), tint}
 function desenha(o){if(!liga())return null;const m=MAL[o.sp],ps=POS[o.po];if(!m||!ps)return null;if(!m.vao)sobe(m);const S=o.tam;if(cv.width!==S||cv.height!==(o.alt||S)){cv.width=S;cv.height=o.alt||S}
  le(ps,o.cl,o.f,Q);if(o.cl2&&o.w>0){le(ps,o.cl2,o.f2,Q2);une(ps.o.length,Math.min(1,o.w))}if(o.pw>0)pernas(ps,o.pcl,o.pf,Math.min(1,o.pw));monta(ps,Q);ossos(ps,m);
  const a=o.g*Math.PI/180,c=Math.cos(a),s=Math.sin(a),G=[c,s,0,-s,c,0,0,0,1],e=(o.el??40)*Math.PI/180,ce=Math.cos(e),se=Math.sin(e),W=cv.width,H=cv.height,kx=2*o.k/W,ky=2*o.k/H,ox=2*o.ax-1,oy=1-2*o.ay,dz=.16;
  // tela: x = x; y = z*cos + y*sen; fundo: quanto mais longe, maior
  const M=[kx,0,0,0, 0,ky*se,dz*ce,0, 0,ky*ce,-dz*se,0, ox,oy,0,1],E=[0,-ce,se];
  const L=LZ,X=nz([-L[1],L[0],0]),Y=[L[1]*X[2]-L[2]*X[1],L[2]*X[0]-L[0]*X[2],L[0]*X[1]-L[1]*X[0]],r=1/1.9,cz=.95,SM=[X[0]*r,Y[0]*r,-L[0]*.2,0,X[1]*r,Y[1]*r,-L[1]*.2,0,X[2]*r,Y[2]*r,-L[2]*.2,0,-X[2]*r*cz,-Y[2]*r*cz,L[2]*.2*cz,1];
  gl.bindVertexArray(m.vao);gl.disable(gl.CULL_FACE);gl.disable(gl.BLEND);
  const poe=(p,u,A)=>{gl.useProgram(p);gl.uniform4fv(u.B,BU.subarray(0,m.h.o.length*12));gl.uniformMatrix4fv(u.M,false,A);gl.uniformMatrix4fv(u.S,false,SM);gl.uniformMatrix3fv(u.G,false,G)};
  gl.bindTexture(gl.TEXTURE_2D,null);gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,SH,SH);gl.clear(gl.DEPTH_BUFFER_BIT);poe(P1,U1,SM);gl.drawArrays(gl.TRIANGLES,0,m.n);
  gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,W,H);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);poe(P2,U2,M);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,sh);gl.uniform1i(U2.sm,0);gl.uniform3fv(U2.L,L);gl.uniform3fv(U2.E,E);gl.uniform4fv(U2.T,o.tint||[0,0,0,0]);gl.drawArrays(gl.TRIANGLES,0,m.n);gl.bindVertexArray(null);return cv}
 return{monta,malha,poses,desenha,larga,MAL,POS,liga,Q,le}})();
