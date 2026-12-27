// Texto maior que a caixa: o texto rola com o dedo e ganha uma barrinha; o botão fica parado embaixo.
{const CX='.cs:not(.pds_ .cs) .tx_,.pn_,.dgc .dt_,.rp_',st=document.createElement('style');st.textContent=`
.pds_{display:grid!important;grid-template-columns:1fr 1fr;grid-auto-rows:min-content;align-content:start;gap:9px!important;overflow-y:auto;touch-action:pan-y;padding-right:14px;min-height:0;position:relative}.pds_ .cs{flex:none;min-height:112px}.pds_ .ft_{flex:0 0 104px;place-items:center}.pds_ .tx_{padding:4px 0}.pds_ .tx_ button{margin-top:6px}
.rl_{min-height:0;overflow-y:auto;overflow-x:hidden;touch-action:pan-x pan-y;overscroll-behavior-y:contain;-webkit-overflow-scrolling:touch;pointer-events:auto}
.tx_.rola_{position:relative}.rola_{display:flex!important;flex-direction:column;box-sizing:border-box}.rola_>.rl_{flex:0 1 auto;position:relative}.rola_>button{flex:none}
.tx_.rola_{max-height:100%;align-self:center}.pn_.rola_{max-height:calc(100% - 78px)}
.sobra_{padding-right:11px!important;-webkit-mask:linear-gradient(#000 calc(100% - 16px),#0006);mask:linear-gradient(#000 calc(100% - 16px),#0006)}.sobra_.fim_{-webkit-mask:none;mask:none}
.sobra_::-webkit-scrollbar{width:0}.bar_{position:absolute;width:6px;border-radius:3px;background:#120c1acc;pointer-events:none;z-index:3;margin:0!important}.bar_ u{position:absolute;left:0;right:0;border-radius:3px;background:#e2b24c}`;document.head.append(st);
const mede=e=>{const s=e.clientHeight>0&&e.scrollHeight>e.clientHeight+2;e.classList.toggle('sobra_',s);if(!s){e.br_&&e.br_.remove();e.br_=0;return}
 if(!e.br_||!e.br_.isConnected){const b=document.createElement('i');b.className='bar_';b.append(document.createElement('u'));(e.offsetParent||e.parentNode).append(b);e.br_=b}
 const f=()=>{const b=e.br_;if(!b)return;const h=e.clientHeight,t=h-6,k=h/e.scrollHeight,u=b.firstChild;b.style.left=e.offsetLeft+e.offsetWidth-(e.matches('.rl_,p')?6:9)+'px';b.style.top=e.offsetTop+e.clientTop+3+'px';b.style.height=t+'px';u.style.height=Math.max(20,t*k)+'px';u.style.top=(t-Math.max(20,t*k))*e.scrollTop/Math.max(1,e.scrollHeight-h)+'px';e.classList.toggle('fim_',e.scrollTop+h>e.scrollHeight-4)};
 f();if(!e.rl0){e.rl0=1;e.addEventListener('scroll',f,{passive:true})}};
const arruma=c=>{if(c.closest('.rl_'))return;let r=[...c.children].find(x=>x.classList.contains('rl_'));const solta=[...c.childNodes].filter(x=>x!==r&&!(x.classList&&x.classList.contains('bar_'))&&!(x.nodeType===1&&(x.tagName==='BUTTON'||x.querySelector('button'))));
 if(!r){if(!solta.length)return;c.classList.add('rola_');r=document.createElement('div');r.className='rl_';c.insertBefore(r,solta[0]);solta.forEach(x=>r.append(x))}else solta.forEach(x=>r.append(x));mede(r)};
let ped=0;const tudo=()=>{ped=0;for(const c of $('app').querySelectorAll(CX))arruma(c);for(const e of $('app').querySelectorAll('#fala p,.folha,.jan .bd,.jan .be,.pds_,.pe .rl'))mede(e)};
new MutationObserver(m=>{if(m.every(q=>[...q.addedNodes,...q.removedNodes].every(n=>n.className==='bar_')))return;if(!ped){ped=1;requestAnimationFrame(tudo)}}).observe($('app'),{childList:true,subtree:true});addEventListener('resize',()=>setTimeout(tudo,80))}
