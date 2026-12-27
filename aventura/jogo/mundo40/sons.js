// Sons de combate: tocam pedaços de ../audio/sfx.ogg (feito por sons.py; SFX_I diz onde cada um começa). Cada arma e cada elemento tem o seu; três variações e afinação sorteada para não cansar.
let SFXE=0,SFXB=null,SFXD=null,SFXM=null,SFXN=0;const SFXU={};
fetch('../audio/sfx.'+(window.EH_IOS?'mp3':'ogg')+vq).then(r=>r.ok?r.arrayBuffer():0).then(b=>{SFXD=b;sfxAbre()}).catch(()=>{});
function sfxAbre(){if(!ac||SFXM&&SFXM.context===ac&&(SFXB||!SFXD))return;if(!SFXM){SFXM=ac.createGain();SFXM.gain.value=.62;const c=ac.createDynamicsCompressor();c.threshold.value=-16;c.ratio.value=5;c.attack.value=.003;c.release.value=.16;SFXM.connect(c).connect(ac.destination)}
 if(SFXD){const d=SFXD;SFXD=null;ac.decodeAudioData(d,b=>{SFXB=b;if(window.EH_IOS){const p=b.getChannelData(0);let i=0;while(i<p.length&&Math.abs(p[i])<.05)i++;const e=i/b.sampleRate-0.1190;SFXE=e>0&&e<.2?e:0}},()=>{})}}
// n: nome (sem o número da variação); v volume, q velocidade/afinação, w atraso, x/y lugar no mapa (some com a distância), g intervalo mínimo entre dois iguais
function sfx(n,{v=1,q=1,w=0,x,y,g=.045,j=.05}={}){if(!PAU[1]||!ac||ac.state!=='running'||!SFXB)return;const t=ac.currentTime;if(t+w-(SFXU[n]||-9)<g||SFXN>18)return;let k=n;if(!SFX_I[k]){k=n+Math.floor(Math.random()*3);if(!SFX_I[k])return}SFXU[n]=t+w;
 let pan=0;if(x!==undefined){const dx=x-P.x,d=Math.hypot(dx,(y-P.y)*1.25);v*=Math.max(0,1-d/620);pan=Math.max(-.6,Math.min(.6,dx/420));if(v<.03)return}
 const o=ac.createBufferSource(),a=ac.createGain(),[i,d]=SFX_I[k];o.buffer=SFXB;o.playbackRate.value=q*(1+(Math.random()*2-1)*j);a.gain.value=v;o.connect(a);if(pan&&ac.createStereoPanner){const s=ac.createStereoPanner();s.pan.value=pan;a.connect(s).connect(SFXM)}else a.connect(SFXM);SFXN++;o.onended=()=>{SFXN--};o.start(t+w,i+SFXE,d)}
// herói: [golpe no ar, acerto, elemento das magias, acerto das magias]
const [SOG,SOA,SOE,SOM_M]={paladino:['martelo','h_martelo','luz','h_luz'],paladina:['espada','h_espada','luz','h_luz'],orc:['machado','h_machado','guerra','h_machado'],xama:['garras','h_garras','raio','h_raio'],feral:['garras','h_garras','fera','h_garras'],arqueiro:['arco','h_arco','vento','h_arco'],druida:['t_folha','h_folha','folha','h_folha'],arcano:['t_arcano','h_arcano','arcano','h_arcano'],sacerdotisa:['t_luz','h_luz','luz','h_luz'],maga:['t_fogo','h_fogo','fogo','h_fogo'],gelo:['t_gelo','h_gelo','gelo','h_gelo'],bruxo:['t_sombra','h_sombra','sombra','h_sombra']}[CLASSE],SCORPO=/^(martelo|espada|machado|garras)$/.test(SOG);
// ao apertar o botão: arma de mão já corta o ar (o pico cai junto com o acerto); quem atira solta o som quando o tiro sai
function somGolpe(b){if(!b){if(SCORPO)sfx(SOG,{w:.13,g:.12,q:FL&&P.forma?.86:1});else sfx('ar',{v:.4,g:.12})}else sfx('ar',{v:.8,q:.85,g:.1})}
function somAcerto(m,cr){const n=P.s===0&&P.st==='atk'||!P.s?SOA:SOM_M;sfx(n,{x:m.x,y:m.y,v:cr?1.15:.95,g:.055,j:.08});if(cr)sfx('critico',{x:m.x,y:m.y,v:.8,g:.12})}
// os efeitos dos heróis pediam bipes (frequência, duração, volume, onda); aqui cada pedido vira um som do elemento dele, no mesmo instante
function som_(f,d,v,k='square',q=.5){const vol=Math.max(.35,Math.min(1.15,v/.13)),base=P.st==='atk'&&P.s===0;
 if(k==='square'){if(f<=150||d>=.3)return sfx('b_'+SOE,{v:vol*.85,q:f<80?.88:1.05,g:.09});return sfx(SOM_M,{v:vol*.5,g:.07})}
 if(base&&!SCORPO&&d<=.45)return sfx(SOG,{g:.05});
 if(k==='sawtooth'){if(d>=.28)return sfx('c_'+SOE,{v:vol*.9,q:d>.8?.8:1.05,g:.09});return sfx(SOM_M,{v:vol*.45,g:.07})}
 if(f<=250)return d>=.28?sfx('c_'+SOE,{v:vol*.8,q:d>.8?.78:1,g:.09}):sfx('ar',{v:vol*.8,g:.07});
 let r=f/523;while(r>2.1)r/=2;sfx('n_'+SOE,{v:vol*.9,q:r,j:.004,g:.03})}
