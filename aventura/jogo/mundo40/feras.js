// Monstros em low poly liso (mobs5). Uma folha por monstro (pv_m_<nome>.webp) com o NÚMERO da cor de cada ponto; feras_t.js traz a paleta, a classe de cada cor
// (pelo, claro, olho...) e o lugar de cada quadro. Ordem dos quadros: 11 colunas (andar 6, golpe 4, caído 1), 4 de parado (_i) e 6 de habilidade de chefe (_h), cada um em 8 direções.
const pmCor=(b,c)=>{const T=FRT[b],o=c||{};return T.n.map((k,i)=>o[k]||T.c[i])};
const pmBase=n=>{const b=n.split('|')[0];if(FRT[b])return[b,0];const m=/^(.+)_([ihf])$/.exec(b);return m&&FRT[m[1]]&&(m[2]==='f')===!!FRT[m[1]].m?[m[1],m[2]==='h'?15:11,'_'+m[2]]:null};
const pmTem=n=>{const r=pmBase(n);return!!r&&!(r[1]===15&&!FRT[r[0]].h)};
{const f1=folha1;folha1=async(b,c)=>{if(!pmTem(b))return f1(b,c);const k=chaveCor(b,c);if(I[k])return k;const[m,s,sf]=pmBase(b),f=await pvFolha('m_'+m,FRT[m].g);
  const L=Object.keys(PVD);if(L.length>6){const U=new Set(Object.keys(I).map(n=>I[n]&&I[n].pv&&(I[n].pm?'m_'+I[n].pv:I[n].pv)).filter(Boolean));for(const n of L)if(n!=='m_'+m&&!U.has(n))delete PVD[n]}
  const T=FRT[m];if(!T.P){const t=atob(T.p),n=t.length/5;T.P=[...Array(n)].map((_,i)=>[0,1,2,3,4].map(j=>t.charCodeAt(i*5+j)))}
  const C=pmCor(m,c),pal=new Uint32Array(256);T.P.forEach((p,i)=>{if(!i)return;const q=C[p[4]],v=j=>Math.min(255,Math.round(q[j]*p[j]/195));pal[i]=((p[3]<<24)|(v(2)<<16)|(v(1)<<8)|v(0))>>>0});
  I[k]={pv:m,pm:1,s,sf:sf||'',k:chaveCor(m,c),f,pal,width:1,height:1};return k}}
// quadros já pintados: os mais recentes, até 40 MB
const PMQ=new Map();let pmN=0;const pmLimpa=()=>{while(pmN>1e7&&PMQ.size>4){const v=PMQ.keys().next().value,z=PMQ.get(v);pmN-=z.width*z.height;z.width=z.height=0;PMQ.delete(v)}};
const pmLugar=(i,col,d)=>{const q=FRT[i.pv].q,o=((i.s+col)*8+d)*6;return q[o+2]?q.slice(o,o+6):null};
const pmQuadro=(s,col,d,br)=>{const k=s.k+'/'+(s.s+col)+'_'+d+(br||'');let c=PMQ.get(k);if(c){PMQ.delete(k);PMQ.set(k,c);return c}const q=pmLugar(s,col,d);if(!q)return null;const[x,y,w,h]=q;c=document.createElement('canvas');c.width=w;c.height=h;const g_=c.getContext('2d'),e=g_.createImageData(w,h),a=new Uint32Array(e.data.buffer),X=s.f.ix,W=s.f.w,P_=s.pal,b=br?0xffffff:0;
 for(let j=0,o=0;j<h;j++){let i=(y+j)*W+x;for(let u=0;u<w;u++)a[o++]=P_[X[i++]]|b}g_.putImageData(e,0,0);PMQ.set(k,c);pmN+=w*h;pmLimpa();return c};
{const K=CanvasRenderingContext2D.prototype,f=K.drawImage;K.drawImage=function(i,a,b,c,d,e,h,l,m){if(!i.pm)return f.apply(this,arguments);const col=Math.round(a/c),dir=Math.round(b/d)%8,q=pmLugar(i,col,dir),im=q&&pmQuadro(i,col,dir);if(!im)return;const T=FRT[i.pv],s=l/c,z=s/T.k,ay=CELULA(i.pv+i.sf)[2],v=this.imageSmoothingEnabled;this.imageSmoothingEnabled=true;f.call(this,im,e+c/2*s+q[4]*z,h+ay*s+q[5]*z,q[2]*z,q[3]*z);this.imageSmoothingEnabled=v}}
// clarão branco ao apanhar, no contorno do próprio quadro
{const b0=celBranca;celBranca=function(n,q,l,s,x,y,ax,ay){const i=I[n];if(!i||!i.pm)return b0(n,q,l,s,x,y,ax,ay);const p=pmLugar(i,q,l),a=p&&pmQuadro(i,q,l),w=p&&pmQuadro(i,q,l,'b');if(!w)return;const z=1/FRT[i.pv].k,X=Math.round(x-cx)+p[4]*z,Y=Math.round(y-cy)+p[5]*z,v=g.imageSmoothingEnabled;g.imageSmoothingEnabled=true;g.drawImage(a,X,Y,p[2]*z,p[3]*z);g.globalAlpha=.55;g.drawImage(w,X,Y,p[2]*z,p[3]*z);g.globalAlpha=1;g.imageSmoothingEnabled=v}}
// altura do monstro parado (nome e barra de vida ficam logo acima da cabeça)
const pmAlto=n=>{const r=pmBase(n||'');if(!r)return 56;const T=FRT[r[0]];if(!T.al){let a=0;for(const[i,j]of[[88,120],[0,48]]){for(let k=i;k<j;k++)if(T.q[k*6+2])a=Math.max(a,-T.q[k*6+5]);if(a)break}T.al=Math.round(a/T.k)+8}return T.al};
