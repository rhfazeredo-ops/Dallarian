// O que é da missão tem de gritar "sou da missão": coluna de luz, aro girando no chão, purpurina subindo e um símbolo flutuando.
// Vale para tudo que se examina (inspect) e para o que se colhe (EV com missão).
{const LUPA=['..4444...','.4wwww4..','4wbbbbw4.','4wbwbbw4.','4wbbbbw4.','4wbbbbw4.','.4wwww44.','..444444c','......4cc','.......44'],MAO=['...44....','..4ww444.','..4ww4w44','..4ww4w4w','444wwwwww','4w4wwwwww','4wwwwwwww','.4wwwwww4','..4wwww4.','...4444..'];
const simb=(L,x,y,c,e)=>{const m={4:'#1a0f1c',w:'#fff8e0',b:'#9fdcff',c};for(let j=0;j<L.length;j++)for(let i=0;i<9;i++){const k=m[L[j][i]];if(k){g.fillStyle=k;g.fillRect(x+(i-4)*e,y+j*e,e,e)}}};
let L=[];const junta=()=>{L=[];const ve=(x,y)=>x>cx-60&&y>cy-20&&x<cx+VW+60&&y<cy+VH+130;
 for(const q of MISS)if(q.o.px&&q.o.m===id){const e=est(q);if(!e||e.s!=='a'||pronta(q))continue;for(const i in q.o.px){const p=q.o.px[i];if(p&&!(e.v||[]).includes(+i)&&ve(p[0],p[1]))L.push([p[0],p[1],corQ(q),LUPA,1,Math.max(46,altP(q,+i)+24)])}}
 for(const e of EV)if(e.q&&e.t<=0&&ve(e.x,e.y)){const s=est(e.q);if(s&&s.s==='a'&&!pronta(e.q))L.push([e.x,e.y,corQ(e.q),MAO,.72])}};
const cla=c=>[1,3,5].map(i=>(parseInt(c.slice(i,i+2),16)+255*1.2)/2.2|0).join();const rgb=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)).join();
const c0=pedraChao;pedraChao=()=>{c0();junta();for(const[x_,y_,c,,k]of L){const x=x_-cx,y=y_-cy,C=rgb(c),b=.5+.5*Math.sin(gt*3.2+x_);g.save();g.translate(x,y);g.scale(1,.62);
  const q=g.createRadialGradient(0,0,3,0,0,34*k);q.addColorStop(0,`rgba(${C},${.26+.1*b})`);q.addColorStop(.6,`rgba(${C},.10)`);q.addColorStop(1,`rgba(${C},0)`);g.fillStyle=q;g.fillRect(-46,-46,92,92);
  g.globalAlpha=.55+.2*b;g.lineWidth=2;g.strokeStyle=c;g.setLineDash([8*k,8*k]);g.lineDashOffset=-gt*9;g.beginPath();g.arc(0,0,(21+b)*k,0,TAU);g.stroke();g.setLineDash([]);
  g.restore();g.globalAlpha=1}};
const a0=pedraAr;pedraAr=()=>{a0();for(const[x_,y_,c,D,k]of L){const x=Math.round(x_-cx),y=Math.round(y_-cy),C=cla(c),H=64*k,q=g.createLinearGradient(0,y-H,0,y);q.addColorStop(0,`rgba(${C},0)`);q.addColorStop(.75,`rgba(${C},.10)`);q.addColorStop(1,`rgba(${C},.2)`);g.fillStyle=q;const w=Math.round((9+1*Math.sin(gt*2.4+x_))*k);g.fillRect(x-w,y-H,w*2,H);g.fillRect(x-(w>>1),y-H,w,H);
  for(let i=0;i<7;i++){const f=(gt*(.32+.05*(i%4))+i*.137+x_*.01)%1,a=i*2.399+gt*.5,u=Math.round(x+Math.cos(a)*(17-6*f)*k),v=Math.round(y+Math.sin(a)*8*k-f*H*1.05),s=i%4?2:3;g.globalAlpha=(f<.12?f/.12:1-f*f)*.85;g.fillStyle=i%3?c:'#fffbe6';if(s===3){g.fillRect(u-1,v,3,1);g.fillRect(u,v-1,1,3);if(f>.2&&f<.5){g.fillRect(u-3,v,7,1);g.fillRect(u,v-3,1,7)}}else g.fillRect(u,v,s,s)}
  g.globalAlpha=1}};
// o símbolo entra depois da luz, senão fica lavado
window.pistaSimb=()=>{g.globalAlpha=1;g.globalCompositeOperation='source-over';for(const[x_,y_,c,D,k,al]of L){const l=Math.hypot(P.x-x_,P.y-y_);if(l>170)continue;g.globalAlpha=Math.min(1,(170-l)/50);simb(D,Math.round(x_-cx),Math.round(y_-cy-(al||46)+Math.sin(gt*2.4+x_)*3),c,2)}g.globalAlpha=1}}
