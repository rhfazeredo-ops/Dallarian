# simula o drop de fragmentos com o código do jogo: dias até cada peça, por ritmo de jogo. python3 testa_drop.py
import subprocess,time,json
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8831','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
JS='''([porDia,dg,dif])=>{const R0=recado,G=Date.prototype.setHours;let dia=0;Date.prototype.setHours=function(){return dia};recado=()=>{};salva=()=>{};som=()=>{};botoes=()=>{};DGH=dif;const T={};let mx=0,seco=0;const N=30;for(let r=0;r<N;r++){S.fr={};S.skf={};S.mts=[];S.frd=null;S.frz=0;for(dia=1;dia<400;dia++){let hoje=0;for(let e=0;e<porDia;e++){S.dgr={d:dg,t:1,h:dif};const a=Object.values(S.fr).reduce((x,y)=>x+y,0);sorteiaFrag(dg);sorteiaFrag(dg);const n=Object.values(S.fr).reduce((x,y)=>x+y,0)-a;hoje+=n;if(n>1)T.DOIS=1}mx=Math.max(mx,hoje);for(const k in S.fr)if(S.fr[k]>=B.it['fr_'+k].fq){combina('fr_'+k);(T[k]=T[k]||[]).push(dia)}}}Date.prototype.setHours=G;const o={maxDia:mx};for(const k in T)o[k+' '+(B.it['fr_'+k]||{}).q]=T[k].length?Math.round(T[k].reduce((a,b)=>a+b,0)/T[k].length)+' dias ('+T[k].length+'/'+N+')':1;return o}'''
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for cl in('paladino','gelo'):
      K='pa40_save'+('' if cl=='paladino' else '_'+cl)
      pg=b.new_context(viewport={'width':844,'height':390}).new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300]))
      pg.goto('http://localhost:8831/index.html'); pg.evaluate(f"localStorage.{K}=JSON.stringify({{lv:30,mapa:'campos',q:{{}}}});localStorage.pa40_ultimo='\"{cl}\"'"); pg.reload(); pg.wait_for_timeout(700); pg.click('#jg'); pg.wait_for_timeout(6500); f=pg.frames[-1]; f.evaluate("pausa=true")
      for a in([5,'dg_minas',0],[5,'dg_arena',0],[2,'dg_minas',0]): print(cl,a,json.dumps(f.evaluate("a=>("+JS+")(a)",a),ensure_ascii=False))
    print(er); b.close()
finally: sv.kill()
