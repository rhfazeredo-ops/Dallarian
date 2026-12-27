# Só para o teste na nuvem: põe no lançador um herói pronto, entra no jogo sozinho e escreve na tela o que aconteceu.
import sys
p = sys.argv[1]; s = open(p, encoding='utf8').read()
JS = r"""<script>(()=>{const E=[],pega=(w,q)=>{w.addEventListener('error',e=>E.push(q+':'+(e.message||(e.target&&(e.target.src||e.target.href))||'?')),true);w.addEventListener('unhandledrejection',e=>E.push(q+' promessa:'+(e.reason&&e.reason.message||e.reason)))};pega(window,'fora');
localStorage.setItem('pa40_save',JSON.stringify({lv:30,mapa:'ribeira',q:{},teste:1,g:999}));localStorage.setItem('pa40_ultimo','"paladino"');
const t0=Date.now(),d=document.createElement('pre');d.style.cssText='position:fixed;left:25%;top:0;z-index:999999;margin:0;font:11px monospace;background:#000c;color:#8f8;white-space:pre-wrap;max-width:50%';let ja=0,w=null,fps=0;
setInterval(()=>{if(!document.body)return;document.body.appendChild(d);const f=document.getElementById('fm40');if(!ja&&Date.now()-t0>9000){const b=document.getElementById('jg');if(b){ja=1;b.click()}}
if(f&&f.contentWindow&&!w){w=f.contentWindow;pega(w,'jogo');let n=0,t=performance.now();const q=()=>{n++;const a=performance.now();if(a-t>2000){fps=Math.round(n*1000/(a-t));n=0;t=a}w.requestAnimationFrame(q)};w.requestAnimationFrame(q)}
let j='';try{j=w?w.eval("if(typeof ac!=='undefined'&&!ac&&SFXD){ac=new(window.AudioContext||window.webkitAudioContext)();sfxAbre()}[id,'monstros '+MB.length,'som '+(SFXB?SFXB.duration.toFixed(1):'nao'),'ac '+(ac&&ac.state),'tela '+AW+'x'+AH,'rot '+rot].join(' | ')"):''}catch(e){j='carregando '+e.message}
d.textContent=['v'+window.PA_VER+' ios '+window.EH_IOS+' borda '+JSON.stringify(window.IOS_BORDA)+' '+innerWidth+'x'+innerHeight+' sw '+!!(navigator.serviceWorker&&navigator.serviceWorker.controller),j,'fps '+fps,'erros '+E.length+' '+E.slice(0,4).join(' ; ')].join('\n')},1000)})()<\/script>"""
a = "document.open();document.write(html)"; assert s.count(a) == 1
s = s.replace(a, "html=html.replace('<body>',()=>'<body>'+" + repr(JS).replace('<\\\\/script>', '<\\/script>') + ");" + a)
open(p, 'w', encoding='utf8').write(s)
