const {me,g,em,placa,caixa,torno,cil,bola,gemaG,octa,anel,tubo,circ,estrela,estrela3,pano,sim,esp,mut}=K,P=Math.PI,c=Math.cos,s=Math.sin;
const G=(o,...a)=>{o.userData.giro=a;return o};
// ---------- talentos: estrela de cristal com aro de ouro ----------
IC.hud_talentos=()=>G(g(estrela3(4,1.22,.46,.5,M.gema('#a24bff',.45)),em(estrela3(4,.98,.4,.42,M.ouro()),0,0,.0,0,0,P/4),em(anel(.8,.14,M.ouro(),20),0,0,0),em(gemaG(.36,M.gema('#ffe27a',.7),8,.9),0,0,.38,P/2)),.12,-.3,0);
// ---------- história: livro aberto ----------
IC.hud_historia=()=>{const o=[];for(const l of[-1,1]){const cur=u=>.34*s(Math.min(1,u*1.25)*P*.62)-.1*u;
 o.push(pano((u,v)=>[l*(u*1.25+.02),v*1.7-.85,cur(u)],7,1,M.papel()));
 for(let k=1;k<4;k++)o.push(pano((u,v)=>[l*(u*(1.25+k*.012)+.02),v*1.7-.85,cur(u)-k*.055],7,1,M.papelE()));
 o.push(em(caixa(1.38,1.9,.09,M.azulE(),.03),l*.7,0,-.3,0,l*.06));o.push(em(placa([[0,0],[.34,0],[0,.34]],.13,M.ouro(),.03),l*1.4,l>0?-.96:-.96,-.3,0,l>0?0:0,l>0?P/2:0));o.push(em(placa([[0,0],[.34,0],[0,.34]],.13,M.ouro(),.03),l*1.4,.96,-.3,0,0,l>0?P:-P/2));
 for(let i=0;i<5;i++)o.push(em(caixa(i%3===2?.55:.8,.055,.012,M.couroE(),.004),l*.68-(i%3===2?l*.1:0),.5-i*.25,cur(.55)+.02,0,-l*.1))}
 o.push(pano((u,v)=>[.08+u*.2+.05*s(v*4),.86-v*2.15,.2+.12*s(v*P)+(v>.8?-.1:0)],1,8,M.verm()));return G(g(o),-.55,-.28,.06)};
// ---------- baú ----------
IC.hud_colecao=()=>{const o=[],W=1.7,D=1.1;const t=(h,n)=>{for(let i=0;i<n;i++)o.push(em(caixa(W,h/n-.02,D,i%2?M.mad():M.madE(),.04),0,-.75+h/n*(i+.5),0))};t(.9,3);
 const arco=circ(.56,9,0,P).map(([x,y])=>[x,y]);const tp=new THREE.Group();tp.add(em(placa(arco,W,M.mad(),.05),0,0,0,0,P/2));for(const x of[-.72,0,.72])tp.add(em(placa([...circ(.64,10,0,P),...circ(.5,10,P,0)],.2,M.ouro(),.03),x,0,0,0,P/2));tp.position.set(0,.2,-.55);tp.rotation.x=-.95;const d=new THREE.Group();d.add(tp);tp.children.forEach(m=>m.position.z+=.55);o.push(d);
 for(const x of[-.78,.78])for(const z of[-.5,.5])o.push(em(caixa(.22,1,.2,M.ouro(),.04),x,-.3,z));for(const z of[-.55,.55])o.push(em(caixa(W+.1,.13,.1,M.ouro(),.03),0,.14,z),em(caixa(W+.1,.13,.1,M.ouroE(),.03),0,-.72,z));
 o.push(em(caixa(.42,.46,.14,M.ouro(),.05),0,0,.6),em(octa(.12,M.gema('#4ab8ff',.6)),0,0,.7));
 let q=3;const r=()=>(q=q*16807%2147483647)/2147483647;for(let i=0;i<34;i++){const x=(r()-.5)*1.35,z=(r()-.5)*.8;o.push(em(cil(.17,.17,.05,M.ouro(),9),x,.16+.24*(1-Math.abs(x))*(1-Math.abs(z))+r()*.06,z,(r()-.5)*1.6,0,(r()-.5)*1.6))}
 o.push(em(gemaG(.2,M.gema('#ff3d5a',.5)),-.38,.44,.2,.4,0,.3),em(gemaG(.17,M.gema('#42e08a',.5)),.42,.4,.28,.5,0,-.4));return G(g(o),.42,-.5,0)};
// ---------- troféu ----------
IC.hud_conquistas=()=>{const o=[torno([[.001,-1.1],[.62,-1.1],[.62,-.9],[.46,-.84],[.2,-.7],[.13,-.5],[.2,-.36],[.14,-.3],[.34,-.14],[.66,.15],[.78,.6],[.8,.95],[.68,.95],[.62,.5],[.3,.1],[.001,.05]],M.ouro(),12),em(caixa(1.02,.34,1.02,M.madE(),.06),0,-1.24,0),em(caixa(.5,.17,.06,M.ouro(),.02),0,-1.24,.53)];for(const l of[-1,1])o.push(tubo([[l*.72,.78,0],[l*1.14,.84,0],[l*1.2,.42,0],[l*.9,.1,0],[l*.5,.04,0]],.085,M.ouro(),16,6));
 o.push(em(estrela3(5,.36,.16,.13,M.gema('#ff4a4a',.4)),0,.48,.76,-.12));o.push(em(torno([[.8,.86],[.87,.9],[.87,1.02],[.8,1.06]],M.ouro(),12)));return G(g(o),.26,-.35,0)};
// ---------- estandarte ----------
IC.hud_reputacao=()=>{const o=[],f=sim([[.78,1.05],[.78,-.62],[0,-1.05]]);o.push(em(cil(.07,.07,2.1,M.ouro(),8),0,1.12,0,0,0,P/2));for(const l of[-1,1])o.push(em(octa(.17,M.ouro()),l*1.12,1.12,0));
 const pa=(e,w,m)=>mut(placa(f.map(([x,y])=>[x*w,y*w+(1-w)*.1]),e,m,.04),(x,y,z)=>[x,y,z+.1*s(x*3.6+.6)]);o.push(pa(.1,1,M.ouro()),pa(.16,.88,M.azul()));
 // louros e coroa
 for(const l of[-1,1])for(let i=0;i<6;i++){const a=-P/2+l*(.35+i*.4),x=c(a)*.46,y=s(a)*.46-.02;o.push(em(placa([[0,-.16],[.085,0],[0,.17],[-.085,0]],.08,M.ouro(),.02),x,y,.2,0,0,a+(l>0?.35:P-.35)))}
 o.push(em(estrela3(5,.27,.12,.12,M.branco()),0,-.02,.2));return G(g(o),.1,-.38,0)};
// ---------- pergaminho com selo ----------
IC.hud_missoes=()=>{const o=[];o.push(pano((u,v)=>[u*1.5-.75,.78-v*1.56,.1*s(v*P)],2,8,M.papel()));for(const[y,l]of[[.86,1],[-.86,-1]]){o.push(em(cil(.2,.2,1.56,M.papel(),11),0,y,.06,0,0,P/2),em(cil(.13,.13,1.95,M.mad(),9),0,y,.06,0,0,P/2));for(const k of[-1,1])o.push(em(bola(.17,M.ouro(),1),k*1.03,y,.06))}
 for(let i=0;i<4;i++)o.push(em(caixa(i===3?.5:1,.07,.02,M.couroE(),.005),i===3?-.25:0,.46-i*.2,.12));o.push(em(torno([[.001,.07],[.24,.07],[.3,0],[.24,-.07]],M.verm(),10),.36,-.42,.16,P/2),em(estrela3(4,.17,.07,.06,M.ouro()),.36,-.42,.24));for(const k of[-.1,.12])o.push(em(placa([[-.08,0],[.08,0],[.08,-.42],[0,-.34],[-.08,-.42]],.04,M.vermE(),.01),.36+k,-.5,.1,0,0,k*2));return G(g(o),-.12,-.34,-.2)};
// ---------- portal ----------
IC.hud_dungeons=()=>{const o=[],N=9;for(let i=0;i<N;i++){const a=P*(i+.5)/N,R=.86;o.push(em(caixa(.34,.36,.46,i%2?M.pedra():M.pedraE(),.06),c(a)*R,s(a)*R+.15,0,0,0,a-P/2))}for(const l of[-1,1])for(let i=0;i<3;i++)o.push(em(caixa(.4+(i%2)*.05,.37,.48,i%2?M.pedraE():M.pedra(),.06),l*.87,-.04-i*.39,0));o.push(em(caixa(2.5,.2,.95,M.pedraE(),.05),0,-1.12,.1),em(caixa(2.1,.14,.75,M.pedra(),.05),0,-.96,.06));
 o.push(em(placa([...circ(.72,12,0,P,0,.15),[-.72,-.95],[.72,-.95]],.06,M.luz('#4a1a9c',.8),.01),0,0,-.05));for(let k=0;k<3;k++)for(let i=0;i<9;i++){const t=i/9,a=k*P*2/3+t*3.4,r=.62*(1-t)+.05;o.push(em(caixa(.24*(1-t)+.06,.1*(1-t)+.03,.03,M.luz(t<.4?'#9a3cff':'#e0a0ff',1),.01),c(a)*r,s(a)*r*1.12-.08,.03+t*.04,0,0,a+P/2+.5))}
 o.push(em(gemaG(.2,M.gema('#c060ff',.9)),0,1.12,.28,P/2));return G(g(o),.16,-.42,0)};
// ---------- mapa ----------
IC.hud_mapa=()=>{const o=[],z=u=>{const t=u*3,i=Math.floor(Math.min(t,2.999)),f=t-i;return(i%2?1-f:f)*.3};
 const fo=(x0,x1,y0,y1,m,dz=0,n=12)=>pano((u,v)=>{const U=x0+(x1-x0)*u;return[(U-.5)*2.3,(y0+(y1-y0)*v-.5)*1.6,z(U)+dz]},n,3,m);o.push(fo(0,1,0,1,M.papel()),fo(.03,.97,.04,.96,mat2('#8fc25a'),.02),fo(.03,.34,.04,.38,mat2('#3f9fe0'),.035));
 function mat2(k){const m=M.papel();m.color.set(k);return m}
 for(const[x,y,h]of[[.62,.72,.3],[.72,.66,.38],[.54,.62,.22]])o.push(em(cil(0,h*.55,h,M.pedra(),5),(x-.5)*2.3,(y-.5)*1.6,z(x)+h/2,P/2));for(const[x,y]of[[.16,.7],[.24,.78],[.13,.82],[.84,.24],[.9,.32]])o.push(em(cil(0,.11,.3,M.verde(),6),(x-.5)*2.3,(y-.5)*1.6,z(x)+.15,P/2));
 for(let i=0;i<7;i++){const x=.26+i*.065,y=.42-.1*s(i*.8);o.push(em(caixa(.09,.05,.03,M.verm(),.01),(x-.5)*2.3,(y-.5)*1.6,z(x)+.04,0,0,-.3*c(i*.8)))}
 const pin=g(em(torno([[.001,0],[.13,.3],[.3,.62],[.33,.82],[.22,1.04],[.001,1.12]],M.verm(),10)),em(bola(.15,M.branco(),1),0,.8,.24));o.push(em(pin,.45,-.06,z(.7)+.05,P/2-.75));return G(g(o),-.62,-.2,.12)};
// ---------- mochila ----------
IC.hud_bolsa=()=>{const o=[],corpo=(w,h,d,m)=>mut(caixa(w,h,d,m,.16),(x,y,z)=>[x*(1+.1*c(y*1.4)),y,z*(1+.18*c(y*1.5+.5))]);o.push(em(corpo(1.5,1.6,.95,M.couro()),0,-.15,0));
 o.push(em(mut(placa([...sim([[.8,.5],[.72,-.38],[.38,-.56]])],.16,M.couroC(),.05),(x,y,z)=>[x,y,z-.16*x*x]),0,.28,.62,-.06),em(caixa(1.56,.24,1.0,M.couroC(),.1),0,.68,.05));
 for(const l of[-1,1]){o.push(em(caixa(.18,1.0,.08,M.couroE(),.03),l*.4,.12,.74,-.05),em(caixa(.28,.26,.1,M.ouro(),.04),l*.4,-.28,.8),em(caixa(.4,.62,.5,M.couroE(),.1),l*.92,-.42,.05),em(caixa(.42,.16,.54,M.couroC(),.05),l*.92,-.12,.06))}
 o.push(em(caixa(.84,.5,.22,M.couroE(),.08),0,-.62,.58),em(octa(.13,M.gema('#5ac0ff',.6)),0,-.56,.74));
 o.push(em(cil(.27,.27,1.62,M.azul(),10),0,1.02,0,0,0,P/2));for(const l of[-1,1])o.push(em(cil(.3,.3,.13,M.couroE(),10),l*.42,1.02,0,0,0,P/2),em(cil(.17,.17,.04,M.azulE(),10),l*.82,1.02,0,0,0,P/2));o.push(em(anel(.2,.06,M.couroE(),10,P,5),0,1.26,-.1));return G(g(o),.24,-.46,0)};
// ---------- grimório ----------
IC.hud_menu=()=>{const o=[];o.push(em(caixa(1.5,1.9,.42,M.papel(),.02),.04,0,0));for(let i=0;i<4;i++)o.push(em(caixa(1.52,1.92,.018,M.papelE(),.004),.04,0,-.14+i*.09));for(const z of[-.27,.27])o.push(em(caixa(1.68,2.1,.13,M.azul(),.05),0,0,z));o.push(em(caixa(.2,2.1,.62,M.azulE(),.08),-.82,0,0));for(const y of[-.62,0,.62])o.push(em(caixa(.26,.16,.7,M.ouro(),.04),-.82,y,0));
 for(const x of[-1,1])for(const y of[-1,1])o.push(em(placa([[0,0],[.44,0],[.3,.16],[.16,.3],[0,.44]],.12,M.ouro(),.03),x*.86,y*1.07,.32,0,x>0?P:0,y>0?(x>0?P:-P/2):(x>0?P/2*0:0)));
 // cantos refeitos por espelho
 o.splice(-4);for(const x of[-1,1])for(const y of[-1,1])o.push(em(placa([[0,0],[-.46*x,0],[-.3*x,-.17*y],[-.17*x,-.3*y],[0,-.46*y]].slice()[(x*y>0?'slice':'reverse')](),.13,M.ouro(),.03),x*.86,y*1.07,.33));
 o.push(em(anel(.42,.085,M.ouro(),16),0,0,.36),em(estrela3(4,.66,.18,.14,M.ouro()),0,0,.35),em(gemaG(.27,M.gema('#57d0ff',.75),8),0,0,.45,P/2));o.push(em(caixa(.34,.3,.72,M.ouro(),.06),.84,0,0));return G(g(o),.16,.5,-.06)};
// ---------- bota com asa ----------
IC.hud_correr=()=>{const o=[];const perf=[[-.42,1],[.36,1],[.36,.1],[.5,-.16],[1.02,-.36],[1.12,-.62],[1.08,-.72],[-.46,-.72],[-.48,-.4],[-.36,.1]];o.push(mut(placa(perf,.72,M.couro(),.14,[],3),(x,y,z)=>[x,y,z*(1-.16*Math.max(0,x))]));o.push(em(placa([[-.54,-.7],[1.16,-.7],[1.14,-.88],[.2,-.88],[.14,-.96],[-.54,-.96]],.8,M.couroE(),.05)));
 o.push(em(mut(caixa(1,.34,.86,M.couroC(),.09),(x,y,z)=>[x,y+.06*x,z]),-.03,.96,0));for(const[x,y,r,w]of[[0,.42,.08,.92],[.12,-.06,.5,.98]])o.push(em(caixa(w,.15,.8,M.ouroE(),.05),x,y,0,0,0,-r*.6));o.push(em(caixa(.24,.24,.12,M.ouro(),.05),.02,.42,.42),em(placa([[.66,-.3],[1.1,-.46],[1.14,-.7],[.6,-.7]],.7,M.ouro(),.07),0,0,0));
 const pena=(l,w,a,x,y,z,m)=>em(mut(placa([[0,-.05],[l*.35,w*.55],[l*.8,w*.5],[l,0],[l*.7,-w*.3],[l*.3,-w*.35]],.07,m,.02),(X,Y,Z)=>[X,Y+X*X*.1,Z]),x,y,z,0,-.35,a);
 for(let i=0;i<5;i++)o.push(pena(1.45-i*.2,.34,P-.95+i*.27,-.2,.02+.0*i,.48-i*.02,i%2?M.branco():mat('#dfe8ff')));function mat(k){const m=M.branco();m.color.set(k);return m}for(let i=0;i<4;i++)o.push(pena(.78-i*.1,.26,P-.9+i*.32,-.18,.02,.57,M.branco()));o.push(em(gemaG(.16,M.gema('#ffd24a',.7)),-.2,.02,.66,P/2));return G(g(o),.12,-.22,.05)};
// ---------- cabeça de cavalo ----------
IC.hud_montar=()=>{const o=[];const perf=[[-.9,-1.15],[-.62,-.4],[-.58,.2],[-.36,.72],[-.2,1.14],[.02,.86],[.24,.76],[.55,.36],[.98,-.06],[1.06,-.3],[.94,-.46],[.66,-.46],[.38,-.24],[.16,-.16],[.06,-.42],[.16,-.8],[.34,-1.15]];
 o.push(mut(placa(perf,.72,M.couro(),.16,[],3),(x,y,z)=>[x,y,z*(x>.3?1-.42*(x-.3)/.7:1)*(y<-.5?1.12:1)]));o.push(em(placa([[-.1,0],[.1,0],[.03,.42]],.1,M.couro(),.03),-.14,.86,.2,.1,0,.1));
 for(let i=0;i<8;i++){const t=i/7,x=-.2-.62*t**.7,y=.98-2*t;o.push(em(placa([[.14,.2],[.12,-.16],[-.3,-.34],[-.2,.02]],.34,i%2?M.preto():mat('#3a2340'),.07),x,y,0,0,0,.25-t*.3))}function mat(k){const m=M.preto();m.color.set(k);return m}
 o.push(em(placa([[.02,.02],[.2,-.02],[.13,-.42],[0,-.26]],.2,M.preto(),.05),.12,.86,0,0,0,.35));o.push(em(bola(.085,M.preto(),1),.26,.36,.33),em(bola(.03,M.luz('#ffffff',1),1),.29,.4,.4),em(bola(.06,M.preto(),1),.93,-.16,.22,0,0,0,[1,.7,.5]));
 const fita=(a,b,w=.1,m=M.verm())=>{const d=Math.hypot(b[0]-a[0],b[1]-a[1]);return em(caixa(d+.06,w,.84,m,.03),(a[0]+b[0])/2,(a[1]+b[1])/2,0,0,0,Math.atan2(b[1]-a[1],b[0]-a[0]))};o.push(em(fita([.58,.34],[.5,-.38]),0,0,0,0,0,0,[1,1,.86]));o.splice(-1);const nar=fita([.62,.3],[.56,-.4]);nar.scale.z=.88;o.push(nar,fita([-.16,.82],[.12,-.2]),(()=>{const f=fita([.02,.3],[.6,.0],.09);return f})());for(const[x,y]of[[.59,-.02],[.0,.28]])o.push(em(anel(.1,.045,M.ouro(),10),x,y,.42));
 o.push(tubo([[.59,-.06,.42],[.45,-.6,.52],[.05,-.9,.5],[-.5,-.72,.44]],.05,M.verm(),14,6));return G(g(o),.08,-.38,0)};
// ---------- brasões ----------
const escudo=(C1,C2,em_)=>{const f=sim([[0,1.12],[.5,1.0],[.95,1.08],[.98,.2],[.72,-.52],[0,-1.2]].slice(1)),F=[[0,1.1],...f.slice(0,f.length/2),[0,-1.2],...f.slice(f.length/2)].filter((p,i,a)=>!(p[0]===0&&i&&a.findIndex(q=>q[0]===p[0]&&q[1]===p[1])<i));const cv=o=>mut(o,(x,y,z)=>[x,y,z-.2*x*x]);const e=(k,z,d,m)=>em(cv(placa(F.map(([x,y])=>[x*k,y*k]),d,m,.05)),0,0,z);const o=[e(1,0,.24,M.ouro()),e(.85,.07,.24,C1)];
 o.push(em(cv(placa([[0,.93],[0,-1.0],[.6,-.43],[.82,.17],[.8,.91],[.43,.84]].map(([x,y])=>[x*.99,y*.99]),.05,C2,.015)),0,0,.2));for(const[x,y]of[[-.84,.86],[.84,.86],[0,-.98]])o.push(em(bola(.1,M.ouro(),1),x,y,.1-.2*x*x+.06));o.push(em(em_,0,0,.24));return G(g(o),.08,-.36,0)};
IC.brasao_humano=()=>{const l=sim([[0,.72],[.19,.36],[.13,.02],[.2,-.02]]),O=M.ouro;const pet=placa([[0,.78],[.2,.44],[.14,.1],[.1,-.1],[-.1,-.1],[-.14,.1],[-.2,.44]],.16,O(),.05),lat=x=>placa([[.1,-.1],[.14,.14],[.3,.36],[.52,.32],[.58,.1],[.44,-.02],[.42,.12],[.32,.1],[.26,-.1]].map(([a,b])=>[a*x,b])[x>0?'slice':'reverse'](),.15,O(),.045);return escudo(M.azul(),M.azulE(),g(pet,lat(1),lat(-1),em(caixa(.66,.14,.2,O(),.04),0,-.16,.02),placa([[0,-.66],[.17,-.42],[.1,-.2],[-.1,-.2],[-.17,-.42]],.15,O(),.045)))};
IC.brasao_gor=()=>{const mac=l=>{const o=g(em(caixa(.13,1.5,.14,M.madE(),.04)),em(placa([[.04,.24],[.3,.34],[.5,.2],[.58,-.06],[.5,-.3],[.3,-.24],[.04,-.14]].map(([x,y])=>[x,y]),.14,M.prata(),.05),0,.42,0),em(placa([[-.04,.14],[-.28,.02],[-.04,-.1]],.12,M.ferro(),.03),0,.42,0),em(bola(.1,M.ouro(),1),0,-.74,0));o.rotation.z=l*.72;if(l>0)o.rotation.y=P;return o};const a=mac(0),b=mac(0),A=g(a),B=g(b);a.rotation.z=-.68;b.rotation.z=-.68;B.scale.x=-1;B.position.z=.1;return escudo(M.verm(),M.vermE(),g(A,B,em(gemaG(.17,M.gema('#ffb03a',.6)),0,-.02,.3,P/2)))};
IC.brasao_lua=()=>{const A=circ(.56,16,.75,P*2-.75),B=circ(.47,14,P*2-.98,.98,.27,0);return escudo(M.roxo(),M.roxoE(),g(em(placa([...A,...B],.17,M.prata(),.05),-.04,-.04,0),em(estrela3(4,.34,.1,.13,M.gema('#d8f0ff',.5)),.24,.06,.06)))};
IC.brasao_sol=()=>{const o=[em(torno([[.001,.12],[.2,.1],[.32,0],[.001,0]],M.ouro(),12),0,0,0,P/2)];for(let i=0;i<12;i++){const a=i*P/6,L=i%2?.56:.72;o.push(em(placa([[.34,-.1],[L,0],[.34,.1]],.13,i%2?M.ouroE():M.ouro(),.035),0,0,0,0,0,a))}o.push(em(gemaG(.15,M.gema('#ff8a2a',.7)),0,0,.15,P/2));const e=escudo(M.verm(),M.vermE(),g(o));return e};
// ---------- cadeado, seta ----------
IC.cadeado=()=>G(g(em(caixa(1.5,1.2,.6,M.ouro(),.14),0,-.35,0),em(caixa(1.2,.9,.64,M.ouroE(),.08),0,-.35,0),em(torno([[.001,.1],[.27,.1],[.33,0]],M.ouro(),12),0,-.25,.32,P/2),em(placa([...circ(.12,10,-.9,P+.9),[-.1,-.34],[.1,-.34]],.05,M.preto(),.01),0,-.22,.44),tubo([[-.48,.1,0],[-.48,.6,0],[-.34,.95,0],[0,1.1,0],[.34,.95,0],[.48,.6,0],[.48,.1,0]],.13,M.prata(),22,8)),.14,-.4,0);
IC.seta=()=>G(g(placa([[-1.1,0],[-.1,.95],[-.1,.42],[1,.42],[1,-.42],[-.1,-.42],[-.1,-.95]],.5,M.ouro(),.14),em(placa([[-.78,0],[-.22,.52],[-.22,.2],[.8,.2],[.8,-.2],[-.22,-.2],[-.22,-.52]],.1,M.ouroE(),.03),0,0,.25)),.2,.35,0);
// ---------- moedas ----------
const moeda=(a,b,e)=>G(g(em(torno([[.001,.1],[.78,.1],[.82,.16],[.98,.16],[1.05,.06],[1.05,-.06],[.98,-.16],[.82,-.16],[.78,-.1],[.001,-.1]],a(),20),0,0,0,P/2),em(torno([[.001,.12],[.76,.12],[.76,.08]],b(),20),0,0,0,P/2),em(e,0,0,.15)),.1,-.45,0);
IC.moeda_ouro=()=>moeda(M.ouro,M.ouroE,g(placa([[-.5,-.34],[-.58,.34],[-.27,.06],[0,.5],[.27,.06],[.58,.34],[.5,-.34]],.14,M.ouro(),.04),em(caixa(1.04,.15,.16,M.ouro(),.04),0,-.44,0)));
IC.moeda_prata=()=>moeda(M.prata,M.ferro,placa([...circ(.54,14,.8,P*2-.8),...circ(.44,12,P*2-1,1,.28,0)],.14,M.prata(),.04));
IC.moeda_cobre=()=>moeda(M.cobre,()=>{const m=M.cobre();m.color.set('#7a3514');return m},(()=>{const C=()=>{const m=M.cobre();m.color.set('#ffb478');return m};return g(em(g(em(caixa(.24,1.05,.16,C(),.05),0,-.06,0),em(caixa(.86,.46,.24,C(),.08),0,.36,0)),0,0,0,0,0,-.6))})());
// ---------- engrenagem, grupo, lixo ----------
IC.i_engr=()=>{const p=[];for(let i=0;i<8;i++){const a=i*P/4;for(const[d,r]of[[-.3,.8],[-.19,1.12],[.19,1.12],[.3,.8]])p.push([c(a+d*(r>1?.8:1))*r,s(a+d*(r>1?.8:1))*r])}return G(g(placa(p,.44,M.ouro(),.09,[circ(.36,14)]),em(anel(.56,.07,M.ouroE(),18),0,0,.2)),.18,-.4,.1)};
const busto=(C,x,z,k)=>em(g(em(torno([[.001,.0],[.72,.0],[.68,.34],[.42,.62],[.2,.72],[.001,.74]],C(),9),0,-1,0,0,0,0,[1,1,.7]),em(torno([[.001,1.0],[.3,.9],[.43,.62],[.42,.2],[.32,.02],[.001,0]].reverse(),M.prata(),9),0,-.28,0),em(caixa(.1,.62,.1,M.ouro(),.03),0,.1,.42,-.15),em(caixa(.56,.11,.08,M.preto(),.02),0,.2,.4),em(placa([[-.3,0],[.3,0],[.16,.34],[-.28,.3]],.1,C(),.03),-.05,.72,0,0,P/2)),x,0,z,0,0,0,k);
IC.i_grupo=()=>G(g(busto(M.verm,-.72,-.5,.86),busto(M.roxo,.72,-.5,.86),busto(M.azul,0,.2,1)),.12,0,0);
IC.lixo=()=>{const o=[torno([[.001,-1],[.6,-1],[.8,.55],[.001,.55]],M.prata(),12)];for(let i=0;i<12;i++){const a=(i+.5)*P/6;if(i%2)o.push(em(caixa(.1,1.2,.06,M.ferro(),.02),s(a)*.7,-.22,c(a)*.7,0,a,0))}o.push(em(torno([[.001,.3],[.3,.26],[.86,.08],[.92,0],[.92,-.12],[.001,-.12]],M.prata(),12),.04,.72,0,0,0,-.1),em(anel(.2,.06,M.ouro(),10,P,5),.06,1.0,0,0,0,-.1));return G(g(o),.3,-.3,0)};
