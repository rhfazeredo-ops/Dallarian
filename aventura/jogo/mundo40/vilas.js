// Templos (quem vende poção), barraca de artefatos simples em toda vila e estátuas novas. Folhas: templos.png, bancas.png, estatuas.png (TEMPS, BANCS, ESTTS em cores.js)
// vila: [estilo do templo, nome, porta que vira templo (tipo, nº), x, y da escada, quem atende lá dentro, peças antigas que saem]
const TEMPLO={ribeira:['hum','Templo da Luz','novo',-1,513,651,['lia','irma_celeste']],
 porto:['mar','Templo das Marés','casa',0,346,712,['por_tomas','elandra']],
 lunaria:['lua','Templo da Lua','casa',0,1145,640,['lun_nara','aelyra']],
 folhaurea:['sol','Templo do Sol','casa',0,1145,640,['nym','saelis']],
 rakkgor:['orc','Salão dos Ancestrais','casa',0,1145,630,['gor_mazga']],
 amanhecer:['mar','Templo das Marés','casa',0,1145,684,['ama_benicio','tavi']],
 sahrim:['des','Templo do Oásis','casa',0,1210,586,['sahir']],
 ultima_chama:['gel','Templo da Chama','novo',-1,1706,700,['mgn_solveig']],
 skarn:['gel','Casa das Avós','novo',-1,1706,700,['mgn_yrla']],
 cidade:['','Catedral do Sol','catedral',0,0,0,['elena','fenwick']]};
// vendedor de artefatos simples: [cor da barraca, x, y da frente, nome, título, fala, corpo, cores]
const BARRACA={ribeira:['hum',1503,689,'Clarissa','Artefatos de Iniciante','Primeira aventura? Leve um destes. Barato, honesto e já salvou muita gente.','dama',{roupa:[84,130,80],cab:[196,84,48]}],
 cidade:['hum',2257,3242,'Anselmo','Artefatos de Iniciante','Nem todo herói começa rico. Aqui o preço cabe na sua bolsa.','zeca',{roupa:[70,112,176],cab:[66,46,42]}],
 porto:['mar',1372,838,'Jurema','Artefatos de Iniciante','Tudo limpo do sal e pronto para usar. Coisa simples, coisa boa.','rosalva',{roupa:[70,130,130],cab:[44,36,48]}],
 lunaria:['lua',830,960,'Miraele','Artefatos de Aprendiz','Toda jornada começa pequena, como a lua nova.','elfa',{pele:[206,190,232],cab:[120,150,230],roupa:[70,110,160],sob:[206,214,240],calca:[70,64,120],capa:[84,70,150]}],
 folhaurea:['sol',830,930,'Tharion','Artefatos de Aprendiz','Peças de aprendiz, polidas ao meio-dia. Comece por aqui.','elfo',{cab:[214,120,60],roupa:[204,74,60]}],
 rakkgor:['orc',800,980,'Urgka','Amuletos de Novato','Novato? Pega amuleto. Volta vivo. Compra outro.','orca',{roupa:[104,72,50]}],
 amanhecer:['mar',1330,1068,'Iracema','Artefatos de Iniciante','Achei na praia, poli em casa. Para começar, serve muito bem.','elisa',{roupa:[196,140,60],cab:[44,36,48],pele:[164,108,76]}],
 ultima_chama:['gel',850,756,'Hjalmar','Artefatos Simples','Coisa boa mesmo a Morgélia não vende: ela esconde. Mas estes aqui quebram um galho.','odilon',{roupa:[92,104,124],cab:[196,84,48]}],
 skarn:['gel',850,756,'Gunnhild','Amuletos de Criança','Para você serve certinho. Aqui quem usa isto tem seis anos.','skarna',{roupa:[126,80,66],cab:[96,68,56]}],
 sahrim:['des',830,960,'Farid','Artefatos de Iniciante','Barato como areia, útil como água. Leve dois!','zeca',{roupa:[196,140,60],cab:[44,36,48],pele:[164,108,76]}]};
(()=>{const S='art0c0 art0c1 art0c2 art0u0 art0u2 art0u5 art1c0 art1c1 art1c2 art1u1 art1u4 art1u7 art2c0 art2c1 art2c2 art2u1 art2u4 art2u8'.split(' '),U=[['art0u1','art0u6','art1u3','art2u9'],['art0u3','art0u8','art1u5','art2u0'],['art0u4','art0u9','art1u8','art2u6']];let i=0;
 for(const v in BARRACA){const[,,,n,t,hi,b,c]=BARRACA[v],k='art_'+v,X=U[i++%3];B.npc[k]={n,t,hi,b,c};B.loj[k]=S.concat(X).filter(a=>B.it[a]).map(a=>[a,B.it[a].pr]).sort((a,b)=>B.it[a[0]].rq-B.it[b[0]].rq||a[1]-b[1])}
 B.loj.art_ultima_chama=Object.keys(B.it).filter(k=>/^art1[789]c/.test(k)||/^art1[789]u[0-3]$/.test(k)).map(a=>[a,B.it[a].pr]);B.loj.art_skarn=B.loj.art_ultima_chama;
 for(const v in TEMPLO){const[,,tp,no,,,q]=TEMPLO[v],P=B.mapa[v].portas,N={};for(const t in P){const m=t.match(/^(\D+)(\d+)$/),d=[P[t][0],P[t][1].filter(k=>!q.includes(k))];if(d[0]==='i_botica'&&!d[1].length||d[0]==='i_capela'&&!d[1].length)d[0]='i_casa';if(m[1]===tp&&tp!=='catedral'){if(+m[2]===no)continue;N[tp+(+m[2]>no?m[2]-1:m[2])]=d}else N[t]=d}
  if(tp==='catedral')N.catedral0=['i_catedral',q];else N.templo0=['i_capela',q];B.mapa[v].portas=N}})();
// estátuas: qual figura em cada lugar
const ANJOS={lua:'anjo_lua',sol:'anjo_sol',orc:'anjo_orc'},ANJOM={clareira_lua:'lua',vagalumes:'lua',vigia_lunar:'lua',orla_esmeralda:'lua',cristal:'lua',bosque_dourado:'sol',valsanthar:'sol',salteadores:'sol',oasis:'sol',outono:'orc',passo_brasas:'orc',garganta:'orc',planicie:'orc',caldeira:'orc'};
const anjoDe=n=>{const m=B.dg&&B.dg[n]?B.dg[n].m:n;return ANJOS[(B.mapa[m]||{}).raca||ANJOM[m]]||'anjo'},GUARDA={caldeira:'forja',dg_tumba:'chacal',dg_cidadela:'guarda_gelo',trono:'guarda_gelo'};
const pecaV=(o,x,y,by,n,f)=>[o[0],0,x-o[3],y-o[4],o[1],o[2],by,n,f];
const ESTP={anjo:23,anjo_lua:23,anjo_sol:23,anjo_orc:23,forja:19,guarda:17,chacal:16,guarda_gelo:16};
// postes e enfeites que ficavam na frente das peças novas (o chão deles é remendado por remenda.py): [peça, x do meio, y da base]
const TIRA={skarn:[['poste',919,770]],ultima_chama:[['poste',919,770]],lunaria:[['poste',1168,705],['poste',886,936]],folhaurea:[['poste',1168,705],['poste',886,936]],amanhecer:[['poste',1168,705]],sahrim:[['poste',886,936]],rakkgor:[['cacto',1294,617],['totem',778,919],['braseiro',886,936]]};
// mapa com campo novo em volta (anel.py): os lugares fixos andam junto com o miolo
const DESL={};function desloca(n){const o=M.off;if(!o||DESL[n])return;DESL[n]=1;const[a,b]=o;for(const t of TIRA[n]||[]){t[1]+=a;t[2]+=b}if(TEMPLO[n]&&TEMPLO[n][0]){TEMPLO[n][4]+=a;TEMPLO[n][5]+=b}if(BARRACA[n]){BARRACA[n][1]+=a;BARRACA[n][2]+=b}if(ANJOF[n]){ANJOF[n][0]+=a;ANJOF[n][1]+=b}if(typeof ESTAB!=='undefined'){for(const t of ESTAB[n]||[]){t[0]+=a;t[1]+=b}for(const t of ESTAR[n]||[]){t[0]+=a;t[1]+=b}}}
function vilasNovas(n,np,us){desloca(n);if(!M.v0){M.v0=1;const T=TEMPLO[n],dentro=(p,x,y)=>x>p[2]&&x<p[2]+p[4]&&y>p[3]&&y<p[3]+p[5];let sai=new Set();
  // estátuas trocadas no lugar das antigas
  M.pecas=M.pecas.map(p=>{if(p[7]==='anjo'){const o=ESTTS[anjoDe(n)];return pecaV(o,Math.round(p[2]+p[4]/2),p[3]+p[5]-(ESTP[anjoDe(n)]||0),p[6],'anjo','estatuas')}if(p[7]==='estatua'){const k=GUARDA[n]||'guarda',o=ESTTS[k];return pecaV(o,Math.round(p[2]+p[4]/2),p[3]+p[5]-(ESTP[k]||0),p[6],'estatua','estatuas')}return p});
  M.pecas=M.pecas.map(p=>{if(p[7]!=='fonte')return p;const c=n==='cidade',o=ESTTS[c?'rei':'moca'];return pecaV(o,Math.round(p[2]+p[4]/2),p[3]+p[5]-(c?87:40),p[6],'fonte','estatuas')});
  const R0=BARRACA[n];if(R0)M.pecas=M.pecas.filter(p=>!(p[7]==='banca'&&Math.abs(p[2]+p[4]/2-R0[1])<40&&Math.abs(p[6]-R0[2])<40));   // a barraca nova toma o lugar da de enfeite
  for(const a of TIRA[n]||[]){const p=M.pecas.find(p=>p[7]===a[0]&&Math.abs(p[2]+p[4]/2-a[1])<8&&Math.abs(p[6]-a[2])<8);if(p){M.pecas=M.pecas.filter(q=>q!==p);M.luz=M.luz.filter(l=>!dentro([0,0,p[2]-10,p[3]-10,p[4]+20,p[5]+20],l[0],l[1]));(M.abr=M.abr||[]).push(a)}}
  if(T&&T[0]){const pt=M.portas.filter(p=>p[2]===T[2])[T[3]],velha=!pt?[]:M.pecas.filter(p=>T[7]?T[7].includes(p[7]):p[7]===T[2]&&Math.abs(p[2]+p[4]/2-pt[0])<90&&Math.abs(p[6]-pt[1])<60);sai=new Set(velha);
   M.luz=M.luz.filter(l=>!velha.some(p=>dentro(p,l[0],l[1])));M.pecas=M.pecas.filter(p=>!sai.has(p));M.portas=pt?M.portas.map(p=>p===pt?[T[4],T[5]-14,'templo']:p):M.portas.concat([[T[4],T[5]-14,'templo']]);const o=TEMPS[T[0]];M.pecas.push(pecaV(o,T[4],T[5],T[5]-44,'templo','templos'));M.luz.push([T[4],T[5]-60,'b2'])}
  // luz mais fraca nas estátuas de asa (a forte apagava o desenho)
  for(const l of M.luz||[])if(l[2]==='b2'&&M.pecas.some(p=>p[7]==='anjo'&&dentro(p,l[0],l[1])))l[2]='b3';
  delete M.pecas0;delete M.portas0;M.mk1=1}
 for(const a of M.abr||[])abre_(a[1],a[2],20,14);const T=TEMPLO[n],R=BARRACA[n];if(T&&T[0]){fecha_(T[4],T[5]-74,o_(T[0]),66);abre_(T[4],T[5]-6,30,12);if(T[0]==='gel')for(const l of[-73,73])fecha_(T[4]+l,T[5]-8,15,14);us.push([T[4],T[5]+4],[T[4]-60,T[5]+10],[T[4]+60,T[5]+10])}
 if(R){const[c,x,y]=R,o=BANCS[c],k='art_'+n;M.pecas=M.pecas.filter(p=>p[7]!=='bancaart');M.pecas.push(pecaV(o,x,y,y-12,'bancaart','bancas'));fecha_(x,y-28,82,34);const vx=x-112,vy=y-4;abre_(vx,vy,14,10);us.push([x,y-20],[x-60,y-10],[x+60,y-10],[vx,vy],[x,y+34],[vx,vy+30]);np.push({k,x:vx,y:vy,r:0,ne:1})}}
// mapas sem estátua desenhada no chão: lugar fixo e livre
const ANJOF={ribeira:[616,915],cidade:[3283,3916],porto:[2608,949]};
const o_=t=>Math.round(TEMPS[t][1]/2-14);
