// Morgélia, o continente gelado: magias dos monstros e chefes de lá e a viagem de navio. Mapas, gente, missões e artefatos vêm de morgelia.py (dentro de base.js).
TE.geada=['#16365c','#3c86c8','#a4e2ff','#ffffff','36,96,236'];TE.mar=['#0e2c4a','#1e6a94','#8ad4ec','#f0ffff','20,120,200'];TE.bala=['#2a2430','#6a5a60','#ff9a3c','#ffe8a0','255,150,70'];
const some_=(m,o)=>ar(Object.assign({m,x:m.x,y:m.y,te:'geada'},o));
Object.assign(MAG,{
// Capitã Morwenna: salva de canhões, arpão que puxa, maré de gelo e abordagem
dgb_frota:[{n:'Salva de Canhões',d:1.05,i(m){const h=Math.random()<.5,L=m.hp<m.mhp*.5?3:2;for(let j=0;j<L;j++)for(let i=0;i<6;i++){const u=(i-2.5)*62,v=(j-(L-1)/2)*96+(j%2)*18;some_(m,{x:P.x+(h?u:v),y:P.y+(h?v:u)*YK,r:36,d:.95+i*.12+j*.34,te:'bala',cai:1,racha:1})}}},
 {n:'Arpão e Corrente',d:.95,i(m){m.H.a=ruma(m);some_(m,{f:'linha',a:m.H.a,r:340,w:20,k:1.2,pos:.5,d:.95})},h(m){const a=m.H.a,X=P.x-m.x,Y=(P.y-m.y)*1.25,l=Math.cos(a)*X+Math.sin(a)*Y,w=Math.abs(-Math.sin(a)*X+Math.cos(a)*Y);if(l>0&&l<350&&w<26&&P.st!=='cai'&&!P.fan){const p=anda_(m.x,m.y,a,54),q=perto(...p);ARP={x:P.x,y:P.y,a:q,t:0,m};num(P.x,P.y-90,'Arpoado!','#bfe6ff')}}},
 {n:'Maré Congelada',d:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:80,w:150,te:'mar',k:0,pos:.1,d:1})},h(m){const vaga_=()=>{if(!MB.includes(m)||m.hp<=0)return;const a=m.H?m.H.a:ruma(m),b=a+Math.PI/2,v=Math.floor(rnd(1,8));for(let i=0;i<10;i++)if(i!==v&&i!==v+1){const p=anda_(m.x,m.y,b,(i-4.5)*36);tiro({x:p[0],y:p[1],a,v:128,te:'geada',onda:1,r:19,m:3.2,m_:m,k:1.15,len:1.2,passa:1})}};vaga_();if(m.hp<m.mhp*.5)setTimeout(vaga_,900)}},
 {n:'À Abordagem',d:1.1,so:.7,i(){},h(m){invoca(m,3,'mar')}}],
// Urgoth, a manada morta (chefe do mundo)
mg_urgoth:[{n:'Carga da Manada',d:1.15,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:330,w:52,k:1.8,pos:.4,racha:1,d:1.15});for(const s of[-1,1]){const p=anda_(m.x,m.y,a+Math.PI/2,s*112);some_(m,{x:p[0],y:p[1],f:'linha',a,r:330,w:26,k:1.2,d:1.6,pos:.6})}}},
 {n:'Terremoto Branco',d:1.2,i(m){some_(m,{r:104,k:1.6,racha:1,d:1.2});some_(m,{f:'anel',r:196,r0:112,k:1.3,racha:1,d:1.75});some_(m,{f:'anel',r:290,r0:204,k:1.1,racha:1,d:2.3})}},
 {n:'Sopro da Geada',d:1.2,i(m){const a=ruma(m);some_(m,{f:'cone',a,r:330,w:.5,k:1.6,sopro:1,pos:.85,len:2})}},
 {n:'Floresta de Presas',d:1,i(m){for(let i=0;i<9;i++){const p=i%3?perto_p(50,220):[P.x,P.y];some_(m,{x:p[0],y:p[1],r:46,d:1+i*.15,pos:.9})}}}],
mg_arauto:[{n:'Marcha do Rei',d:.9,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:270,w:26,k:1.5,pos:.4,pre:.5})}},{n:'Juramento Frio',d:1.1,i(m){const s=ruma(m);for(let i=0;i<6;i++)some_(m,{f:'linha',a:s+i*TAU/6,r:230,w:17,d:1.1+(i%2)*.5,pos:.8})}},{n:'Vozes na Neve',d:.9,i(){},h(m){roda(m,8,100,'geada',{seg:1.4,m:4.2,alma:1})}}],
// monstros comuns: um golpe próprio cada
mg_afogado:[{n:'Água nos Pulmões',d:.9,i(m){some_(m,{f:'cone',a:ruma(m),r:118,w:.55,te:'mar',k:1.2,len:1.4,col:1})}}],
mg_contramestre:[{n:'Chicote de Corrente',d:.95,i(m){some_(m,{r:92,te:'aco',k:1.3,corte:1,pos:.35});some_(m,{r:124,te:'aco',k:1,corte:1,pos:.35,d:1.5})}}],
mg_arpoeiro:[{n:'Arpão',d:.9,i(m){some_(m,{f:'linha',a:ruma(m),r:250,w:13,te:'aco',k:1.35,corte:1,pos:.35,len:1.2})}}],
mg_morsa:[{n:'Barrigada',d:1,salta:1,i(m){m.H.ax=P.x;m.H.ay=P.y;some_(m,{x:P.x,y:P.y,r:62,k:1.4,racha:1,d:1})}}],
mg_lobo:[{n:'Bote',d:.7,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:190,w:17,k:1.3,d:.7,pos:.3})}}],
mg_lamento:[{n:'Lamento',d:.9,i(){},h(m){roda(m,5,84,'geada',{seg:1.5,m:4,alma:1,k:.7})}}],
mg_cavaleiro:[{n:'Corte da Geada',d:.95,i(m){const a=ruma(m);some_(m,{f:'cone',a,r:140,w:.7,k:1.4,pre:.35,pos:.6})}}],
mg_mamute:[{n:'Pisão',d:1.1,i(m){some_(m,{r:98,te:'pedra',k:1.5,racha:1,d:1.1});some_(m,{f:'anel',r:168,r0:106,te:'pedra',k:1,racha:1,d:1.65})}}]});
// arpão: a corrente arrasta o herói até a capitã
let ARP=null;const chUpdM=chUpd;chUpd=dt=>{chUpdM(dt);if(!ARP)return;const A=ARP;A.t+=dt;const f=lim(A.t/.32,0,1);if(P.st==='cai'||P.fan||A.m.hp<=0){ARP=null;return}const x=A.x+(A.a[0]-A.x)*f,y=A.y+(A.a[1]-A.y)*f;if(livre(x,y)){P.x=x;P.y=y}if(f>=1)ARP=null};
const chArM=chAr;chAr=()=>{chArM();if(!ARP)return;const a=ARP.m,x0=a.x-cx,y0=a.y-cy-40,x1=P.x-cx,y1=P.y-cy-28,n=Math.max(2,Math.floor(Math.hypot(x1-x0,y1-y0)/7));for(let i=0;i<=n;i++){g.fillStyle=i%2?'#c8d4e4':'#5a6478';g.fillRect(Math.round(x0+(x1-x0)*i/n)-2,Math.round(y0+(y1-y0)*i/n)-1,4,3)}};
// monstro comum usa o golpe próprio de vez em quando, não sem parar
const chLancaM=chLanca;chLanca=m=>{chLancaM(m);if(!m.B.ch)m.pz=rnd(7,11)};
// ---------- viagem de navio ----------
let NAV=0;async function embarca(){if(NAV)return;const volta=noNorte(),pa=volta?'porto':'ultima_chama';
 if(!volta&&!S.teste){if(S.lv<60)return diz('A Capitã Yrsa só leva quem já chegou ao nível 60','#ffb070');if(!est(mis('mg_05')))return diz('Fale com a Capitã Yrsa sobre a viagem primeiro (história)','#ffb070')}
 NAV=1;pausa=true;fecha();montado=null;const im=await img('navio').then(()=>I.navio).catch(()=>null),c=document.createElement('canvas'),q=c.getContext('2d');c.width=cv.width;c.height=cv.height;c.style.cssText='position:absolute;inset:0;width:100%;height:100%;z-index:60;image-rendering:pixelated';$('app').append(c);
 const t0=performance.now(),T=6200,W=c.width,H=c.height,z=Math.max(1,Math.round(H/300)),w=Math.ceil(W/z),h=Math.ceil(H/z),mist=(a,b,f)=>'rgb('+a.map((v,i)=>Math.round(v+(b[i]-v)*f)).join()+')',FL=[...Array(46)].map((_,i)=>[i*137.5%1,(i*61.8%100)/100,.5+(i%5)*.3]);let fim=0;const fonte=getComputedStyle($('nome')).fontFamily;c.addEventListener('pointerup',()=>{fim=1});som(110,1.6,.08,'triangle',1.2);
 const som_=setInterval(()=>som(rnd(70,110),1.3,.05,'triangle',.8),1400);
 await new Promise(ok=>{const passo_=()=>{const t=(performance.now()-t0)/1000,u=Math.min(1,t*1000/T),f=volta?1-u:u;q.setTransform(z,0,0,z,0,0);q.imageSmoothingEnabled=false;
  q.fillStyle=mist([46,132,176],[24,58,98],f);q.fillRect(0,0,w,h);for(let i=0;i<90;i++){const y=(i*53.7)%h,x=((i*97.3-t*46*(1+y/h))%(w+60)+w+60)%(w+60)-30;q.fillStyle=mist([92,176,206],[60,112,156],f);q.fillRect(Math.round(x),Math.round(y),10+i%4*6,1)}
  FL.forEach(([a,b,s],i)=>{const n=f*1.25-i/FL.length*.9;if(n<=0)return;const y=b*h,x=((i*173-t*46*(1+b))%(w+120)+w+120)%(w+120)-60,g_=Math.round(Math.min(1,n*2)*s*20);q.fillStyle='#9cc4e4';q.fillRect(Math.round(x-g_),Math.round(y+2),g_*2,Math.ceil(g_*.5)+2);q.fillStyle='#f2f8ff';q.fillRect(Math.round(x-g_),Math.round(y),g_*2,Math.ceil(g_*.5));q.fillRect(Math.round(x-g_*.7),Math.round(y-2),Math.round(g_*1.3),2)});
  if(im){const k=Math.min(1,w*.62/im.width,h*.8/im.height),iw=Math.round(im.width*k),ih=Math.round(im.height*k),x=Math.round(w/2-iw/2+(u-.5)*w*.12),y=Math.round(h*.52-ih/2+Math.sin(t*2)*3);q.fillStyle='rgba(8,24,48,.35)';q.beginPath();q.ellipse(volta?x+iw*.58:x+iw*.42,y+ih-5,iw*.44,7,0,0,TAU);q.fill();for(let i=0;i<14;i++){const e=(t*1.5+i*.37)%1.4;q.fillStyle='rgba(236,248,255,'+(.8-e*.55).toFixed(2)+')';q.fillRect(Math.round(x+iw*.02-e*46-i%3*6),Math.round(y+ih-10+(i%5)*3),9-e*4,2)}if(volta){q.save();q.translate(x+iw,y);q.scale(-1,1);q.drawImage(im,0,0,iw,ih);q.restore()}else q.drawImage(im,x,y,iw,ih)}
  for(let i=0;i<110*f;i++){const x=((i*71.3-t*70*(1+i%3*.4))%(w+20)+w+20)%(w+20)-10,y=(i*37.9+t*(50+i%4*22))%h;q.fillStyle='#fff';q.fillRect(Math.round(x),Math.round(y),i%5?1:2,i%5?1:2)}
  if(f>.45){q.fillStyle='rgba(214,230,246,'+((f-.45)*.42).toFixed(3)+')';q.fillRect(0,0,w,h)}
  q.setTransform(1,0,0,1,0,0);q.textAlign='center';q.font='700 '+Math.round(H*.062)+'px '+fonte;q.lineJoin='round';q.lineWidth=H*.012;q.strokeStyle='#120c1c';q.fillStyle='#ffecaa';const s=volta?'De volta a Aldren':u<.45?'O Quebra-Gelo segue para o norte...':'Morgélia';q.strokeText(s,W/2,H*.13);q.fillText(s,W/2,H*.13);
  if(u>=1||fim&&t>.5)ok();else requestAnimationFrame(passo_)};passo_()});clearInterval(som_);
 const d=D[pa],alvo=volta?'mgn_yrsa':'mgn_yrsa2';await vai(pa,{});const n=NP.find(n=>n.k===alvo);if(n){[P.x,P.y]=perto(n.x-46,n.y+20);cx=P.x-VW/2;cy=P.y-VH/2}c.style.transition='opacity .6s';c.style.opacity=0;setTimeout(()=>c.remove(),650);NAV=0;salva()}
