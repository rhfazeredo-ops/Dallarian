// Montarias: folha própria de cada uma (gente/montarias.py), reputação com os povos, conquistas das especiais e vendedores escondidos.
// MTS vem de mts.js (gerado por junta_mts.py): {chave:[célula, colunas, pé, altura da sela]}. Colunas: 8 de corrida e 3 de parado.
const foM=k=>'mt_'+k.replace('redea_','');for(const k in MTS){const[a,b,c]=MTS[k];CEL['mt_'+k]=CEL['mt_'+k+'_f']=[a,b,c]}
for(const k in B.it)if(B.it[k].ty==='mount'){const c=k.replace('redea_','');B.it[k].ic=k;B.ic[k]=['mt/'+c,0,1]}
const qMont=(k,corre,t)=>corre?Math.floor(P.t*17.3)%8:8+[0,1,0,2][Math.floor(t*1.8)%4];
// ---------- reputação: cada povo tem a sua região; missão, chefe final e monstro de lá valem pontos
const REP_NV=[['Estranho',0],['Conhecido',500],['Amigo',2000],['Honrado',5000],['Herói do Povo',10000]];
const POVOS={aldren:{n:'Reino de Aldren',c:'#4a78d8',b:'real_branco',o:'Teobaldo, na Cidade Real, e Rolan, em Ribeira',m:'ribeira cidade porto campos riacho trigais lago cervos floresta pradaria ruinas desfiladeiro costa praia savana pantano bosque dg_minas dg_tecela dg_templo dg_abadia dg_bastilha'},
gor:{n:'Clãs de Gor',c:'#d8483a',b:'gor_negro',o:'Kharn, em Rakk\'Gor',m:'rakkgor outono cemiterio garganta planicie oasis passo_brasas caldeira cinzas dg_arena dg_forja'},
sol:{n:'Elfos do Sol',c:'#f0b040',b:'ave_rubra',m:'folhaurea bosque_dourado salteadores valsanthar mangue dg_palacio'},
lua:{n:'Elfos Lunares',c:'#9a7af0',b:'tigre_negro',m:'lunaria clareira_lua vagalumes vigia_lunar orla_esmeralda dg_observatorio'}};
const REG={};for(const p in POVOS){POVOS[p].m=POVOS[p].m.split(' ').filter(m=>B.mapa[m]);for(const m of POVOS[p].m)REG[m]=p}
const povoQ=q=>REG[(ONDE[q.de]||[])[0]]||REG[q.o.m]||'';{const n={};for(const q of MISS){const p=povoQ(q);if(p)n[p]=(n[p]||0)+1}for(const p in POVOS)POVOS[p].q=Math.max(40,Math.min(170,Math.round(7000/(n[p]||1)/5)*5))}   // todas as missões de um povo dão perto de 7000 pontos
const repDe=p=>(S.rep||{})[p]||0,repNv=p=>{let i=REP_NV.length-1;while(repDe(p)<REP_NV[i][1])i--;return i};
function ganhaRep(p,n,quieto){if(!p||!S.rep)return;const a=repNv(p);S.rep[p]=Math.min(REP_NV[4][1],repDe(p)+n);if(quieto!==1)diz('+'+n+' de reputação: '+POVOS[p].n,POVOS[p].c);const b=repNv(p);if(b>a){recadoP('redea_'+POVOS[p].b,REP_NV[b][0],POVOS[p].n,b>2&&POVOS[p].o?'Montarias novas com '+POVOS[p].o:b===2?'10% de desconto nas lojas deste povo':'Veja em Menu, Reputação');[523,659,784,1046].forEach((f,i)=>setTimeout(()=>som(f,.3,.1,'triangle',1),i*110))}}
// save antigo: conta as missões e dungeons que já foram feitas
function repIni(){if(!S.rep){S.rep={};for(const p in POVOS)S.rep[p]=0;for(const q of MISS)if(feita(q)){const p=povoQ(q);if(p)S.rep[p]+=POVOS[p].q}for(const d in S.st.dg||{})if(REG[d])S.rep[REG[d]]+=150;for(const p in POVOS)S.rep[p]=Math.min(REP_NV[4][1],S.rep[p])}}
const repAbate=m=>{const p=REG[id];if(p)ganhaRep(p,m.fim&&M.dg?150:m.B.ch?40:m.B.el?10:4,m.B.ch?0:1)};
const povoLoja=k=>REG[(ONDE[k]||[])[0]]||'',preco=(k,p)=>{const w=povoLoja(k);return w&&repNv(w)>1?Math.max(1,Math.round(p*(repNv(w)>3?.8:.9))):p};
const repFalta=i=>{const r=(B.it[i]||{}).rep;return r&&repNv(r[0])<r[1]?REP_NV[r[1]][0]+': '+POVOS[r[0]].n:''};
function abreRep(){const c=janela('Reputação');voltaPara(abreMenu);let sel=REG[M.int?S.volta&&S.volta.m:id]||'aldren';const pinta=()=>{c.innerHTML='';const e=el('div','be'),d=el('div','bd rp_');for(const p in POVOS){const v=repDe(p),n=repNv(p),b=bt('',()=>{sel=p;pinta()},'li cq'+(sel===p?' on':'')),x=el('span'),g_=el('i','pg'),u=el('u');const N=REP_NV[n+1];u.style.width=(N?(v-REP_NV[n][1])/(N[1]-REP_NV[n][1])*100:100)+'%';u.style.background=POVOS[p].c;g_.append(u);x.append(el('b','',POVOS[p].n),el('small','',REP_NV[n][0]+(N?' · '+v+' de '+N[1]:'')),g_);b.append(icone('redea_'+POVOS[p].b,42),x);e.append(b)}
 const V=POVOS[sel],n=repNv(sel);d.append(el('b','tt',V.n),el('p','ds','Sobe com missões, dungeons e monstros desta região.'));
 const linha=(k,t,ks)=>{const r=el('div','rr_'+(n>=k?' ok':''));r.append(el('b','',(n>=k?'✔ ':'')+REP_NV[k][0]),el('small','',t));if(ks){const w=el('div','rm_');for(const q of ks)w.append(icone('redea_'+q,40));r.append(w)}d.append(r)};linha(2,'10% de desconto nas lojas');const A={aldren:[['real_negro','real_ruivo'],['real_dourado','real_branco']],gor:[['gor_negro','gor_rubro'],['gor_dourado','gor_claro']]}[sel];if(A)linha(3,'Montarias',A[0]);linha(4,A?'20% de desconto e montarias':'20% de desconto',A&&A[1]);if(V.o)d.append(el('small','','Com '+V.o+'.'));c.append(e,d)};pinta()}
// ---------- montarias de conquista
const MT_CONQ={encouracado:'redea_corcel_ouro',selvagem:'redea_raposa_verde',colossos:'redea_cervo_crepusculo',coracao:'redea_cervo_selvagem',cronicas:'redea_lobo_saber'},MUNDIAIS=Object.keys(MOBS).filter(k=>MOBS[k].ch===3);
{const D16=DG0.filter(d=>!ehRaid(d)),sec=()=>MISS.filter(q=>!q.p&&!/^(hs_|dg)/.test(q.id)&&feita(q)).length;CONQ.push(...[['encouracado','Muralha de Ouro','Vença as '+D16.length+' dungeons de Aldren no Difícil.','Encouraçado',()=>D16.filter(d=>(S.st.dgh||{})[d]).length,D16.length],['selvagem','Amigo da Mata','Termine 150 missões secundárias.','Amigo da Mata',sec,150],['colossos','Caçador de Colossos','Derrote os '+MUNDIAIS.length+' chefes mundiais.','Caçador de Colossos',()=>MUNDIAIS.filter(k=>S.st.ch[k]).length,MUNDIAIS.length],['coracao','Coração do Mundo','Seja Herói do Povo com os 4 povos.','Coração do Mundo',()=>Object.keys(POVOS).filter(p=>repNv(p)>3).length,4]].map(([i,n,d,t,f,m])=>({i,n,d,t,f,m})))}
const dasConq=q=>{for(const c in MT_CONQ)if(S.conq[c]&&!S.mts.includes(MT_CONQ[c])){const k=MT_CONQ[c];S.mts.push(k);S.mt=S.mt||k;setTimeout(()=>recado(k,'Você adquiriu a montaria',semR(B.it[k].n),''),q?3000:2600);botoes();salva()}};
// ---------- como conseguir
const vendeEsc=k=>Object.keys(B.loj).find(n=>n.startsWith('hr_')&&B.loj[n].some(z=>z[0]===k));
const comoHaras=k=>{const c=Object.keys(MT_CONQ).find(c=>MT_CONQ[c]===k),v=vendeEsc(k),r=B.it[k].rep;if(c&&k!=='redea_lobo_saber'){const q=CONQ.find(q=>q.i===c);return'Conquista '+q.n+': '+q.d+' ('+Math.min(q.f(),q.m)+'/'+q.m+')'}if(v&&!presente(v))return'Um vendedor escondido, longe das vilas. Ajude quem você encontrar no meio do caminho.';if(r)return'Reputação '+REP_NV[r[1]][0]+' com '+POVOS[r[0]].n+'. À venda com '+POVOS[r[0]].o+', por '+moeda(B.loj[r[0]==='gor'?'kharn':'cid_cavalos'].find(z=>z[0]===k)[1])+'.';return''};

// recado de reputação: usa o desenho do cavalo do povo, sem tratar como montaria
function recadoP(k,a,b,c){B.it.rp_={n:b,ic:B.it[k].ic,q:'r'};recado('rp_',a,b,c)}
