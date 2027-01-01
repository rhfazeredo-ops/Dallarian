// Ícones novos em 3D (feitos em aventura40/icones): folha antiga -> posições que já têm desenho novo em img/ic/<folha>_<posição>.webp. Gerado por leva.py
const IC3={"hab2":[18,19,20,21,22,23]};
const ic3=(f,i)=>IC3[f]&&IC3[f].includes(i)?`../img/ic/${f}_${i}.webp`:null;
// <i> de um ícone: usa o novo quando existe, senão recorta a folha antiga
const ic3E=([f,i,n],s)=>{const e=document.createElement('i'),u=ic3(f,i);e.className='ic'+(u?' n3':'');e.style.cssText=`width:${s}px;height:${s}px;`+(u?`background:url(${u}${vq}) center/contain no-repeat`:`background-image:url(../img/${f}.png${vq});background-size:${n*s}px ${s}px;background-position:-${i*s}px 0`);return e};
const icN=(n,s)=>{const e=document.createElement('i');e.className='ic n3';e.style.cssText=`width:${s}px;height:${s}px;background:url(../img/ic/${n}.webp${vq}) center/contain no-repeat`;return e};
