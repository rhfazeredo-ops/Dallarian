// Vendedor ambulante: raro, aparece num mapa qualquer e atravessa a estrada de ponta a ponta, devagar. Vende as poções do nível do herói e 2 ou 3 artefatos do nível dele.
GENTE.ambulante={n:'Zé Mochila',t:'Vendedor ambulante',hi:'Trago o mundo nas costas, e o preço é de amigo! Escolhe logo, que a estrada não espera.',b:'ambulante'};
{let AMB=null,mapa='',T=0,desc=0,cam=null;const CAMS={};
// caminho pelo meio da estrada, da entrada mais comprida até a outra ponta
const caminho=()=>{if(CAMS[id]!==undefined)return CAMS[id];CAMS[id]=null;const w=M.ruaw,R=M.rua;if(!R||M.int||M.dg)return null;const h=Math.floor(R.length/w),N=w*h,V=new Uint8Array(N);
 for(let i=0;i<N;i++)if(R[i]==='1'&&livre((i%w)*32+16,(i/w|0)*32+16))V[i]=1;
 // distância até a beira: quanto mais no meio, mais barato
 const D=new Uint8Array(N);let F=[];for(let i=0;i<N;i++)if(V[i]){const x=i%w,y=i/w|0;if((x>0&&!V[i-1])||(x<w-1&&!V[i+1])||(y>0&&!V[i-w])||(y<h-1&&!V[i+w])){D[i]=1;F.push(i)}}
 for(let a=0;a<F.length;a++){const i=F[a];for(const s of[1,-1,w,-w]){const j=i+s;if(j>=0&&j<N&&V[j]&&!D[j]){D[j]=Math.min(9,D[i]+1);F.push(j)}}}
 const anda=(o)=>{const C=new Float32Array(N).fill(1e9),A=new Int32Array(N).fill(-1),B_=[];C[o]=0;const poe=(i,c)=>{const b=Math.floor(c);(B_[b]=B_[b]||[]).push(i)};poe(o,0);let fim=o;
  for(let b=0;b<B_.length;b++)for(const i of B_[b]||[]){if(Math.floor(C[i])!==b)continue;fim=i;const x=i%w,y=i/w|0;for(const[u,v,k]of[[1,0,1],[-1,0,1],[0,1,1],[0,-1,1],[1,1,1.42],[1,-1,1.42],[-1,1,1.42],[-1,-1,1.42]]){const X=x+u,Y=y+v,j=Y*w+X;if(X<0||Y<0||X>=w||Y>=h||!V[j]||(u&&v&&(!V[y*w+X]||!V[Y*w+x])))continue;const c=C[i]+k*(1+(D[j]<2?4:D[j]<3?1.2:0));if(c<C[j]-.01){C[j]=c;A[j]=i;poe(j,c)}}}return{C,A,fim}};
 const S_=(M.saidas||[]).filter(s=>s.para&&s.para[0]!=='@').map(s=>{const x=(s.r[0]+s.r[2])/2,y=(s.r[1]+s.r[3])/2;let b=-1,m=1e9;for(let i=0;i<N;i++)if(V[i]){const q=Math.hypot((i%w)*32+16-x,(i/w|0)*32+16-y);if(q<m){m=q;b=i}}return m<260?b:-1}).filter(i=>i>=0);
 let o=S_[0];if(o===undefined){const i=V.indexOf(1);if(i<0)return null;o=anda(i).fim}
 const r=anda(o);let f=r.fim,mx=0;for(const s of S_)if(r.C[s]<1e8&&r.C[s]>mx){mx=r.C[s];f=s}if(mx<34)f=r.fim;const L=[];for(let i=f;i>=0;i=r.A[i])L.push([(i%w)*32+16,(i/w|0)*32+16]);if(L.length<26)return null;
 const q=L.map((p,i)=>{let a=0,b=0,n=0;for(let k=Math.max(0,i-3);k<=Math.min(L.length-1,i+3);k++){a+=L[k][0];b+=L[k][1];n++}return[a/n,b/n]});return CAMS[id]=q.filter((p,i)=>i%2===0||i===q.length-1)};
const estoque=()=>{const L=S.lv,p=[1,2,3,4,5].filter(n=>B.it['pocao'+(n>1?n:'')].rq<=L).slice(-2),PR=[0,25,120,400,900,1800],l=[];for(const n of p.reverse()){l.push(['pocao'+(n>1?n:''),PR[n]]);l.push(['mana'+n,PR[n]])}
 // artefatos: até o nível do herói; os de 60 para cima só em Morgélia
 const mg=(B.mapa[id]||{}).mg,A=(mg&&L>=60?ARTG:ARTS).filter(a=>a[1]<=L+1&&B.it[a[0]].se),mxn=Math.max(...A.map(a=>a[1]),1),C=A.filter(a=>a[1]>=mxn-9&&!S.eq.includes(a[0]));C.sort(()=>Math.random()-.5);C.sort((a,b)=>(a[2]==='e')-(b[2]==='e'));
 for(const a of C.slice(0,2+(Math.random()<.5))){const it=B.it[a[0]];l.push([a[0],Math.round((it.pr||it.se*21)*.9)])}return l};
window.poeAmb=async()=>{const m=id,C=caminho();if(!C||AMB)return 0;const b=await folha('ambulante');if(id!==m||AMB)return 0;let L=Math.random()<.5?C.slice():C.slice().reverse();B.loj.ambulante=estoque();
 const n={k:'ambulante',amb:1,x:L[0][0],y:L[0][1],r:0,t:0,d:0,olha:0,an:0,sp:b,L,i:0,sai:0};AMB=n;NP.push(n);cam=L;desc=600;diz('Um vendedor ambulante está passando pela estrada!','#ffd98a');som(520,.12,.08,'triangle',1.5);return 1};
window.ambAnda=(n,dt)=>{n.an=0;if(n.olha>0||conv||JAN||dist(n,P)<64)return;const p=n.L[n.i+1];if(!p){NP=NP.filter(z=>z!==n);AMB=null;if(dist(n,P)<700)for(let i=0;i<14;i++)pt(n.x+rnd(-12,12),n.y,rnd(0,50),'#fff2c0',30);return}
 const a=p[0]-n.x,b=p[1]-n.y,q=Math.hypot(a,b);if(q<3){n.i++;n.an=1;return}n.t-=dt*[0,.24,.4,.24][n.d%4];n.x+=a/q*30*dt;n.y+=b/q*30*dt;n.an=1;const d=dirDe(a,b);if(d!==n.d){n.gd=(n.gd||0)+dt;if(n.gd>.25){n.d=d;n.gd=0}}else n.gd=0};
window.ambUpd=dt=>{desc-=dt;if(mapa!==id){mapa=id;AMB=null;T=rnd(8,30);cam=null}if(AMB&&!NP.includes(AMB))AMB=null;if(AMB||desc>0||M.int||M.dg||P.fan||VOO)return;T-=dt;if(T<=0){T=60;if(Math.random()<.13)poeAmb()}};
// ícone: mochilão com o cobertor vermelho enrolado em cima
const DES=['..rrrrrr..','.rRRRRRRr.','.rRRRRRRr.','.mmmmmmmm.','mMMMMMMMMm','mMccMMccMm','mMMMMMMMMm','mMyMMMMyMm','mMMMMMMMMm','.mmmmmmmm.'],COR={r:'#8e2230',R:'#e0483c',m:'#5e3520',M:'#b87840',c:'#f2dfa4',y:'#ffd23a'};
window.ambIco=(h,pr,t,w,al)=>{if(!AMB)return;const[a,b]=pr(AMB.x,AMB.y-10);if(a<-t||b<-t||a>w+t||b>al+t)return;h.save();const p=1+.08*Math.sin(gt*4),r=t*.62*p;h.fillStyle='#120c1a';h.beginPath();h.arc(a,b,r+t*.11,0,TAU);h.fill();h.fillStyle='#8fe08a';h.beginPath();h.arc(a,b,r,0,TAU);h.fill();const e=t*.88/10*p;for(let j=0;j<10;j++)for(let i=0;i<10;i++){const c=COR[DES[j][i]];if(c){h.fillStyle=c;h.fillRect(a+(i-5)*e,b+(j-5)*e,e+.4,e+.4)}}h.restore()}}
