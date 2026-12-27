// Equilíbrio do jogo (27/dez/2026). Tudo que regula força mora aqui; os números saíram do simulador em aventura40/equilibrio.
// 1) Artefatos: cada raridade tem uma faixa de poder. Os que eram fortes demais (ou fracos demais) para o nível vêm para perto dela, sem perder o jeito (vida, dano ou mana).
const bDano=l=>18+5*(l-1)+2.2*l,bVida=l=>100+24*(l-1),bMana=l=>60+7*(l-1);   // atributos do herói sem nada, por nível
const forcaIt=(i,l=i.rq||1)=>(i.dm||0)/bDano(l)+.6*(i.hp||0)/bVida(l)+.2*(i.mp||0)/bMana(l);
{const ALVO={c:.05,u:.085,r:.125,e:.165,l:.2},MED={c:.059,u:.099,r:.177,e:.25,l:.24};
 for(const k in B.it){const i=B.it[k];if(i.ty!=='art')continue;const f=forcaIt(i);if(!f)continue;const extra=/^mg_r_/.test(k)?1.12:/_h_\d$/.test(k)?1.06:1,q=ALVO[i.q]*extra*lim_(Math.pow(f/MED[i.q],.35),.8,1.2)/f;for(const a of['hp','dm','mp'])if(i[a])i[a]=Math.max(1,Math.round(i[a]*q))}
 // conjuntos: o bônus completo vale um artefato e meio (dois no Difícil)
 for(const s in B.conj){const c=B.conj[s],p=Object.values(B.it).find(i=>i.st===s);if(!p)continue;const l=p.rq||1,F=b=>(b.dmg||0)/bDano(l)+.6*(b.hp||0)/bVida(l)+.2*(b.mp||0)/bMana(l),t=Object.values(c.b).reduce((a,b)=>a+F(b),0),alvo=/_h$/.test(s)?.34:s==='nyxaros'?.38:.25,q=Math.min(1,alvo/t);for(const n in c.b)for(const a in c.b[n])c.b[n][a]=Math.max(1,Math.round(c.b[n][a]*q))}}
function lim_(v,a,b){return Math.max(a,Math.min(b,v))}
// 2) Poções: curavam a vida inteira; agora ajudam, mas não ganham a luta sozinhas
for(const[k,v]of[['pocao',.4],['pocao2',.42],['pocao3',.45],['pocao4',.48],['pocao5',.5]]){B.it[k].cu=v;B.it[k].d='Recupera '+Math.round(v*100)+'% da vida na hora. Depois de uma poção, espere 18 s para tomar outra.'}
const CDPOC=18;
// 3) Heróis: dano e resistência de cada classe
const CLD={paladino:1.12,xama:0.92,druida:0.9,orc:1.05,arqueiro:1,paladina:1.15,arcano:0.97,sacerdotisa:1.05,maga:1,gelo:0.9,feral:1.12,bruxo:1.04},CLR={paladino:1,xama:1,druida:1,orc:1,arqueiro:0.68,paladina:0.95,arcano:0.76,sacerdotisa:1,maga:0.84,gelo:0.88,feral:0.77,bruxo:1};
// 4) Monstros: vida e dano por nível e tipo. n comum, e feroz, m chefe de sala ou de mapa pequeno, f chefe final de dungeon, r guardião de raid, R chefe final de raid, w chefe mundial
const curva=(P,l)=>{for(let i=1;i<P.length;i++)if(l<=P[i][0]){const[a,x]=P[i-1],[b,y]=P[i];return x+(y-x)*Math.max(0,(l-a)/(b-a))}return P[P.length-1][1]};
const MVD={n:[[1,1],[4,1.15],[8,1.6],[14,2.3],[60,2.3],[80,2.1]],e:[[1,1],[4,1.3],[8,2],[14,2.8],[60,2.8],[80,2.5]],m:[[1,1],[4,1.4],[8,2],[20,3.6],[60,3.6],[80,2.6]],f:[[1,1.8],[8,2.4],[14,3.3],[20,4.9],[40,6],[60,5],[80,2.8]],r:[[60,4.2],[80,4.2]],R:[[60,7.5],[80,6.5]],w:[[30,6],[60,6],[80,5]]},MDN={n:[[1,1],[5,1],[14,1.5],[30,2],[80,2]],e:[[1,1],[5,1.1],[14,1.6],[80,1.8]],m:[[1,1],[80,1.1]],f:[[1,1],[14,0.93],[20,1.05],[40,1.15],[60,1],[80,1]],r:[[60,1.15],[80,1.15]],R:[[60,1.25],[80,1.35]],w:[[30,1.2],[80,1.15]]};
const tipoMob=(k,Q,m,el)=>Q.ch===3?'w':/^(rdb_nyxaros|dgb_vharen|dgb_coroa|dgb_homem)$/.test(k)?'R':/^rdb_|^dgb_(ysmere|malvek|hroth|elyra)$/.test(k)?'r':m.fim||/^dgb_/.test(k)?'f':Q.ch?'m':el?'e':'n';
const DIFV=1.6,DIFD=1.4;   // Difícil
