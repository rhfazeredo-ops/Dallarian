// Regra do dono: em toda skin Carmesim as magias saem em vermelho vivo; em toda skin Estelar, em azul-marinho vivo.
// Vale sozinho para qualquer herói: basta a skin estar em SKIN_CONQ como 'raid' (Carmesim) ou 'estelar'. Só mexe nas magias do herói: monstros, chão e roupa ficam como são.
// Carrega antes do motor.js. Troca a matiz de tudo o que as funções de efeito desenham (cor, folha de quadros e partículas).
const COR_SK={raid:[356,.9],estelar:[213,.97]};
// skins de fragmento com cor própria nas magias
const COR_ART={paladina_eclipse:[284,.8],sacerdotisa_cristal:[318,.84]};
let CSK=null,CSN=0;const CSM=new Map();let CSI=new WeakMap();
const csHsl=(r,v,b)=>{r/=255;v/=255;b/=255;const M=Math.max(r,v,b),m=Math.min(r,v,b),l=(M+m)/2,d=M-m;return[d?d/(1-Math.abs(2*l-1)):0,l]},
csCor=(r,v,b)=>{const[s,l]=csHsl(r,v,b);if(s<.3||l>.985)return[r,v,b];const S=Math.max(.92,s),L=l>.95?l:l*(CSK[1]+(1-CSK[1])*Math.max(0,(l-.72)/.23)),c=(1-Math.abs(2*L-1))*S,h=CSK[0]/60,x=c*(1-Math.abs(h%2-1)),m=L-c/2,q=h<4?[0,x,c]:h<5?[x,0,c]:[c,0,x];return q.map(z=>Math.round((z+m)*255))},
// texto de cor (#rgb, #rrggbb, #rrggbbaa, rgb(), rgba()) -> mesma cor na matiz da skin
csTx=t=>{if(typeof t!=='string')return t;let o=CSM.get(t);if(o)return o;let r,a='';const h=/^#([0-9a-f]{3,8})$/i.exec(t),q=/^rgba?\(([^)]+)\)$/.exec(t);if(h){const z=h[1].length<5?[...h[1]].map(c=>c+c).join(''):h[1];r=[0,2,4].map(i=>parseInt(z.slice(i,i+2),16));if(z.length>6)a=parseInt(z.slice(6),16)/255}else if(q){const z=q[1].split(',').map(Number);r=z.slice(0,3);if(z.length>3)a=z[3]}else return t;r=csCor(...r);o=a===''?`rgb(${r})`:`rgba(${r},${a})`;if(CSM.size<900)CSM.set(t,o);return o},
csAny=c=>Array.isArray(c)?c.map(csTx):csTx(c),
csImg=im=>{let o=CSI.get(im);if(o)return o;const w=im.width,h=im.height;if(!w||!h)return im;const a=document.createElement('canvas');a.width=w;a.height=h;const k=a.getContext('2d',{willReadFrequently:true});k.drawImage(im,0,0);const d=k.getImageData(0,0,w,h),p=d.data,T=new Map();for(let i=0;i<p.length;i+=4){if(!p[i+3])continue;const c=p[i]<<16|p[i+1]<<8|p[i+2];let n=T.get(c);if(n===undefined){const z=csCor(p[i],p[i+1],p[i+2]);n=z[0]<<16|z[1]<<8|z[2];T.set(c,n)}p[i]=n>>16;p[i+1]=n>>8&255;p[i+2]=n&255}k.putImageData(d,0,0);CSI.set(im,a);return a};
// liga o pincel que troca as cores (uma vez só, na primeira skin que precisar)
let csPronto=0;function csPincel(){if(csPronto)return;csPronto=1;const K=CanvasRenderingContext2D.prototype;for(const n of['fillStyle','strokeStyle']){const D=Object.getOwnPropertyDescriptor(K,n);Object.defineProperty(g,n,{configurable:true,get(){return D.get.call(this)},set(v){D.set.call(this,CSN&&CSK?csTx(v):v)}})}const di=K.drawImage;g.drawImage=function(im,...r){return di.call(this,CSN&&CSK&&!csHeroi(im)?csImg(im):im,...r)}}
const csHeroi=im=>im===I[SP()]||im===I[SP()+'_hab']||im===window.ALMA;
const csPinta=f=>function(...a){if(!CSK)return f.apply(this,a);CSN++;try{return f.apply(this,a)}finally{CSN--}},csFaz=f=>function(...a){if(!CSK)return f.apply(this,a);const n=FX.length,l=FX,r=f.apply(this,a);if(FX===l)for(let i=n;i<FX.length;i++)FX[i].c=csAny(FX[i].c);return r};
desHabAr=csPinta(desHabAr);desHabChao=csPinta(desHabChao);leaoLuz=csPinta(leaoLuz);asas=csPinta(asas);quadroFx=csPinta(quadroFx);
habEfeito=csFaz(habEfeito);habAtk=csFaz(habAtk);habUpd=csFaz(habUpd);habComeca=csFaz(habComeca);magia1=csFaz(magia1);if(tiroBase)tiroBase=csFaz(tiroBase);aoAcertar=csFaz(aoAcertar);
const vesteCS=veste;veste=async()=>{await vesteCS();const c=COR_SK[SKIN_CONQ[HEROI.art[roupa()]]]||COR_ART[HEROI.art[roupa()]]||null;if(c!==CSK){CSK=c;CSM.clear();CSI=new WeakMap()}if(CSK){csPincel();for(const n of['fx_kz','fx_pal','asas_luz','martelo_luz','leao_g'])if(I[n])csImg(I[n])}};
