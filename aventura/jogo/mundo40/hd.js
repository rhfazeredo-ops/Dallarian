// Folhas de personagem no dobro da definição (feitas por heroi30/gera_hd.py): o jogo continua pedindo os recortes na medida antiga e aqui a conta é dobrada.
const HD_={pal0:2,pal0_hab:2,pal0_sela:2};
{const K=CanvasRenderingContext2D.prototype,f=K.drawImage;K.drawImage=function(i,a,b,c,d,e,h,l,m){const k=i.hd;if(!k)return f.apply(this,arguments);if(l!==undefined)return f.call(this,i,a*k,b*k,c*k,d*k,e,h,l,m);return f.call(this,i,a,b,c===undefined?i.width/k:c,d===undefined?i.height/k:d)}}
