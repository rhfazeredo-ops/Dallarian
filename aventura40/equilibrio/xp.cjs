const B=JSON.parse(require('fs').readFileSync('/tmp/B.json'));const Q=B.miss.slice().sort((a,b)=>a.lv-b.lv);
const ant={nec:l=>90*l*(1+l/40),pr:(q,l)=>(70+30*q.lv)*(q.p?1.5:1)};
const novo={nec:l=>90*l*(1+l/40)*Math.min(NM,1+(l-1)*.07),pr:(q,l)=>{const d=l-q.lv;return(70+30*q.lv)*(q.p?1.5:1)*Math.max(.1,d<=3?1:1-(d-3)*.15)}};
const NM=+process.argv[2]||1.6;
for(const[n,M]of[['antes',ant],['novo',novo]])for(const fr of[.35,.6,.9]){let l=1,x=0,o='';let prox=5,s=7;const g=v=>{x+=v;while(l<80&&x>=M.nec(l)){x-=M.nec(l);l++}};for(const q of Q){while(q.lv>=prox){o+=` ${prox}:${l}`;prox+=prox<10?5:10}s=(s*16807)%2147483647;if(!q.p&&s/2147483647>fr)continue;if(l<q.lv-2){let k=0;while(l<q.lv-2){g(12+6*q.lv);k++}o+=`(+${k}m)`}g(M.pr(q,l));const df=l-q.lv,k=(q.o.k==='kill'||q.o.k==='loot'?q.o.n*1.5:3);g(k*(12+6*q.lv)*(df>7?.1:df>4?.5:1))}o+=` 80:${l}`;console.log(n,fr,'nivel do heroi ao chegar em missoes de nivel',o)}
