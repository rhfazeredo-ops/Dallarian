// Raids: andares, alas que continuam vencidas na mesma entrada, porta que só abre com os lacaios caídos e a luta final do Vharen em três fases.
// Dados em base.js: B.mapa[m].sl (uma linha por sala: a = ala, m = monstros, n = quantos, ch = chefe), .sobe (porta para o próximo andar) e .raiz (andar de cima aponta para a raid dona).
Object.assign(NOMES_FALA,{vh:'Vharen',elin:'Elin',tor:'Tor',clara:'Clara'});
const morto_=k=>!!(S.dgr&&S.dgr.mt&&S.dgr.mt[k]),slDe=()=>(B.mapa[id]||{}).sl;
let RDA=null;   // estado do andar atual
function raidPovoa(n,D_,R,us,np,mb){RDA={n,ini:0,ala:-1,res:{},lem:[],f:0,cura:1};const d=B.dg[dgR(n)],sl=D_.sl;if(n==='dg_topo')fecha_(1200,384,110,84);if(n==='dg_semaurora')fecha_(1730,176,250,40);   // ninguém some atrás do trono nem da porta
 if(S.dgr&&!S.dgr.mt)S.dgr.mt={};
 M.salas.forEach(([x,y,w,h],i)=>{const s=sl[i]||{n:0,m:[]},dono=s.a&&sl.find(z=>z.a===s.a&&z.ch);if(s.ch)us.push([x,y]);
  if(!(dono&&morto_(dono.ch)))for(let k=0;k<s.n;k++){const p=vaga(x+(R()-.5)*w*1.35,y+(R()-.5)*h*1.2,20,us,64);us.push(p);mb.push({k:s.m[k%s.m.length],ox:p[0],oy:p[1],nv:d.nv[1],rd:1})}
  if(s.ch&&!morto_(s.ch)){const p=vaga(x,y-(n==='dg_topo'?150:16),26,[],0);mb.push({k:s.ch,ox:p[0],oy:p[1],nv:d.nv[1],rd:1,...(s.ch===d.ch?{fim:1}:{})})}});
 if(n==='dg_topo'){const[x,y]=M.salas[3],p=vaga(x,y-150,26,[],0);if(!morto_('dgb_homem')){if(!mb.some(m=>m.k==='dgb_vharen'))mb.push({k:'dgb_vharen',ox:p[0],oy:p[1],nv:d.nv[1],rd:1});for(const k of['dgb_coroa','dgb_homem'])mb.push({k,ox:p[0],oy:p[1]+(k==='dgb_coroa'?70:0),nv:d.nv[1],rd:1,...(k==='dgb_homem'?{fim:1}:{})})}
  RDA.f=S.dgr&&S.dgr.fv||1;RDA.c=[x,y];if(morto_('dgb_elyra')){const q=vaga(x-150,y+330,16,[],0);np.push({k:'mgn_elyra',x:q[0],y:q[1],r:0});RDA.ely=1}}}
const raidDif=()=>{if(DGH)for(const m of MB){m.mhp=Math.round(m.mhp*DIFV);m.hp=m.mhp;m.dm*=DIFD}};
// um lacaio ou uma fase caiu
function raidMorte(m){if(!slDe()||!S.dgr)return;const mt=S.dgr.mt=S.dgr.mt||{};mt[m.k]=1;salva();const sb=B.mapa[id].sobe;if(sb&&sb.pr.includes(m.k)){const n=sb.pr.filter(morto_).length;setTimeout(()=>{diz(n===sb.pr.length?'As '+n+' luas acenderam. A porta do fundo abriu!':'Uma lua acendeu na porta do fundo ('+n+' de '+sb.pr.length+')','#bfe6ff');[523,784].forEach((f,i)=>setTimeout(()=>som(f,.4,.1,'sine',1),i*160))},1500)}
 {const so=B.mapa[id].sono;if(so&&so.includes(m.k)){const n=so.filter(morto_).length;setTimeout(()=>diz('Guardiões vencidos: '+n+' de '+so.length,'#ffd98a'),1500)}}if(m.k==='dgb_elyra')elyraVolta(m);if(m.k==='dgb_coroa'){S.dgr.mt.dgb_coroa=0;setTimeout(()=>faseHomem(m),900)}if(m.k==='dgb_homem')setTimeout(fimVharen,1500)}
// pausa a briga para uma conversa
const calma=()=>{chLimpa();TI=[];MB=MB.filter(m=>!m.cria);for(const m of MB)if(m.hp>0){m.st='reza';m.H=null;m.zs=null;m.sal=0;m.t=0;m.fl=0}P.inv=60},segue=()=>{for(const m of MB)if(m.st==='reza'&&!m.imune){m.st='caca';m.pz=2;m.cd=1}P.inv=1.6},cenaR=(L,f)=>{calma();cena(L,()=>{segue();f&&f()})};
async function elyraVolta(m){const sp=await folha('elyra');await new Promise(r=>setTimeout(r,1300));if(id!=='dg_semaurora'||P.fan)return;for(const o of MB)if(o.hp>0&&/mg_(leito|irmagelo)/.test(o.k)&&dist(o,m)<480){for(let i=0;i<14;i++)pt(o.x,o.y,18,i%2?'#dff2ff':'#ffe9a0',80);o.hp=0;o.t=9}
 NP.push({k:'mgn_elyra',x:m.x,y:m.y,ox:m.x,oy:m.y,r:0,d:0,t:0,w:9,olha:0,sp});for(let i=0;i<40;i++)pt(m.x+rnd(-24,24),m.y,rnd(0,60),i%2?'#ffe9a0':'#dff2ff',70);efx('anel',m.x,m.y,14,1);
 cena([['','O gelo racha e cai no chão. Debaixo dele tem uma mulher cansada, de pé, respirando.'],['mgn_elyra','Quantos... quantos pacientes eu deixei esperando?'],['H','Nenhum. Você ficou com eles mil anos.'],['mgn_elyra','A Seraphine. A minha irmã era pequena. Ela deve estar com medo.'],['H','Ela está lá fora. E não é mais pequena.'],['mgn_elyra','Então eu ajudo você a subir. Ninguém sobe aquela escada sem alguém para cuidar das feridas.']],()=>{P.hp=vmax();P.mp=mmax();hud();diz('Elyra curou você e vai ajudar no topo','#ffe9a0')})}
// ---------- Vharen ----------
const vivoR=k=>MB.find(m=>m.k===k&&m.hp>0);
function entraMob(k,x,y){const m=RDA.res[k];if(!m)return;m.hp=m.mhp;m.x=x;m.y=y;m.t=0;m.mo=0;m.imune=0;m.H=null;m.st='caca';m.pz=2.4;m.cd=1.2;if(!MB.includes(m))MB.push(m);return m}
const RFX={dgb_vharen(m){if(m.hp<=0){m.hp=1;if(RDA&&!RDA.tr){RDA.tr=1;m.imune=1;setTimeout(()=>faseCoroa(m),500)}}},
 dgb_homem(m){if(!RDA)return;const piso=m.mhp*[.75,.5,.25,0][RDA.lem.filter(l=>l.on).length];if(m.hp<piso){m.hp=Math.ceil(piso);if((RDA.av||0)<gt){RDA.av=gt+3;num(m.x,m.y-150,'Ele não sente mais nada','#bfe6ff');diz('Força não basta. Leve uma lembrança até ele!','#bfe6ff')}}}};
function faseCoroa(v){if(!RDA||id!=='dg_topo'||P.fan){if(RDA)RDA.tr=0;return}RDA.f=2;S.dgr.fv=2;salva();tr=10;sfx('b_gelo',{x:v.x,y:v.y,v:1});v.st='reza';v.imune=1;v.hp=v.mhp;
 cenaR([['','O rei apoia a espada no chão e não consegue mais levantar.'],['vh','Chega. Eu estou cansado. Alguém... tira isto de mim.'],['','A coroa responde antes de você. Dezessete espadas se soltam da cabeça dele e começam a girar.'],['mg_v','Ele pediu descanso. Eu não.']],()=>{if(id!=='dg_topo')return;v.imune=1;v.st='reza';entraMob('dgb_coroa',v.x,v.y+70);RDA.cura=1;RDA.tr=0;diz('Fase 2: a Coroa. Fique no vão da espada que falta!','#c9b8ff')})}
function faseHomem(c){if(!RDA||id!=='dg_topo'||P.fan)return;const v=vivoR('dgb_vharen')||RDA.res.dgb_vharen,x=v?v.x:c.x,y=v?v.y:c.y;RDA.f=3;S.dgr.fv=3;salva();
 const go=()=>{if(id!=='dg_topo')return;MB=MB.filter(m=>m.k!=='dgb_vharen'&&m.k!=='dgb_coroa');entraMob('dgb_homem',x,y);poeLem();RDA.cura=1;diz('Fase 3: o Homem. Faça ele lembrar!','#ffe9a0')};
 cenaR([['','As espadas caem todas de uma vez. O barulho demora a acabar.'],['','Embaixo da coroa tinha um homem velho, de cabelo branco, que não levanta os olhos.'],['vh','Não chega perto. Se eu dormir, eles somem. Se eu parar de contar o dia para eles, eles somem.'],['H','(Bater não vai adiantar. Ele deixou três coisas no chão, em volta do trono.)']],go)}
const LEMBR=[['gl_meiaalianca','Aliança',[['','Você ergue a metade da aliança. A outra metade está no dedo dele.'],['vh','Isaldra...'],['H','Ela esperou mil anos para dançar com você.'],['vh','Eu piso no pé dela. Eu sempre piso no pé dela.']]],
 ['gl_penabranca','Cantiga',[['','Lá embaixo, no Trono Branco, uma voz fininha começa a cantar. Depois outra. Depois duzentas.'],['vh','A rima do meio não presta.'],['H','Foi você que escreveu.'],['vh','Eles dormiam antes de chegar nela.']]],
 ['gl_cavalinho','Cavalinho',[['','Você põe na mão dele o cavalinho de madeira, com um laço azul amarrado no pescoço.'],['tor','Pai, está nevando?'],['vh','Está, filho. Mas já vai parar.'],['elin','Então vem dormir. Você está atrasado.']]]];
function poeLem(){const[x,y]=RDA.c;RDA.lem=[[-330,-10],[0,250],[330,-10]].map(([a,b],i)=>{const p=vaga(x+a,y+b,16,[],0);return{x:p[0],y:p[1],i,on:0,im:lemIm(i)}})}
const lemIm=i=>{const im=new Image(),n=B.ic[LEMBR[i][0]]||B.ic.gl_espelho;im.src='../img/'+n[0]+'.png'+vq;im.n=n;return im};
function lembra(l){if(l.on||!vivoR('dgb_homem'))return;l.on=1;for(let i=0;i<30;i++)pt(l.x,l.y,20,i%2?'#ffe9a0':'#bfe6ff',90);[392,523,659].forEach((f,i)=>setTimeout(()=>som(f,.5,.09,'sine',1),i*170));cenaR(LEMBR[l.i][2],()=>{const m=vivoR('dgb_homem');if(m){m.st='reza';m.som_=gt+3.2}const n=RDA.lem.filter(q=>q.on).length;diz(n<3?'Ele lembrou ('+n+' de 3). Agora ele sente!':'Ele lembrou de tudo. Deixe ele descansar.','#ffe9a0')})}
function fimVharen(){if(RDA)RDA.fd=1;const dep=RDA&&RDA.dep;if(id!=='dg_topo'||P.fan)dep&&dep();if(id!=='dg_topo'||P.fan)return;TI=[];chLimpa();cena([['vh','Posso... posso dormir agora?'],['H','Pode.'],['vh','Você apaga a luz quando sair?'],['','A luz não apaga. Ela muda de cor. Por cima do trono, a aurora se solta da espada quebrada e sobe, verde e roxa, até encher o céu.'],['vh','Ah. Olha só. (...) Boa noite.'],['','Pela primeira vez em mil anos, alguém responde.']],()=>{dep&&setTimeout(dep,900);RDA&&(RDA.au=.01);diz('Vharen descansou. O baú apareceu no meio do círculo.','#ffd23a')})}
// recomeça a fase em que parou quando o herói cai
function refaz(){if(id!=='dg_topo'||RDA.fd||morto_('dgb_homem'))return;chLimpa();TI=[];const[ox,oy]=[RDA.res.dgb_vharen.ox,RDA.res.dgb_vharen.oy];MB=MB.filter(m=>!['dgb_vharen','dgb_coroa','dgb_homem'].includes(m.k)&&!m.cria);RDA.tr=0;RDA.cura=1;RDA.lem=[];
 if(RDA.f<3){const v=entraMob('dgb_vharen',ox,oy);v.st=RDA.f===2?'reza':'para';v.imune=RDA.f===2?1:0}if(RDA.f===2){const c=entraMob('dgb_coroa',ox,oy+70);c.st='para'}if(RDA.f===3){const h=entraMob('dgb_homem',ox,oy);h.st='para';poeLem()}}
function raidUpd(dt){P.conf=Math.max(0,(P.conf||0)-dt);if(!RDA||RDA.n!==id||!slDe())return;
 if(!RDA.ini){RDA.ini=1;if(id==='dg_topo'&&!morto_('dgb_homem')){for(const m of MB)if(['dgb_vharen','dgb_coroa','dgb_homem'].includes(m.k))RDA.res[m.k]=m;refaz()}}
 const s=M.salas.findIndex(([x,y,w,h])=>Math.abs(P.x-x)<w*1.05&&Math.abs(P.y-y)<h*1.05);if(s>=0){const a=slDe()[s].a||0;if(a!==RDA.ala){RDA.ala=a;const t=((B.mapa[id].alas)||[])[a];if(t)diz(t,'#e8dcff')}}
 for(const m of MB)if(m.som_&&m.som_<gt){m.som_=0;if(m.st==='reza'){m.st='caca';m.pz=1.5}}
 const so=B.mapa[id].sono;if(so&&!RDA.ac){const z=MB.find(m=>m.fim&&m.hp>0);if(z){if(so.every(morto_)){RDA.ac=1;z.imune=0;z.st='para';diz('O escudo caiu. '+z.B.n.split(',')[0]+' acordou!','#ff9a5a');sfx('ronco',{x:z.x,y:z.y,v:1});tr=9}else{z.imune=1;z.st='reza';if(dist(z,P)<230&&(RDA.av||0)<gt){RDA.av=gt+9;diz(z.B.n.split(',')[0]+' dorme protegida. Faltam '+so.filter(k=>!morto_(k)).length+' guardiões','#ffb070')}}}}
 if(id!=='dg_topo'){return}if(P.fan){RDA.caiu=1;return}if(RDA.caiu){RDA.caiu=0;refaz()}
 if(RDA.au)RDA.au=Math.min(1,RDA.au+dt*.4);
 if(RDA.ely&&RDA.cura&&P.st!=='cai'&&P.hp<vmax()*.35&&['dgb_vharen','dgb_coroa','dgb_homem'].some(k=>{const m=vivoR(k);return m&&m.st!=='para'})){RDA.cura=0;const h=Math.round(vmax()*.5);P.hp=Math.min(vmax(),P.hp+h);hud();num(P.x,P.y-80,'+'+h,'#8ef0a0');diz('Elyra: "Respira. Eu estou vendo você."','#ffe9a0');efx('anel',P.x,P.y,14,1);for(let i=0;i<30;i++)pt(P.x+rnd(-18,18),P.y,rnd(0,60),i%2?'#ffe9a0':'#8ef0a0',50)}}
// ---------- botão e seta ----------
const portaR=()=>{const b=(B.mapa[id]||{}).sobe;if(!b)return null;const s=M.salas[b.s];return{x:s[0],y:s[1]+(b.dy||0),b}};
function raidPerto(op){if(!RDA||RDA.n!==id||!slDe())return;const p=portaR();if(p)op(p,74,p.b.n,()=>{const f=p.b.pr.filter(k=>!morto_(k));if(f.length)return fala(M.nome,'Porta trancada',p.b.msg+' Faltam '+f.length+': '+f.map(k=>MOBS[k].n.split(',')[0]).join(', ')+'.',[['Entendi']]);som(120,.6,.14,'sawtooth',.5);vai(p.b.m).then(()=>raidDif())});
 if(id==='dg_topo')for(const l of RDA.lem)if(!l.on&&vivoR('dgb_homem'))op(l,60,LEMBR[l.i][1],()=>lembra(l))}
function raidRumo(){if(!RDA||RDA.n!==id||!slDe()||P.fan)return null;if(BAU&&!BAU.ab)return BAU;if(BAU)return undefined;if(id==='dg_topo'&&vivoR('dgb_homem')){const l=RDA.lem.filter(l=>!l.on).sort((a,b)=>dist(a,P)-dist(b,P))[0];if(l)return l}
 const c=MB.filter(m=>m.hp>0&&m.B.ch&&!m.imune).sort((a,b)=>dist(a,P)-dist(b,P))[0];return c||portaR()||undefined}
// ---------- desenho ----------
function raidChao(){if(!RDA||RDA.n!==id||!slDe())return;const p=portaR();if(p){const L=p.b.pr;L.forEach((k,i)=>{const on=morto_(k),x=p.x-cx+(i-(L.length-1)/2)*30,y=p.y-cy-104;if(on){g.fillStyle='rgba(150,220,255,'+(.22+.08*Math.sin(gt*3+i))+')';g.beginPath();g.arc(x,y,15,0,TAU);g.fill()}g.fillStyle='#1a1428';g.beginPath();g.arc(x,y,9.5,0,TAU);g.fill();g.fillStyle=on?'#dff6ff':'#4a4668';g.beginPath();g.arc(x,y,7.5,0,TAU);g.fill();g.fillStyle='#1a1428';g.beginPath();g.arc(x+4,y-2,6,0,TAU);g.fill()})}
 if(id==='dg_topo'&&vivoR('dgb_homem'))for(const l of RDA.lem)if(!l.on){const x=Math.round(l.x-cx),y=Math.round(l.y-cy),s=.5+.5*Math.sin(gt*3+l.i*2);g.save();g.translate(x,y);g.scale(1,.7);g.fillStyle='rgba(255,226,140,'+(.16+.12*s)+')';g.beginPath();g.arc(0,0,40+4*s,0,TAU);g.fill();g.strokeStyle='#ffe9a0';g.lineWidth=2;g.beginPath();g.arc(0,0,30,0,TAU);g.stroke();g.restore()}}
function raidAr(){if(!RDA||RDA.n!==id||id!=='dg_topo')return;if(vivoR('dgb_homem'))for(const l of RDA.lem)if(!l.on){const x=Math.round(l.x-cx),y=Math.round(l.y-cy-(dist(l,P)<64?104:36)+Math.sin(gt*2.4+l.i)*4);for(let i=0;i<5;i++){const u=(gt*.6+i*.2)%1;g.fillStyle='#ffe9a0';g.globalAlpha=1-u;g.fillRect(x-20+i*10,y+30-u*54,3,3)}g.globalAlpha=1;const im=l.im;if(im&&im.width){const h=im.height,w=im.width/im.n[2];g.imageSmoothingEnabled=true;g.drawImage(im,im.n[1]*w,0,w,h,x-21,y-21,42,42);g.imageSmoothingEnabled=false}}
 if(RDA.au){g.globalCompositeOperation='lighter';for(let i=0;i<4;i++){g.globalAlpha=RDA.au*.16;g.fillStyle=i%2?'#a060e0':'#3ce09a';g.beginPath();const y0=VH*(.05+.1*i);g.moveTo(0,y0);for(let k=0;k<=12;k++)g.lineTo(VW*k/12,y0+Math.sin(gt*.8+k*.7+i*1.6)*20);for(let k=12;k>=0;k--)g.lineTo(VW*k/12,y0+46+Math.sin(gt*.8+k*.7+i*1.6+.5)*24);g.fill()}g.globalAlpha=1;g.globalCompositeOperation='source-over'}
 if(P.conf>0){txt('?',P.x-cx-14+Math.sin(gt*6)*4,P.y-cy-82,'#8af4f0',16);txt('?',P.x-cx+14-Math.sin(gt*6)*4,P.y-cy-88,'#8af4f0',16)}}
// ---------- golpes ----------
TE.praga=['#1c3a14','#5aa838','#b8f070','#f4ffd0','140,240,80'];TE.linha_=['#4a1020','#c83a52','#ff9aa8','#ffffff','255,90,110'];TE.eco=['#103c50','#2aa0a8','#9af4ec','#ffffff','90,240,230'];TE.dourada=['#7a4a14','#f0b040','#ffe49a','#ffffff','255,214,120'];
Object.assign(MAG,{
// Ysmere: sussurros que seguem, espelhos ligados por luz, um grito que troca os seus passos e os reflexos
dgb_ysmere:[{n:'Eu Sei o Que Você Pensou',d:.9,i(m){const n=m.hp<m.mhp*.5?10:7;for(let i=0;i<n;i++){const p=i%3===2?[P.x,P.y]:perto_p(20,150);some_(m,{x:p[0],y:p[1],r:46,te:'eco',k:1.15,gira:1,d:.9+i*.2,pos:.5})}}},
 {n:'Sala de Espelhos',d:1.2,i(m){const s=rnd(0,TAU),n=m.hp<m.mhp*.5?5:4,L=[];for(let i=0;i<n;i++)L.push(anda_(P.x,P.y,s+i*TAU/n,190));L.forEach((p,i)=>{const q=L[(i+(n===5?2:1))%n];some_(m,{x:p[0],y:p[1],f:'linha',a:Math.atan2((q[1]-p[1])/YK,q[0]-p[0]),r:Math.hypot(q[0]-p[0],(q[1]-p[1])/YK),w:17,te:'eco',k:1.3,feixe:1,pos:.5,d:1.2+i*.16});some_(m,{x:p[0],y:p[1],r:34,te:'geada',k:1,d:1.2+i*.16})});for(let i=0;i<2;i++){const a=s+.4+i*Math.PI/2,p=anda_(P.x,P.y,a,190);some_(m,{x:p[0],y:p[1],f:'linha',a:a+Math.PI,r:380,w:17,te:'eco',k:1.3,feixe:1,pos:.5,d:2.1})}}},
 {n:'Esqueça o Seu Nome',d:1.15,i(m){some_(m,{f:'cone',a:ruma(m),r:270,w:.72,te:'eco',k:1,conf:3.2,d:1.15,pos:.6});if(m.hp<m.mhp*.5)some_(m,{f:'anel',r:200,r0:96,te:'eco',k:1,conf:2,d:1.8})}},
 {n:'As Que Você Já Foi',d:1.1,so:.7,i(){},h(m){invoca(m,3,'eco');roda(m,7,96,'eco',{alma:1,seg:1,m:4})}}],
// Malvek: agulhas em leque, frascos de praga, um ponto que puxa e os manequins
dgb_malvek:[{n:'Agulhada',d:.95,i(m){const a=ruma(m),n=m.hp<m.mhp*.5?3:2;for(let j=0;j<n;j++)for(let i=-1;i<2;i++)some_(m,{f:'linha',a:a+i*.36+(j%2?.18:0),r:330,w:15,te:'aco',k:1.35,corte:1,pos:.35,d:.95+j*.5})}},
 {n:'Frascos Abertos',d:1,i(m){const n=m.hp<m.mhp*.5?8:6;for(let i=0;i<n;i++){const p=i%2?perto_p(30,190):perto_p(90,240);some_(m,{x:p[0],y:p[1],r:50,te:'praga',k:1.2,cai:1,fica:4,d:.9+i*.17})}}},
 {n:'Ponto Cruz',d:1.35,i(m){const X=P.x,Y=P.y;some_(m,{x:X,y:Y,r:86,te:'linha_',k:1.7,puxa:96,d:1.35,gira:1});for(const a of[.785,2.356,3.927,5.498]){const p=anda_(X,Y,a+Math.PI,210);some_(m,{x:p[0],y:p[1],f:'linha',a,r:420,w:14,te:'linha_',k:1.1,d:2.05,pos:.4})}}},
 {n:'Medida Exata',d:.8,rep:.42,i(m){const a=ruma(m),n=m.hp<m.mhp*.5?5:3;m.H.n=n-1;for(let i=0;i<n;i++)some_(m,{f:'cone',a:a+(i%2?.5:-.5),r:190,w:.6,te:'aco',k:1.2,corte:1,pos:.3,d:.8+i*.42})}},
 {n:'De Pé, Rapazes',d:1.1,so:.65,i(){},h(m){invoca(m,3,'praga')}}],
// Hroth: carga de carneiro, machado em arco, juramentos em volta e a guarnição
dgb_hroth:[{n:'Carga do Carneiro',d:.95,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:340,w:42,te:'aco',k:1.7,racha:1,pos:.4,d:.95});const p=anda_(m.x,m.y,a,270);some_(m,{x:p[0],y:p[1],r:104,te:'geada',k:1.3,racha:1,d:1.65})}},
 {n:'Dois Mil Invernos',d:1,rep:.46,i(m){const a=ruma(m),n=m.hp<m.mhp*.5?4:3;m.H.n=n-1;for(let i=0;i<n;i++)some_(m,{f:'cone',a:a+(i-1)*.7,r:214,w:.78,te:'sangue',k:1.4,corte:1,pos:.35,d:1+i*.46})}},
 {n:'Julgamento',d:1.2,i(m){some_(m,{r:88,te:'aco',k:1.6,racha:1,d:1.2});for(let i=0;i<8;i++)some_(m,{f:'linha',a:i*TAU/8+rnd(-.1,.1),r:320,w:19,k:1.25,racha:1,d:1.7+(i%2)*.55})}},
 {n:'Salto do General',d:1.1,salta:1,i(m){m.H.ax=P.x;m.H.ay=P.y;some_(m,{x:P.x,y:P.y,r:92,te:'geada',k:1.7,racha:1,d:1.1});some_(m,{x:P.x,y:P.y,f:'anel',r:184,r0:104,k:1.2,racha:1,d:1.7})}},
 {n:'Formação!',d:1.1,so:.6,i(){},h(m){invoca(m,3,'aco')}}],
// Elyra: colunas de luz fria, lamparinas que seguem, o berçário de gelo que fecha e a prece que cura (apanhar atrapalha)
dgb_elyra:[{n:'Luz Fria',d:1,i(m){const n=m.hp<m.mhp*.5?9:7;for(let i=0;i<n;i++){const p=i%3?perto_p(40,200):[P.x,P.y];some_(m,{x:p[0],y:p[1],r:46,te:'dourada',k:1.2,col:1,pos:.7,d:1+i*.17})}}},
 {n:'Lamparinas',d:.9,i(){},h(m){roda(m,m.hp<m.mhp*.5?10:7,88,'dourada',{seg:1.7,m:5})}},
 {n:'Berçário de Gelo',d:1.3,i(m){const X=P.x,Y=P.y;some_(m,{x:X,y:Y,f:'anel',r:250,r0:168,k:1.3,neve:1,d:1.3});some_(m,{x:X,y:Y,f:'anel',r:168,r0:88,k:1.3,neve:1,d:1.95});some_(m,{x:X,y:Y,r:84,k:1.3,pre:.8,d:2.6})}},
 {n:'Repouso, Sopa e Esperança',d:1.8,so:.7,i(m){m.hc=m.hp;for(let i=0;i<4;i++){const p=anda_(m.x,m.y,i*TAU/4+.6,120);some_(m,{x:p[0],y:p[1],r:44,k:1.1,d:1.8})}},h(m){if(m.hp>m.hc-m.mhp*.05){const h=Math.round(m.mhp*.08);m.hp=Math.min(m.mhp,m.hp+h);num(m.x,m.y-120,'+'+h,'#8ef0a0')}else num(m.x,m.y-120,'Prece interrompida!','#ffe9a0')}}],
// Vharen, fase 1: o espadão que parte o chão, o passo que congela, covas em fila e a ordem de se ajoelhar
dgb_vharen:[{n:'Sem Aurora',d:1.1,i(m){const a=ruma(m),n=m.hp<m.mhp*.5?5:3;for(let i=0;i<n;i++)some_(m,{f:'linha',a:a+(i-(n-1)/2)*.42,r:380,w:24,te:i%2?'lamina':'auror',k:1.55,racha:1,corte:1,pos:.5,d:1.1+Math.abs(i-(n-1)/2)*.32})}},
 {n:'Passo do Rei',d:1.05,salta:1,i(m){m.H.ax=P.x;m.H.ay=P.y;some_(m,{x:P.x,y:P.y,r:96,te:'geada',k:1.7,racha:1,d:1.05});for(let i=0;i<6;i++){const p=anda_(P.x,P.y,i*TAU/6,168);some_(m,{x:p[0],y:p[1],r:46,te:'geada',k:1.1,d:1.6})}}},
 {n:'Uma Cova Para Cada Um',d:1.1,i(m){const X=P.x,Y=P.y,o=Math.random()<.5?0:1;for(let j=-2;j<3;j++)for(let i=-3;i<4;i++)some_(m,{x:X+i*76,y:Y+j*60,r:34,k:1.25,d:(i+j+9+o)%2?1.1:1.95,pos:.6})}},
 {n:'Ajoelhe-se',d:1.25,i(m){some_(m,{r:140,te:'lamina',k:1.4,pre:1.1,d:1.25,gira:1});some_(m,{f:'anel',r:300,r0:216,te:'auror',k:1.3,d:1.25})}},
 {n:'Golpe da Aurora Presa',d:.85,rep:.44,i(m){const a=ruma(m),n=m.hp<m.mhp*.5?4:3;m.H.n=n-1;for(let i=0;i<n;i++)some_(m,{f:'cone',a:a+(i%2?.4:-.4)*(i<3?1:0),r:226,w:.7,te:i%2?'lamina':'auror',k:1.4,corte:1,pos:.35,d:.85+i*.44})}},
 {n:'A Guarda se Levanta',d:1.1,so:.6,i(){},h(m){invoca(m,3,'lamina')}}],
// fase 2, a Coroa: dezessete lâminas em roda com um vão só, carrossel, chuva e o aperto
dgb_coroa:[{n:'Dezessete Espadas',d:1.45,i(m){const roda_=v=>{for(let i=1;i<18;i++)some_(m,{f:'linha',a:v+i*TAU/18,r:360,w:21,te:'lamina',k:1.5,corte:1,pos:.4,d:1.45})},v=ruma(m)+rnd(-.9,.9);roda_(v);if(m.hp<m.mhp*.5)setTimeout(()=>{if(MB.includes(m)&&m.hp>0&&m.st!=='reza'&&id==='dg_topo')roda_(ruma(m)+rnd(-1.2,1.2))},1750)}},
 {n:'Carrossel',d:.7,rep:.36,i(m){m.H.n=m.hp<m.mhp*.5?7:5;m.ra=rnd(0,TAU);const n=m.H.n+1;for(let j=0;j<n;j++)setTimeout(()=>{if(MB.includes(m)&&m.hp>0&&m.st!=='reza')for(let i=0;i<5;i++){const a=m.ra+i*TAU/5+j*.3;tiro({x:m.x+Math.cos(a)*30,y:m.y-10,a,v:148,te:j%2?'lamina':'auror',caco:1,m_:m,m:3.4,k:1.1})}},700+j*360)}},
 {n:'Chuva de Lâminas',d:1,i(m){const n=m.hp<m.mhp*.5?13:9;for(let i=0;i<n;i++){const p=i%3?perto_p(20,220):[P.x,P.y];some_(m,{x:p[0],y:p[1],r:42,te:i%2?'lamina':'auror',k:1.25,cai:1,racha:1,d:.9+i*.15})}}},
 {n:'Ela Aperta',d:1.3,i(m){const X=P.x,Y=P.y;for(let j=0;j<4;j++)some_(m,{x:X,y:Y,f:j<3?'anel':'circ',r:284-j*70,r0:j<3?214-j*70:0,te:j%2?'lamina':'auror',k:1.25,d:1.3+j*.5})}},
 {n:'Mergulho',d:1,salta:1,i(m){m.H.ax=P.x;m.H.ay=P.y;some_(m,{x:P.x,y:P.y,r:88,te:'lamina',k:1.7,racha:1,d:1});some_(m,{x:P.x,y:P.y,f:'anel',r:172,r0:98,te:'auror',k:1.2,d:1.5})}}],
// fase 3, o homem: golpes pesados e lentos, neve que cai de memória e as vozes que ele não quer largar
dgb_homem:[{n:'Não Leva Eles',d:1.25,i(m){const a=ruma(m);some_(m,{f:'cone',a,r:250,w:.8,te:'geada',k:1.4,racha:1,d:1.25})}},
 {n:'Mil Invernos',d:1.1,i(m){for(let i=0;i<10;i++){const p=i%4?perto_p(50,250):[P.x,P.y];some_(m,{x:p[0],y:p[1],r:48,k:1.1,cai:1,d:1.1+i*.26})}}},
 {n:'Fiquem Comigo',d:1,i(){},h(m){roda(m,6,70,'eco',{alma:1,seg:1.2,m:5.5})}},
 {n:'O Frio Que Ele Lembra',d:1.3,i(m){for(let i=0;i<3;i++)some_(m,{f:'anel',r:110+i*92,r0:i?40+i*92:0,k:1.15,neve:1,d:1.3+i*.6})}}],
// monstros comuns da cidadela
mg_guardareal:[{n:'Meia-Lua',d:.95,i(m){some_(m,{f:'cone',a:ruma(m),r:170,w:.85,te:'lamina',k:1.35,corte:1,pos:.35,d:.95})}}],
mg_reflexo:[{n:'Estilhaço',d:.85,i(){},h(m){const a=ruma(m);for(let i=-1;i<2;i++)tiro({x:m.x,y:m.y-14,a:a+i*.3,v:170,te:'eco',caco:1,m_:m,m:2.6,k:1})}}],
mg_alfaiate:[{n:'Tesourada',d:.75,i(m){const a=ruma(m);for(const s of[-1,1])some_(m,{f:'linha',a:a+s*.26,r:190,w:15,te:'aco',k:1.25,corte:1,pos:.3,d:.75})}}],
mg_seringa:[{n:'Vazamento',d:1,i(m){some_(m,{x:P.x,y:P.y,r:50,te:'praga',k:1.15,cai:1,fica:3,d:1})}}],
mg_jurado:[{n:'Racha-Chão',d:1.05,i(m){some_(m,{f:'linha',a:ruma(m),r:230,w:26,te:'aco',k:1.45,racha:1,d:1.05})}}],
mg_carcereiro:[{n:'Bola de Ferro',d:1.15,i(m){some_(m,{x:P.x,y:P.y,r:74,te:'aco',k:1.55,racha:1,cai:1,d:1.15})}}],
mg_leito:[{n:'Corrida de Maca',d:.9,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:250,w:28,te:'geada',k:1.35,pos:.35,d:.9})}}]
});
