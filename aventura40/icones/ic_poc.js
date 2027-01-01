const {me,g,em,placa,caixa,torno,cil,bola,gemaG,octa,anel,tubo,sim}=K,P=Math.PI;
const G=(o,...a)=>{o.userData.giro=a;return o};
// poção: vidro claro por fora, líquido aceso por dentro; 1 pequena, 2 com aros de ouro, 3 grande com joia e asas
const poc=(c,cc,n)=>{const R=[.78,.86,.92][n-1],o=[],L=(()=>{const m=M.gema(c,.34);m.roughness=.35;m.envMapIntensity=.5;return m})(),V=new THREE.MeshStandardMaterial({color:'#e6f4ff',emissive:'#8fb4d8',emissiveIntensity:.18,metalness:.05,roughness:.08,transparent:true,opacity:.26,flatShading:true,envMapIntensity:2.2,depthWrite:false});
 const k=n===2?[[.001,-.85],[.5,-.85],[.86,-.35],[.8,.1],[.42,.52]]:[[.001,-.82],[.42,-.8],[.76,-.48],[.86,-.05],[.72,.34],[.36,.6]],q=k.map(([x,y])=>[x*R/.86,y]);
 o.push(torno([...q.slice(0,-1).map(([x,y])=>[x*.95,y*.97]),[q.at(-1)[0]*1.2,.5],[.001,.53]],L,10));const v=torno([...q,[.25,.66],[.25,.98],[.36,1.0],[.36,1.12],[.24,1.12]],V,10);v.castShadow=false;
 const luz=M.luz(cc,1);for(const[x,y,z,r]of[[-.25,-.05,.72,.09],[.18,-.35,.74,.07],[.3,.08,.62,.055],[-.05,-.5,.66,.05]])o.push(em(bola(r,luz,1),x*R,y,z*R));
 o.push(em(cil(.2,.17,.42,M.couroC(),8),0,1.2,0));o.push(em(torno([[.27,.06],[.34,.0],[.27,-.06]],n>1?M.ouro():M.couro(),10),0,.72,0),v);
 o.push(em(placa([[-.05,-.3],[.06,-.34],[.1,.2],[0,.34],[-.1,.12]],.03,M.luz('#ffffff',.9),.01),-.5*R,.02,.66*R,0,-.62,.12));
 if(n>1){o.push(em(torno([[R*.98,.07],[R*1.07,0],[R*.98,-.07]],M.ouro(),10),0,n===2?-.35:-.2,0));for(let i=0;i<4;i++){const a=i*P/2+.5;o.push(em(octa(.1,M.ouro()),Math.sin(a)*R*1.06,n===2?-.35:-.2,Math.cos(a)*R*1.06))}}
 if(n===3){o.push(em(gemaG(.2,M.gema('#ffd84a',.7),8),0,-.2,R*1.08,P/2),em(anel(.2,.06,M.ouro(),10),0,-.2,R*1.05),em(torno([[.001,-.02],[.5,-.02],[.62,.1],[.5,.14],[.4,.2]],M.ouro(),10),0,-.98,0),em(octa(.17,M.gema(c,.6)),0,1.52,0),em(torno([[.24,.05],[.3,0],[.24,-.05]],M.ouro(),8),0,1.36,0));}
 return G(g(o),.26,-.3,-.16)};
for(const[i,n]of[[18,1],[19,2],[20,3]])IC['hab2_'+i]=()=>poc('#d80a14','#ff9a80',n);for(const[i,n]of[[21,1],[22,2],[23,3]])IC['hab2_'+i]=()=>poc('#1458f0','#a8e0ff',n);
