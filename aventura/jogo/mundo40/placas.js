// Plaquinhas dos serviços: a mesma figura em toda vila, na porta de cada loja, e os mesmos ícones no minimapa e no mapa da área. Folha: placas.png (PLACS em cores.js)
const SERVN={pocao:'Poções',ferreiro:'Ferreiro',artefato:'Artefatos',taverna:'Taverna',mercado:'Comida',estabulo:'Estábulo',grifo:'Viagem de grifo'};
const FERREIROS=['brann','gunnar','gor_durz','tonho'];   // o resto sai do que a pessoa vende
const servDe=k=>{const G=GENTE[k];if(!G)return'';if(G.v)return'grifo';if(FERREIROS.includes(k))return'ferreiro';const L=B.loj[k];if(!L||!L.length)return'';const c={};for(const[a]of L){const t=(B.it[a]||{}).ty;c[t]=(c[t]||0)+1}const t=Object.keys(c).sort((a,b)=>c[b]-c[a])[0];return t==='mount'?'estabulo':t==='cons'?'pocao':t==='art'?'artefato':/tavern|anfitri/i.test(G.t||'')?'taverna':c.cons?'pocao':'mercado'};
// quem mora em cada porta deste mapa: [[x,y,tipo,[pessoas]]]
function portasDe(n){const PO=(B.mapa[n]||{}).portas||{},ct={},o=[];for(const[x,y,t]of M.portas||[]){if(t==='dg'||t==='estabulo')continue;const i=ct[t]=ct[t]||0;ct[t]++;const k=PO[t+i];if(k)o.push([x,y,t,k[1]||[],k[0]])}return o}
function placas(n,np,us){M.srv=[];const V=B.mapa[n]||{};if(M.int||M.dg)return;M.pecas=M.pecas.filter(p=>p[7]!=='placa');
 const poe=(s,x,y,X,Y)=>{const o=PLACS[s];M.pecas.push(pecaV(o,X,Y,Y,'placa','placas'));us.push([X,Y])};
 for(const[x,y,t,L,i]of portasDe(n)){const S_=[...new Set([...L.map(servDe),i==='i_taverna'?'taverna':''].filter(Boolean))].slice(0,2),dx=t==='templo'?118:t==='catedral'?84:62;S_.forEach((s,j)=>{poe(s,x,y,Math.round(j||t==='templo'?x-dx-34:x+dx),Math.round(y+(t==='templo'?6:2)));M.srv.push({x:x+(S_.length>1?(j?-34:34):0),y:y-46,s,L})})}
 for(const[x,y,,k]of ESTAB[n]||[])if(presente(k)){poe('estabulo',x,y,x-150,y+4);M.srv.push({x,y:y-40,s:'estabulo',L:[k]})}
 if(BARRACA[n]){const[,x,y]=BARRACA[n];poe('artefato',x,y,x+118,y+2);M.srv.push({x,y:y-30,s:'artefato',L:['art_'+n]})}
 const E=(ESTAB[n]||[]).map(e=>e[3]);for(const p of np){if(!p.k||p.bicho||p.k.startsWith('art_')||E.includes(p.k))continue;const s=servDe(p.k);if(!s||!V.vila&&s!=='grifo')continue;poe(s,p.x,p.y,Math.round(s==='grifo'?p.x-84:p.x+30),Math.round(p.y-3));M.srv.push({x:p.x,y:p.y-22,s,L:[p.k],p})}}
// ícone redondo no mapa; lado em pixels da tela
function icoServ(h,s,a,b,q){const o=PLACS['i_'+s],i=I.placas;if(!o||!i)return;h.save();h.fillStyle='#120c1a';h.beginPath();h.roundRect(a-q/2-1.6,b-q/2-1.6,q+3.2,q+3.2,q*.22);h.fill();h.beginPath();h.roundRect(a-q/2,b-q/2,q,q,q*.18);h.clip();h.imageSmoothingEnabled=q<o[2];h.imageSmoothingQuality='high';const w=Math.min(o[2],o[3]);h.drawImage(i,o[0]+(o[2]-w)/2,o[1],w,w,a-q/2,b-q/2,q,q);h.restore()}
// missão com quem está dentro das casas: a exclamação aparece na porta
const marcasPorta=()=>{const o=[];if(M.int||M.dg)return o;for(const[x,y,,L]of portasDe(id)){let m=null;for(const k of L)if(GENTE[k]&&presente(k)){const a=marca(k);if(a&&(!m||a[1]!=='#a8a4b4'&&m[1]==='#a8a4b4'))m=a}if(m)o.push([x,y,m])}return o};
