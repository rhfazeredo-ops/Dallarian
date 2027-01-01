// Corrida: botão acima do joystick. Toca e o herói dispara enquanto a estamina durar; ela acaba rápido e volta sozinha.
const COR_T=3,COR_V=1.55,COR_VOLTA=7,COR_MIN=.25,COR={e:1,on:0,par:0,esp:0,t:0,p:0,R:[],v:-1};   // e = estamina de 0 a 1
const correndo=()=>COR.on&&P.st==='run'&&!montado&&!P.fan;
const velCorre=()=>(correndo()?COR_V:1)*(1+(montado?0:cm('vel')+velIt()));
function paraCorrer(vazia){if(!COR.on)return;COR.on=0;COR.esp=vazia?1:.5;if(vazia){som(150,.22,.07,'sine',.6);$('cr').classList.remove('nao');void $('cr').offsetWidth;$('cr').classList.add('nao')}}
function corre(){if(conv||pausa||P.st==='cai')return;if(COR.on)return paraCorrer();if(montado)return diz('Desça da montaria para correr','#ffd98a');if(P.fan)return;if(COR.e<COR_MIN){$('cr').classList.remove('nao');void $('cr').offsetWidth;$('cr').classList.add('nao');return}COR.on=1;COR.par=0;COR.t=0;som(300,.2,.07,'triangle',2.2)}
function correUpd(dt){
 if(COR.on){
  if(montado||P.fan||P.st==='cai')paraCorrer();
  else if(P.st==='run'){COR.par=0;COR.e-=dt/COR_T;COR.t-=dt;COR.p-=dt;
   if(COR.t<=0){COR.t=.045;COR.R.push({x:P.x,y:P.y,q:4+Math.floor(P.t*19)%8,d:P.d,t:0,t0:P.t})}
   if(COR.p<=0){COR.p=.07;for(let i=0;i<2;i++)FX.push({k:'f',x:P.x-P.mx*10+rnd(-6,6),y:P.y+rnd(-2,3),vx:-P.mx*rnd(20,60),vy:-P.my*rnd(10,30)-rnd(6,22),t:0,m:rnd(.22,.42),c:['#fff6dc','#d8c8a8','#a8957a'],s:3})}
   if(COR.e<=0){COR.e=0;paraCorrer(1)}}
  else if(P.st==='idle'&&(COR.par+=dt)>1.6)paraCorrer()}   // dá tempo de tirar o dedo do botão e pegar o joystick
 else if(COR.esp>0)COR.esp-=dt;else if(COR.e<1)COR.e=Math.min(1,COR.e+dt/COR_VOLTA);
 for(const r of COR.R)r.t+=dt;COR.R=COR.R.filter(r=>r.t<.26);
 const v=Math.round(COR.e*100)+(COR.on?1e3:0)+(montado||P.fan?1e4:0);if(v!==COR.v){COR.v=v;$('be').style.transform=`scaleX(${COR.e})`;const b=$('cr');b.style.setProperty('--s',COR.e*360+'deg');b.classList.toggle('on',!!COR.on);b.classList.toggle('sem',COR.e<COR_MIN&&!COR.on||!!montado||!!P.fan)}}
// rastro de cópias azuladas e riscos de vento, atrás do herói
function desCorre(){
 for(const r of COR.R){const k=1-r.t/.26;if(FL&&fantForma(r,k))continue;g.globalAlpha=.42*k;g.drawImage(ALMA,r.q%14*138,(r.d*2+Math.floor(r.q/14))*138,138,138,Math.round(r.x-cx)-69,Math.round(r.y-cy)-91,138,138)}
 if(correndo()){const m=Math.hypot(P.mx,P.my)||1,a=P.mx/m,b=P.my/m*.82;g.fillStyle='#fff';for(let i=0;i<6;i++){const f=(gt*3.4+i*.37)%1,l=16+i*7%13,o=((i*53)%44)-22,h=12+(i*29)%52,x0=P.x-cx-a*(18+f*46)-b*o,y0=P.y-cy-b*(18+f*46)+a*o*.5-h;g.globalAlpha=.6*Math.sin(f*Math.PI);for(let j=0;j<l;j+=2)g.fillRect(Math.round(x0-a*j),Math.round(y0-b*j),2,2)}}
 g.globalAlpha=1}
document.getElementById('cr').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();corre()});addEventListener('keydown',e=>{if(e.key==='Shift'&&!e.repeat)corre()});
