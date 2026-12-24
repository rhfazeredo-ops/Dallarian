import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8814','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for cl in('orc','arqueiro','paladino','maga'):
      c=b.new_context(viewport={'width':844,'height':390}); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); J=pg.evaluate
      pg.goto('http://localhost:8814/index.html'); J("([k,c])=>{localStorage[k]=JSON.stringify({lv:22,mapa:'pradaria',q:{}});localStorage.pa40_ultimo=JSON.stringify(c)}",['pa40_save'+('' if cl=='paladino' else '_'+cl),cl]); pg.goto('http://localhost:8814/mundo40/jogo.html'); pg.wait_for_timeout(6500)
      J("window.PS=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);pausa=true};pausa=true")
      # monstro atrás; herói correndo para a direita
      print(cl,J("""(()=>{MB=MB.slice(0,1);const m=MB[0];[P.x,P.y]=perto(M.w/2-40,M.h/2);Object.assign(m,{x:P.x-45,y:P.y,ox:P.x-45,oy:P.y,hp:9999,mhp:9999,st:'para',at:9});P.inv=99;P.mx=1;P.my=0;PS(.15);const d0=P.d;m.x=P.x-45;m.y=P.y;pausa=false;golpe(0);const d1=P.d;PS(.36);const h=9999-m.hp;let t=.36;while(P.st==='atk'&&t<2){PS(1/60);t+=1/60}PS(.05);PS(.6);return{correndo:d0,golpe:d1,dano:h,dano2:9999-m.hp,dura:+t.toFixed(2),depois:P.st+P.d}})()""")); c.close()
finally: sv.kill()
print('erros',er)
