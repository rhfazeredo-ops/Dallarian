// Recheio das dungeons: conjuntos grandes (decor.png, decor_arte.py) e desenhos de piso (pisos.png, pisos_arte.py) espalhados por sala conforme o tema.
// Regras: sempre igual em toda visita, nunca tampa passagem (sobra espaço para andar em volta), longe da entrada, da estátua e do meio da sala do chefe.
// p = desenho do meio das salas · c = desenho da sala do chefe · m = manchas · q = conjuntos de qualquer lugar · w = conjuntos encostados na parede do fundo · t = tapetes
const DECT={
 minas:{p:[],c:'m_quadra',m:['sujo','racha','sujo'],q:['vagao','minerio','acampa','carga','entulho','estalag','lingotes','minerio'],w:['andaime','carga','andaime','armas']},
 tecela:{p:['m_runaR'],c:'m_runaR',m:['sujo','racha','gosma'],q:['casulos','ovos','teia','caveiras','estalag','casulos','costela'],w:['teia','casulos','teia']},
 templo:{p:['m_estrela','m_quadra'],c:'m_runaV',m:['musgo','agua','racha','musgo'],q:['colunaq','estatuaq','anforas','entulho','fonte','colunaq'],w:['altarsom','anforas','estatuaq']},
 abadia:{p:['m_estrela'],c:'m_runaR',m:['sujo','racha','sangue'],q:['sarcofago','caveiras','livrosch','candelabro','entulho','estatuaq'],w:['estantes','altarsom','candelabro','estantes'],t:['tapR']},
 forja:{p:['m_quadra'],c:'m_runaR',m:['brasa','racha','sujo'],q:['forja','lingotes','engrena','vagao','minerio','carga'],w:['armas','andaime','forja','armadura']},
 inverno:{p:['m_estrela','m_lua'],c:'m_estrela',m:['neve','racha','neve'],q:['cristais','gelado','estatuaq','colunaq','cristais','fonte'],w:['armadura','candelabro','trono','espelhos'],t:['tapA']},
 tumba:{p:['m_sol','m_quadra'],c:'m_sol',m:['areia','racha','areia','sujo'],q:['sarcofago','anforas','colunaq','ouro','caveiras','estatuaq'],w:['anforas','sarcofago','altarsom','ouro']},
 coral:{p:['m_quadra'],c:'m_runaA',m:['agua','areia','musgo'],q:['corais','barco','ancora','corais','costela','anforas'],w:['corais','ancora','corais']},
 colmeia:{p:[],c:'m_runaR',m:['musgo','gosma','sujo'],q:['cogus','ovos','cogus','casulos','estalag','cogus'],w:['cogus','casulos','cogus']},
 santuario:{p:['m_lua','m_runaR'],c:'m_lua',m:['racha','sujo','agua'],q:['cristais','livrosch','globo','estatuaq','cristais','candelabro'],w:['estantes','candelabro','espelhos','cristais'],t:['tapR']},
 necropole:{p:['m_quadra','m_runaV'],c:'m_runaV',m:['sujo','racha','sangue','sujo'],q:['sarcofago','caveiras','costela','entulho','sarcofago','jaula'],w:['altarsom','caveiras','candelabro','sarcofago']},
 cidadela:{p:['m_estrela','m_lua'],c:'m_runaA',m:['racha','sujo'],q:['estatuaq','cristais','colunaq','globo','telescopio','fonte'],w:['candelabro','armadura','cristais'],t:['tapA']},
 bastilha:{p:['m_escudo','m_quadra'],c:'m_escudo',m:['sujo','racha','sangue'],q:['mesaguerra','banquete','balista','carga','jaula','acampa','poco'],w:['armas','armadura','estantes','carga','armas'],t:['tapA','tapM']},
 observatorio:{p:['m_lua','m_estrela'],c:'m_lua',m:['racha','sujo','agua'],q:['globo','telescopio','livrosch','fonte','mesaalq','cristais'],w:['estantes','candelabro','estantes','armadura'],t:['tapR']},
 palacio:{p:['m_sol','m_estrela'],c:'m_sol',m:['racha','areia','sujo'],q:['relogiosol','fonte','anforas','banquete','ouro','livrosch'],w:['candelabro','estantes','anforas','armadura'],t:['tapV']},
 arena:{p:[],c:'m_quadra',m:['sangue','racha','sujo'],q:['jaula','totem','tenda','caveiras','acampa','costela','carga'],w:['armas','totem','jaula','armas']},
 frota:{p:[],c:'m_runaA',m:['neve','racha'],q:['barco','carga','ancora','gelado','costela','carga'],w:['carga','ancora','gelado']},
 oficina:{p:['m_runaV'],c:'m_runaV',m:['gosma','sangue','sujo','racha'],q:['tanque','mesaalq','roca','engrena','jaula','tanque'],w:['tanque','estantes','varal','mesaalq']},
 urso:{p:['m_quadra'],c:'m_estrela',m:['neve','sujo','racha'],q:['banquete','tapeteurso','acampa','carga','jaula','poco'],w:['armas','trono','carga','varal'],t:['tapA','tapM']},
 ninho:{p:[],c:'m_runaA',m:['neve','racha','sangue'],q:['ovos','costela','cristais','estalag','gelado','caveiras'],w:['estalag','cristais','ovos']},
 cripta:{p:['m_estrela','m_lua'],c:'m_runaA',m:['racha','sujo','neve'],q:['sarcofago','bercos','espelhos','estatuaq','candelabro','juras'],w:['espelhos','candelabro','trono','altarsom'],t:['tapA']},
 portao:{p:['m_quadra','m_estrela'],c:'m_runaA',m:['neve','racha','sujo'],q:['juras','balista','mesaguerra','carga','gelado','acampa'],w:['armas','armadura','juras','candelabro'],t:['tapV']},
 semaurora:{p:['m_runaA'],c:'',m:['racha','neve'],q:['gelado','juras','caveiras'],w:['armadura','candelabro','armas']},
 topo:{p:[],c:'',m:['neve','racha'],q:['gelado'],w:['juras']},
 covil:{p:[],c:'',m:['brasa','racha','sangue'],q:['ovos','caveiras','costela','ouro'],w:['altarsom','ovos','ouro']}};
const CHAOD={tapeteurso:1,peles:1},LUZD={acampa:[0,-14,'b'],forja:[-16,-52,'b'],candelabro:[0,-74,'l'],altarsom:[0,-44,'l'],juras:[0,-10,'l']};
let DEC=[],DECP=[];
function decoraDG(n,us){DEC=[];DECP=[];const T=DECT[n.slice(3)];if(!M.dg||!T||!M.salas)return;M.luz=M.luz.filter(l=>l[3]!=='d');const R=semente('dec'+n),pk=a=>a[Math.floor(R()*a.length)],G=M.g,gw=M.gw,K=M.mask.split(''),gh=Math.floor(K.length/gw);
 const ok=(x,y)=>{const i=Math.floor(x/G),j=Math.floor(y/G);return i>=0&&j>=0&&i<gw&&j<gh&&K[j*gw+i]==='1'};
 const liv=(x0,y0,x1,y1)=>{for(let y=y0;y<=y1;y+=G)for(let x=x0;x<=x1;x+=G)if(!ok(x,y))return false;return true};
 const longe=(x,y,d)=>Math.hypot(x-M.inicio[0],y-M.inicio[1])>d&&(!ANJO||Math.hypot(x-ANJO.x,y-ANJO.y)>d*.9)&&Object.values(M.entradas||{}).every(e=>Math.hypot(e[0]-x,e[1]-y)>d)&&(M.saidas||[]).every(s=>Math.hypot((s.r[0]+s.r[2])/2-x,(s.r[1]+s.r[3])/2-y)>d)&&us.every(u=>Math.hypot(u[0]-x,u[1]-y)>150);
 const bate=(x,y,a,b,f=30,o)=>DEC.some(d=>Math.abs(d.x-x)<d.a+a+f&&(Math.abs(d.y-y)<d.b+b+f+18||o&&Math.abs(d.y-y)<(d.y>y?d.o:o)[4]*.95+b));
 const trilho=n==='dg_minas'?[[-216,1912],[756,1912],[1728,1357],[2700,1565],[3564,1218],[4536,1287]]:null,noTrilho=(x,y,a,b)=>trilho&&trilho.some((p,i)=>{const q=trilho[i+1];if(!q)return 0;for(let t=0;t<=1;t+=.04){const X=p[0]+(q[0]-p[0])*t,Y=p[1]+(q[1]-p[1])*t;if(Math.abs(X-x)<a+50&&Math.abs(Y-y)<b+62)return 1}});
 // o desenho não pode ficar atrás de coluna nem cobrir a cabeça de outro objeto do mapa
 const tapado=(x,y,o)=>M.pecas.some(p=>p[6]>y&&p[2]<x+o[1]/2-8&&p[2]+p[4]>x-o[1]/2+8&&p[3]<y-10&&p[3]+p[5]>y-o[2]+20&&p[5]<260||p[6]<=y&&p[6]>y-o[4]+14&&p[2]<x+o[1]/2-10&&p[2]+p[4]>x-o[1]/2+10&&p[5]<240&&p[4]<240);
 const poe=(k,x,y,f)=>{const o=DECS[k];if(!o)return 0;const a=o[5],b=o[6],m=f?0:44;if(!longe(x,y,190)||bate(x,y,a,b,30,o)||noTrilho(x,y,a,b)||tapado(x,y,o))return 0;
  if(f?!liv(x-a-8,y+2,x+a+8,y+b+54):!liv(x-a-m,y-b-m,x+a+m,y+b+m))return 0;
  DEC.push({k,x:Math.round(x),y:Math.round(y),a,b,o,e:R()<.5&&!/estantes|mesaguerra/.test(k)?-1:1});
  if(!CHAOD[k])for(let j=Math.floor((y-b)/G);j<=(y+b*.75)/G;j++)for(let i=Math.floor((x-a)/G);i<=(x+a)/G;i++)if(i>=0&&j>=0&&i<gw&&j<gh)K[j*gw+i]='0';return 1};
 const chao=(k,x,y)=>{const o=PISOS[k];if(o)DECP.push([o,Math.round(x),Math.round(y),/^(m_|tap)/.test(k)?0:R()<.5])};
 M.salas.forEach(([x,y,w,h],i)=>{const fim=i===M.salas.length-1,ar=4*w*h,ch=i===0;
  if(fim){if(T.c&&ok(x,y))chao(T.c,x,y)}else if(!ch&&T.p.length&&w>300&&h>200&&liv(x-120,y-70,x+120,y+70))chao(pk(T.p),x,y);
  // parede do fundo: sobe até bater e encosta
  if(!ch){const n0=Math.min(6,Math.round(w*2/430));for(let q=0,t=0;q<n0&&t<34;t++){const X=x+(R()*2-1)*w*.86;let Y=y;while(ok(X,Y)&&Y>y-h*1.5)Y-=G;if(ok(X,Y))continue;const k=T.w[(i*3+q+t)%T.w.length],o=DECS[k];q+=poe(k,X,Y+o[6]+10,1)}}
  // meio das salas: conjuntos com folga em volta
  if(!ch){const n1=Math.min(fim?7:9,Math.max(1,Math.round(ar/(fim?420000:210000))));for(let q=0,t=0;q<n1&&t<120;t++){const X=x+(R()*2-1)*w*.84,Y=y+(R()*2-1)*h*.8;if(fim&&Math.hypot((X-x)/w,(Y-y)/h)<.62)continue;if(DECP.some(d=>d[0][3]>150&&Math.abs(d[1]-X)<230&&Math.abs(d[2]-Y)<150))continue;const k=T.q[(i*2+q+(t>>4))%T.q.length];q+=poe(k,X,Y,0)}}
  if(T.t&&!ch&&!fim&&R()<.8)for(let t=0;t<16;t++){const X=x+(R()*2-1)*w*.6,Y=y+(R()*2-1)*h*.6;if(liv(X-150,Y-66,X+150,Y+66)&&!bate(X,Y,140,60,0)&&!DECP.some(d=>Math.abs(d[1]-X)<300&&Math.abs(d[2]-Y)<160)){chao(pk(T.t),X,Y);break}}
  const n2=Math.min(16,Math.round(ar/90000)+1);for(let q=0,t=0;q<n2&&t<90;t++){const X=x+(R()*2-1)*w*.95,Y=y+(R()*2-1)*h*.95;if(!liv(X-84,Y-42,X+84,Y+42)||DECP.some(d=>Math.abs(d[1]-X)<(d[0][2]+150)/2&&Math.abs(d[2]-Y)<(d[0][3]+70)/2))continue;const m=pk(T.m);chao(m+Math.floor(R()*(m==='racha'?4:3)),X,Y);q++}});
 M.mask=K.join('');for(const d of DEC){const l=LUZD[d.k];if(l)M.luz.push([d.x+l[0]*d.e,d.y+l[1],l[2],'d'])}}
// ---- interiores: móveis novos (moveis.png, moveis_arte.py) por cima da sala vazia de dentro.py. [nome, x, y, vira] em unidades (1 = 1,7 m) a partir do meio da sala.
// Cada casa da vila sai com um dos cinco jeitos, sempre o mesmo naquela porta: família, tecelã, estudioso, cozinheira, caçador.
const MOVT={i_casa:[[['armario',1.75,2.3],['floreiras',3.3,2.4],['bercinho',-1.75,2.0],['brinquedos',-2.6,-.75],['poltrona',3.4,-1.9,1],['mesinha',-3.4,-2.25],['gato',1.75,-2.2]],
 [['armario',1.75,2.3],['floreiras',3.3,2.4],['mesinha',-1.75,1.95],['tear',-3.05,-1.0],['roca',3.0,-2.0],['gato',-1.65,-2.2]],
 [['estantes',2.75,2.35],['globo',-1.8,1.95],['escrivan',-3.0,-1.0],['poltrona',3.4,-1.9,1],['livrosch',1.95,-2.2],['candelabro',-1.75,-2.3]],
 [['fogao',1.5,2.3],['bancada',3.1,2.35],['floreiras',-1.75,2.4],['ervassec',-2.9,-.95],['floreiras',3.0,-2.3],['gato',-1.7,-2.2]],
 [['armas',1.95,2.3],['armadura',3.6,2.2],['armario',-1.75,2.3],['peles',-2.75,-1.6],['poltrona',3.4,-1.9,1],['tina',-3.45,-.2]]],
 i_taverna:[[['palco',-3.3,-2.2],['tonel',3.85,2.7],['mesajogo',3.8,-.1],['poltrona',-4.4,1.75],['candelabro',-4.55,-.55],['carga',3.8,1.2],['gato',-2.35,2.2]],[['palco',-3.3,-2.2],['tonel',3.85,2.7],['mesajogo',3.8,-.1],['poltrona',-4.4,1.75],['anforas',3.9,1.55],['floreiras',-2.0,3.0]]],
 i_loja:[[['vitrine',-3.15,.05],['vitrine',3.15,.05],['pedestal',-1.75,1.0],['pedestal',1.75,1.0],['manequins',-3.0,-1.95],['globo',3.4,-1.9],]],
 i_botica:[[['alambique',-2.95,.15],['mesaalq',2.7,.05],['caldeirao',-3.1,-1.75],['floreiras',2.85,-2.2],['pedestal',-1.7,1.15],['pedestal',1.7,1.15]]],
 i_ferraria:[[['minerio',-3.35,.75],['esmeril',-3.4,-.7],['lingotes',-3.2,-2.2],['armadura',2.0,-2.2],['armadura',2.9,-2.2,1],['armadura',3.8,-2.2],['vagao',-1.55,-2.15]]],
 i_capela:[[['velario',-2.35,2.75],['velario',2.35,2.75],['pia',2.6,-2.55],['candelabro',-2.7,-2.6]]],i_catedral:[[['orgao',-2.9,4.25],['velario',2.5,-3.85],['pia',-1.6,-3.6],['velario',-3.2,-4.0],['floreiras',2.9,4.4]]]};
function decoraInt(n){DEC=[];DECP=[];const V=MOVT[n];if(!V||!M.o)return;M.luz=M.luz.filter(l=>l[3]!=='d');const v=S.volta||{},ch=n+(v.m||'')+(v.x|0);let h=0;for(const c of ch)h=(h*31+c.charCodeAt(0))%9973;const T=V[h%V.length],G=M.g,gw=M.gw,K=M.mask.split('');
 for(const[k,x,y,e]of T){if(y>50)continue;const o=MOVS[k]||DECS[k],a=o[5],b=o[6],X=Math.round(M.o[0]+x*54),Y=Math.round(M.o[1]-y*34.72);DEC.push({k,x:X,y:Y,a,b,o,e:e?-1:1,s:MOVS[k]?'moveis':'decor'});
  if(k!=='peles'&&k!=='gato')for(let j=Math.floor((Y-b)/G);j<=(Y+b*.7)/G;j++)for(let i=Math.floor((X-a)/G);i<=(X+a)/G;i++)if(i>=0&&i<gw&&j>=0&&j*gw+i<K.length)K[j*gw+i]='0';
  const l={fogao:[0,-14,'b'],velario:[0,-26,'l'],caldeirao:[0,-6,'b'],escrivan:[26,-44,'l'],candelabro:[0,-74,'l']}[k];if(l)M.luz.push([X+l[0]*(e?-1:1),Y+l[1],l[2],'d'])}
 M.mask=K.join('')}
{const c0=pedraChao;pedraChao=()=>{if(M.dg&&I.pisos){for(const[o,x,y,v]of DECP){const X=x-(o[2]>>1)-Math.round(cx),Y=y-(o[3]>>1)-Math.round(cy);if(X>VW||Y>VH||X<-o[2]||Y<-o[3])continue;if(v){g.save();g.translate(X+o[2],Y);g.scale(-1,1);g.drawImage(I.pisos,o[0],o[1],o[2],o[3],0,0,o[2],o[3]);g.restore()}else g.drawImage(I.pisos,o[0],o[1],o[2],o[3],X,Y,o[2],o[3])}
  if(I.decor)for(const d of DEC)if(CHAOD[d.k])desDec(d)}else if(M.int&&I.moveis)for(const d of DEC)if(CHAOD[d.k])desDec(d);c0()};
const desDec=d=>{const im=I[d.s||'decor'];if(!im)return;const o=d.o,x=Math.round(d.x-cx),y=Math.round(d.y-cy);if(x<-o[1]||y<-10||x>VW+o[1]||y>VH+o[2])return;if(d.e<0){g.save();g.translate(x,y);g.scale(-1,1);g.drawImage(im,o[0],0,o[1],o[2],-o[3],-o[4],o[1],o[2]);g.restore()}else g.drawImage(im,o[0],0,o[1],o[2],x-o[3],y-o[4],o[1],o[2])};
const s0=segQ;segQ=L=>{s0(L);if(!M.dg&&!M.int||!I.decor)return;for(const d of DEC){if(CHAOD[d.k])continue;const x=d.x-cx,y=d.y-cy;if(x<-200||y<-60||x>VW+200||y>VH+200)continue;L.push([d.y+d.b*.4,7.5,()=>{g.fillStyle='#120c1c4a';g.beginPath();g.ellipse(x+5,y+d.b*.3,d.a*1.02,d.b*.95,0,0,TAU);g.fill();desDec(d)}])}}}
