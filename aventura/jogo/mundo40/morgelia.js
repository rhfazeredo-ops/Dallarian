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
// ---- parte 2: Jarl Ulfgrim, Floresta de Vidro Frio e Campos da Geada
// Jarl Ulfgrim: salto de urso, machados cruzados, fúria de golpes alternados, rugido em ondas e os ursos do canil
dgb_urso:[{n:'Salto do Urso',d:1.1,salta:1,i(m){m.H.ax=P.x;m.H.ay=P.y;some_(m,{x:P.x,y:P.y,r:88,k:1.7,racha:1,d:1.1});some_(m,{x:P.x,y:P.y,f:'anel',r:170,r0:96,k:1.2,racha:1,d:1.6})}},
 {n:'Machados Gêmeos',d:1,i(m){const a=ruma(m),L=m.hp<m.mhp*.5?3:2;for(let j=0;j<L;j++)for(const s of[-1,1]){const th=a+Math.PI/2+j*.7+s*.42,p=anda_(P.x,P.y,th+Math.PI,150);some_(m,{x:p[0],y:p[1],f:'linha',a:th,r:300,w:20,te:'aco',corte:1,k:1.3,pos:.4,d:1+j*.45})}}},
 {n:'Fúria do Jarl',d:.75,rep:.36,i(m){const a=ruma(m),n=m.hp<m.mhp*.5?6:4;m.H.n=n-1;for(let i=0;i<n;i++)some_(m,{f:'cone',a:a+(i%2?1:-1)*.42,r:176,w:.52,te:'sangue',k:1.15,corte:1,pos:.3,d:.75+i*.36})}},
 {n:'Rugido do Urso Pálido',d:1.3,i(m){for(let i=0;i<4;i++)some_(m,{f:'anel',r:96+i*76,r0:i?34+i*76:0,k:1.15,pre:i?0:.4,racha:1,d:1.3+i*.42})}},
 {n:'Abram o Canil!',d:1.1,so:.65,i(){},h(m){invoca(m,3,'geada')}}],
// A Que Canta: notas que giram, coro de cristais e silêncio
mg_canta:[{n:'Nota Longa',d:.95,i(){},h(m){roda(m,m.hp<m.mhp*.5?11:8,104,'prisma',{seg:1.2,m:4.4,alma:1});setTimeout(()=>{if(MB.includes(m)&&m.hp>0)roda(m,8,150,'prisma',{caco:1})},620)}},
 {n:'Coro de Vidro',d:1,i(m){const a=ruma(m);for(let i=0;i<7;i++){const p=anda_(m.x,m.y,a+Math.sin(i*1.3)*.3,60+i*44);some_(m,{x:p[0],y:p[1],r:42,te:'prisma',d:.9+i*.14,pos:.9})}some_(m,{x:P.x,y:P.y,r:52,te:'prisma',d:1.3,pos:.9})}},
 {n:'Durma',d:1.5,i(m){some_(m,{f:'anel',r:230,r0:70,te:'prisma',k:1.4,pre:.7,d:1.5})}}],
// O Primeiro Ajoelhado: a colheita
mg_ceifador:[{n:'Colheita',d:.9,i(m){const a=ruma(m);some_(m,{f:'cone',a,r:180,w:1.2,te:'geada',k:1.4,corte:1,pos:.4,d:.9});some_(m,{f:'cone',a:a+Math.PI,r:180,w:1.2,te:'geada',k:1.4,corte:1,pos:.4,d:1.45})}},
 {n:'Sulcos na Neve',d:1,i(m){const a=ruma(m),b=a+Math.PI/2;for(let i=-2;i<3;i++){const p=anda_(m.x,m.y,b,i*58);some_(m,{x:p[0],y:p[1],f:'linha',a,r:300,w:17,k:1.2,pos:.7,d:1+Math.abs(i)*.24})}}},
 {n:'Sente-se Conosco',d:1.2,i(m){for(let i=0;i<6;i++){const p=i?perto_p(50,170):[P.x,P.y];some_(m,{x:p[0],y:p[1],r:46,k:1.1,pre:.6,d:1.1+i*.16,pos:.9})}}}],
mg_cervo:[{n:'Galhada',d:.75,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:210,w:19,te:'prisma',k:1.35,d:.75,pos:.35})}}],
mg_fiandeira:[{n:'Teia de Gelo',d:.95,i(m){some_(m,{x:P.x,y:P.y,r:50,te:'teia',k:.9,len:2,fica:3.2,d:.95});some_(m,{f:'linha',a:ruma(m),r:200,w:11,te:'geada',k:1,d:1.35,pos:.4})}}],
mg_driade:[{n:'Estilhaços',d:.85,i(){},h(m){leque(m,5,.2,165,'prisma',{caco:1,k:.8})}}],
mg_ajoelhado:[{n:'Foice',d:.85,i(m){some_(m,{f:'cone',a:ruma(m),r:128,w:.95,te:'geada',k:1.3,corte:1,pos:.35})}}],
mg_corvo:[{n:'Mergulho',d:.75,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:230,w:16,te:'sombra',k:1.3,d:.75,pos:.3})}}],
mg_costurado:[{n:'Gancho',d:1,i(m){m.H.a=ruma(m);some_(m,{f:'linha',a:m.H.a,r:230,w:16,te:'aco',k:1.1,pos:.45,d:1})},h(m){const a=m.H.a,X=P.x-m.x,Y=(P.y-m.y)*1.25,l=Math.cos(a)*X+Math.sin(a)*Y,w=Math.abs(-Math.sin(a)*X+Math.cos(a)*Y);if(l>0&&l<240&&w<22&&P.st!=='cai'&&!P.fan){ARP={x:P.x,y:P.y,a:perto(...anda_(m.x,m.y,a,46)),t:0,m};num(P.x,P.y-90,'Puxado!','#c8ff9a')}}},{n:'Barriga Podre',d:1.1,i(m){some_(m,{r:92,te:'veneno',k:1.2,fica:3,d:1.1})}}],
mg_skarnf:[{n:'Giro Furioso',d:.9,i(m){some_(m,{r:104,te:'sangue',k:1.35,corte:1,pos:.35,d:.9});some_(m,{r:104,te:'sangue',k:1,corte:1,pos:.35,d:1.35})}}],
mg_xama:[{n:'Garra do Ancestral',d:1,i(m){const a=ruma(m);for(let i=-1;i<2;i++)some_(m,{x:P.x+Math.cos(a+Math.PI/2)*i*34,y:P.y+Math.sin(a+Math.PI/2)*i*34*YK,f:'linha',a,r:150,w:11,te:'geada',k:1.2,corte:1,d:1,pos:.4})}}],
mg_urso:[{n:'Patada',d:1,i(m){const a=ruma(m);some_(m,{f:'cone',a,r:132,w:.8,te:'geada',k:1.5,racha:1,d:1});some_(m,{f:'cone',a,r:190,w:.45,te:'geada',k:1,racha:1,d:1.4})}}],
// ---- parte 3: Remendo, Lago Sem Fundo e Penhascos das Serpes
// O Remendo: braço de urso, goela de lobo, fios vivos que puxam, pontos que estouram e os refugos da oficina
dgb_oficina:[{n:'Braço de Urso',d:1.05,nh:1,i(m){const a=ruma(m);some_(m,{f:'cone',a,r:190,w:.85,te:'sangue',k:1.6,racha:1,d:1.05});some_(m,{f:'cone',a:a+(Math.random()<.5?1:-1)*1.3,r:190,w:.85,te:'sangue',k:1.35,racha:1,d:1.6})}},
 {n:'Vômito da Praga',d:1.1,i(m){const a=ruma(m);some_(m,{f:'cone',a,r:260,w:.42,te:'veneno',k:1.3,d:1.1,pos:.7,len:1.6});for(let i=0;i<5;i++){const p=anda_(m.x,m.y,a+rnd(-.38,.38),90+i*38);some_(m,{x:p[0],y:p[1],r:34,te:'veneno',k:.7,d:1.25+i*.08,fica:4.2})}}},
 {n:'Fios Vivos',d:1,i(m){const s=ruma(m),n=m.hp<m.mhp*.5?8:6;m.H.a=s;for(let i=0;i<n;i++)some_(m,{f:'linha',a:s+i*TAU/n,r:270,w:12,te:'teia',k:1.05,len:1.6,pos:.6,d:1+(i%2)*.45})},h(m){const a=m.H.a,X=P.x-m.x,Y=(P.y-m.y)*1.25,l=Math.cos(a)*X+Math.sin(a)*Y,w=Math.abs(-Math.sin(a)*X+Math.cos(a)*Y);if(l>0&&l<280&&w<20&&P.st!=='cai'&&!P.fan){ARP={x:P.x,y:P.y,a:perto(...anda_(m.x,m.y,a,66)),t:0,m};num(P.x,P.y-90,'Costurado!','#c8ff9a')}}},
 {n:'Pontos Estourados',d:1.1,so:.6,i(m){for(let i=0;i<11;i++){const p=i%3?perto_p(40,220):[P.x,P.y];some_(m,{x:p[0],y:p[1],r:42,te:'veneno',k:1.1,d:1.05+i*.16,cai:1,fica:i%2?2.6:0})}}},
 {n:'Refugos da Oficina',d:1.1,so:.75,i(){},h(m){invoca(m,3,'veneno')}}],
// Velha Lanterna: a luz atrai, a boca fecha
mg_lanternao:[{n:'Luz que Chama',d:1.6,i(m){some_(m,{r:112,te:'sol',k:1.7,puxa:105,gira:1,d:1.6})}},
 {n:'Mordida de Barco',d:.95,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:290,w:44,te:'mar',k:1.7,d:.95,pos:.4,racha:1})}},
 {n:'Água Preta',d:1.05,i(m){for(let i=0;i<8;i++){const p=i%3?perto_p(40,210):[P.x,P.y];some_(m,{x:p[0],y:p[1],r:48,te:'mar',col:1,d:1+i*.17})}}},
 {n:'Rabada',d:1,i(m){some_(m,{f:'anel',r:200,r0:86,te:'mar',k:1.3,d:1});some_(m,{r:90,te:'mar',k:1.3,d:1.55})}}],
// Mestre dos Domadores: chicote, apito e chuva de serpes
mg_mestre:[{n:'Chicote Longo',d:.85,rep:.34,i(m){const a=ruma(m),n=m.hp<m.mhp*.5?6:4;m.H.n=n-1;for(let i=0;i<n;i++)some_(m,{f:'linha',a:a+(i-(n-1)/2)*.3,r:300,w:15,te:'aco',corte:1,k:1.2,pos:.35,d:.85+i*.34})}},
 {n:'Rasante',d:1.05,i(m){const h=Math.random()<.5;for(let i=0;i<4;i++){const v=(i-1.5)*84,x=P.x+(h?-260:v),y=P.y+(h?v:-260)*YK;some_(m,{x,y,f:'linha',a:h?0:Math.PI/2,r:520,w:22,te:'geada',k:1.3,pos:.5,d:1.05+(i*2%3)*.35})}}},
 {n:'Apito da Noite',d:1,so:.8,i(){},h(m){roda(m,10,120,'sombra',{seg:.9,m:4,alma:1});if(vivos()<2)invoca(m,2,'geada')}},
 {n:'Laço',d:.95,i(m){some_(m,{x:P.x,y:P.y,r:58,te:'aco',k:.9,pre:.9,d:.95});some_(m,{x:P.x,y:P.y,r:92,te:'geada',k:1.4,racha:1,d:1.75})}}],
mg_mergulha:[{n:'Bolhas Geladas',d:.9,i(){},h(m){leque(m,3,.32,105,'mar',{seg:.8,m:4,k:.85})}}],
mg_lanterneiro:[{n:'Isca',d:1.05,i(m){some_(m,{r:84,te:'sol',k:.6,puxa:80,gira:1,d:1.05});some_(m,{f:'cone',a:ruma(m),r:120,w:.8,te:'mar',k:1.4,d:1.45})}}],
mg_carangelo:[{n:'Pinçada',d:.95,i(m){const a=ruma(m);for(const s of[-1,1])some_(m,{f:'cone',a:a+s*.55,r:138,w:.5,te:'geada',k:1.35,racha:1,d:s<0?.95:1.35})}}],
mg_serpe:[{n:'Rasante',d:.75,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:250,w:19,te:'geada',k:1.35,d:.75,pos:.35})}},{n:'Sopro Oco',d:.95,i(m){some_(m,{f:'cone',a:ruma(m),r:190,w:.4,te:'geada',sopro:1,k:1.25,d:.95,len:1.3})}}],
mg_domador:[{n:'Chicotada',d:.8,i(m){const a=ruma(m);some_(m,{f:'linha',a,r:240,w:12,te:'aco',corte:1,k:1.3,pos:.35,d:.8});some_(m,{f:'linha',a:a+.28,r:240,w:12,te:'aco',corte:1,k:1,pos:.35,d:1.2})}}],
mg_filhote:[{n:'Bicada',d:.6,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:130,w:13,te:'geada',k:1.1,d:.6,pos:.3})}}],
mg_aprendiz:[{n:'Dose Dupla',d:.9,i(m){some_(m,{x:P.x,y:P.y,r:46,te:'veneno',k:1,cai:1,d:.95,fica:3})},h(m){leque(m,2,.3,170,'veneno',{k:.8})}}],
mg_caoret:[{n:'Bote Costurado',d:.7,inv:1,i(m){const a=m.H.a=ruma(m);some_(m,{f:'linha',a,r:200,w:18,te:'sangue',k:1.35,d:.7,pos:.3})}}],
mg_pernalta:[{n:'Serrote',d:.9,i(m){const a=ruma(m);for(let i=0;i<3;i++)some_(m,{f:'linha',a:a+(i-1)*.5,r:190,w:17,te:'aco',corte:1,k:1.25,pos:.35,d:.9+i*.28})}}],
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
