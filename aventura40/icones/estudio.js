// Estúdio dos ícones: cada ícone é uma função que devolve um grupo 3D; a foto soma 40 luzes sorteadas (sombra macia e cantos escuros)
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
window.THREE=THREE;
const S=640,r=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});r.setSize(S,S);r.setPixelRatio(1);document.body.append(r.domElement);
r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;r.toneMapping=THREE.NoToneMapping;r.setClearColor(0,0);
const pm=new THREE.PMREMGenerator(r);
// céu do estúdio: quente em cima à esquerda, azul embaixo à direita, duas janelas fortes para o metal brilhar
const ceu=new THREE.Scene();{const g=new THREE.SphereGeometry(20,32,16),c=[],p=g.attributes.position,A=new THREE.Color('#ffe7bd'),B=new THREE.Color('#2b3566'),M=new THREE.Color('#8d86a8');for(let i=0;i<p.count;i++){const t=(p.getY(i)*.75-p.getX(i)*.5)/20,k=t>0?M.clone().lerp(A,Math.min(1,t*1.2)):M.clone().lerp(B,Math.min(1,-t*1.3));c.push(k.r*1.1,k.g*1.1,k.b*1.1)}g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));ceu.add(new THREE.Mesh(g,new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.BackSide})));
const jan=(x,y,z,w,h,c,k)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(k),side:THREE.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);ceu.add(m)};jan(-9,11,8,9,7,'#fff2d0',7);jan(12,2,4,3,10,'#9fc4ff',3.5);jan(0,-8,10,14,3,'#ffb070',1);jan(-3,4,15,15,9,'#fff0d0',1.9);jan(7,-3,13,7,7,'#c0b0e8',.9)}
const env=pm.fromScene(ceu,.03).texture;
const cam=new THREE.PerspectiveCamera(22,1,.1,100);
// ---------- materiais ----------
const mat=(c,m=0,ro=.6,e=0)=>new THREE.MeshStandardMaterial({color:c,metalness:m,roughness:ro,flatShading:true,envMapIntensity:m?1.15:.55,emissive:e?c:0,emissiveIntensity:e,side:THREE.DoubleSide});
const M={ouro:()=>mat('#ffc53a',.72,.3),ouroE:()=>mat('#dd9422',.75,.38),prata:()=>mat('#dfe8f6',.75,.28),ferro:()=>mat('#6d7688',.8,.42),ferroE:()=>mat('#3d4356',.7,.5),cobre:()=>mat('#d27a3c',.85,.36),couro:()=>mat('#b5692e',0,.66),couroE:()=>mat('#6b3616',0,.72),couroC:()=>mat('#dd9a50',0,.68),papel:()=>mat('#f0dcae',0,.85),papelE:()=>mat('#cfae72',0,.85),azul:()=>mat('#2f62dc',.1,.5),azulE:()=>mat('#1c378c',.1,.55),verm:()=>mat('#d8322c',.1,.5),vermE:()=>mat('#86161c',.1,.55),roxo:()=>mat('#7b3fd0',.1,.5),roxoE:()=>mat('#432080',.1,.55),branco:()=>mat('#f6f1e6',0,.6),mad:()=>mat('#9a5c2c',0,.75),madE:()=>mat('#6a3a18',0,.8),pedra:()=>mat('#8b8ca0',0,.85),pedraE:()=>mat('#5f6078',0,.88),verde:()=>mat('#58b43c',0,.6),preto:()=>mat('#1c1626',.2,.6),
 gema:(c,e=.55)=>{const m=mat(c,.15,.08,e);m.envMapIntensity=1.6;return m},luz:(c,e=1)=>{const m=mat(c,0,1,e);return m}};
window.M=M;
// ---------- peças ----------
const P=Math.PI,K={};window.K=K;
const me=(g,m)=>{const o=new THREE.Mesh(g.index?g.toNonIndexed():g,m);o.geometry.computeVertexNormals();o.castShadow=o.receiveShadow=true;return o};
K.me=me;K.g=(...a)=>{const g=new THREE.Group();g.add(...a.flat(9).filter(Boolean));return g};
K.em=(o,x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1)=>{o.position.set(x,y,z);o.rotation.set(rx,ry,rz);Array.isArray(s)?o.scale.set(...s):o.scale.setScalar(s);return o};
// contorno 2D [[x,y],...] vira placa com chanfro
K.forma=p=>{if(p instanceof THREE.Shape)return p;const s=new THREE.Shape();p.forEach((q,i)=>i?s.lineTo(...q):s.moveTo(...q));s.closePath();return s};
K.placa=(p,e,m,b=.05,furos=[],seg=2)=>{const s=K.forma(p);furos.forEach(f=>s.holes.push(K.forma(f)));const g=new THREE.ExtrudeGeometry(s,{depth:Math.max(.001,e-2*b),bevelEnabled:b>0,bevelThickness:b,bevelSize:b,bevelOffset:-b,bevelSegments:seg,curveSegments:10});g.translate(0,0,-e/2+b);return me(g,m)};
// caixa chanfrada
K.caixa=(w,h,d,m,b=.05)=>K.placa([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],d,m,b,[],1);
K.torno=(p,m,n=12,a=P*2,i=0)=>me(new THREE.LatheGeometry(p.map(q=>new THREE.Vector2(...q)),n,i,a),m);
K.cil=(r1,r2,h,m,n=12)=>me(new THREE.CylinderGeometry(r1,r2,h,n),m);
K.bola=(r,m,d=1)=>me(new THREE.IcosahedronGeometry(r,d),m);
K.gemaG=(r,m,n=8,h=1)=>K.torno([[0,-r*.62*h],[r*.98,r*.02],[r*.72,r*.34*h],[0,r*.36*h]].map(q=>[Math.max(.0001,q[0]),q[1]]),m,n);
K.octa=(r,m)=>me(new THREE.OctahedronGeometry(r,0),m);
K.anel=(R,t,m,n=24,a=P*2,k=6)=>me(new THREE.TorusGeometry(R,t,k,n,a),m);
K.tubo=(pts,r,m,n=24,k=7,fecha=false)=>me(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p)),fecha),n,r,k,fecha),m);
// contorno de arco/círculo
K.circ=(r,n=20,a0=0,a1=P*2,x=0,y=0,ry=r)=>Array.from({length:n},(_,i)=>{const a=a0+(a1-a0)*i/(Math.abs(a1-a0)>=P*2-.01?n:n-1);return[x+Math.cos(a)*r,y+Math.sin(a)*ry]});
K.estrela=(n,R,r,a0=P/2)=>Array.from({length:n*2},(_,i)=>{const a=a0+i*P/n,q=i%2?r:R;return[Math.cos(a)*q,Math.sin(a)*q]});
// estrela facetada com miolo alto
K.estrela3=(n,R,r,h,m,a0=P/2)=>{const p=K.estrela(n,R,r,a0),v=[];for(const s of[1,-1])p.forEach((a,i)=>{const b=p[(i+1)%p.length];s>0?v.push(...a,0,...b,0,0,0,h):v.push(...b,0,...a,0,0,0,-h)});const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));return me(g,m)};
// superfície por função (u,v em 0..1), com espessura visual dos dois lados
K.pano=(f,nu,nv,m)=>{const v=[];for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const a=f(i/nu,j/nv),b=f((i+1)/nu,j/nv),c=f((i+1)/nu,(j+1)/nv),d=f(i/nu,(j+1)/nv);v.push(...a,...b,...c,...a,...c,...d)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));return me(g,m)};
K.esp=p=>p.map(([x,y])=>[-x,y]).reverse();K.sim=p=>[...p,...K.esp(p).filter(([x])=>Math.abs(x)>1e-4)];
K.mut=(o,f)=>{const p=o.geometry.attributes.position;for(let i=0;i<p.count;i++){const q=f(p.getX(i),p.getY(i),p.getZ(i));p.setXYZ(i,...q)}o.geometry.computeVertexNormals();return o};
// ---------- foto ----------
const IC={};window.IC=IC;
window.foto=(n,o={})=>{const sc=new THREE.Scene();sc.environment=env;const raw=IC[n](),giro=raw.userData.giro||[.22,-.42,0],G=new THREE.Group();raw.rotation.set(...giro);G.add(raw);sc.add(G);G.updateMatrixWorld(true);
 // enquadra pela silhueta real
 const b=new THREE.Box3(),v=new THREE.Vector3();G.traverse(m=>{if(!m.isMesh||m.userData.fora)return;const p=m.geometry.attributes.position;for(let i=0;i<p.count;i++)b.expandByPoint(v.fromBufferAttribute(p,i).applyMatrix4(m.matrixWorld))});
 const c=b.getCenter(new THREE.Vector3()),t=b.getSize(new THREE.Vector3());G.position.sub(c);const T=Math.max(t.x,t.y)*(o.folga||1.1)/2,D=T/Math.tan(11*P/180)+t.z*.35;cam.position.set(0,0,D);cam.lookAt(0,0,0);cam.updateProjectionMatrix();
 const k=new THREE.DirectionalLight('#fff0cf',1),q=T*1.9;k.castShadow=true;k.shadow.mapSize.set(768,768);Object.assign(k.shadow.camera,{left:-q,right:q,top:q,bottom:-q,near:.1,far:T*14});k.shadow.bias=-.0008;k.shadow.normalBias=.012*T;sc.add(k,k.target);
 const rim=new THREE.DirectionalLight('#86b4ff',1.5);rim.position.set(5,1.5,-3.2);sc.add(rim);sc.environmentIntensity=.62;
 const N=o.n||36,ac=new Float32Array(S*S*4),px=new Uint8Array(S*S*4),gl=r.getContext();let s=7;const rn=()=>(s=(s*16807)%2147483647)/2147483647;
 for(let i=0;i<N;i++){const A=i%3!==2;if(A){k.color.set('#fff0cf');k.intensity=3.5;k.position.set(-3.1+rn()*1.5,4.2+rn()*1.4,4.4+rn()*1.4)}else{const a=rn()*P*2,h=.25+rn()*.75,w=Math.sqrt(1-h*h);k.color.set('#c9d4ff');k.intensity=1.9;k.position.set(Math.cos(a)*w*6,h*6,Math.abs(Math.sin(a)*w*6)+1)}k.position.multiplyScalar(T);
  cam.setViewOffset(S,S,rn()-.5,rn()-.5,S,S);r.render(sc,cam);gl.readPixels(0,0,S,S,gl.RGBA,gl.UNSIGNED_BYTE,px);for(let j=0;j<px.length;j++)ac[j]+=px[j]}
 cam.clearViewOffset();const cv=document.createElement('canvas');cv.width=cv.height=S;const g=cv.getContext('2d'),im=g.createImageData(S,S);for(let y=0;y<S;y++)for(let x=0;x<S;x++){const a=((S-1-y)*S+x)*4,d=(y*S+x)*4,al=ac[a+3]/N;for(let z=0;z<3;z++)im.data[d+z]=al?Math.min(255,ac[a+z]/N*255/al):0;im.data[d+3]=al}g.putImageData(im,0,0);G.traverse(m=>m.isMesh&&(m.geometry.dispose(),m.material.dispose()));return cv.toDataURL()};
window.pronto=0;const mods=(new URLSearchParams(location.search).get('m')||'hud').split(',');for(const m of mods)await import('./ic_'+m+'.js');window.pronto=1;
