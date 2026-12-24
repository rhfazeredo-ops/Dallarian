import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8813','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; A=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for (w,h) in((844,390),(740,340)):
      c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); J=pg.evaluate; W=pg.wait_for_timeout
      def s(): f=f'/tmp/co{len(A)}.png'; pg.screenshot(path=f); A.append(f)
      pg.goto('http://localhost:8813/index.html'); J("localStorage.pa40_save_orc=JSON.stringify({lv:22,mapa:'pradaria',q:{},mts:['redea_branco'],mt:'redea_branco'});localStorage.pa40_ultimo='\"orc\"'"); pg.goto('http://localhost:8813/mundo40/jogo.html'); W(7000)
      J("MB.length=0;[P.x,P.y]=perto(M.w/2,M.h/2);window.PS=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true};pausa=true"); s()
      print('andar 1s',J("(()=>{const a=P.x;P.mx=1;P.my=0;PS(1);return Math.round(P.x-a)})()"))
      J("P.mx=P.my=0;pausa=false"); pg.locator('#cr').click(); J("pausa=true"); print('ligou',J("COR.on"))
      print('correr 1s',J("(()=>{const a=P.x;P.mx=1;P.my=0;PS(1);return [Math.round(P.x-a),+COR.e.toFixed(2)]})()")); s()
      J("P.mx=-.7;P.my=-.7;PS(.5)"); s(); J("P.mx=0;P.my=1;PS(.4)"); s()
      print('fim',J("(()=>{P.mx=-1;P.my=0;let t=0;while(COR.on&&t<9){PS(.1);t+=.1}return[t.toFixed(1),COR.e,velCorre()]})()")); s()
      J("pausa=false"); pg.locator('#cr').click(); J("pausa=true"); print('vazio liga?',J("COR.on")); print('volta',J("(()=>{P.mx=0;let t=0;while(COR.e<1&&t<20){PS(.1);t+=.1}return t.toFixed(1)})()"))
      J("COR.on=1;COR.par=0;P.mx=0;PS(1.2)"); a=J("COR.on"); J("PS(.8)"); print('parado',a,J("COR.on"))
      J("abreMenu()"); W(300); s(); J("fechaJan();fala('Teste','','oi',[['Ok',fecha]])"); W(200); print('na fala',J("getComputedStyle($('cr')).display")); J("fecha()"); print(J("getComputedStyle($('cr')).display")); c.close()
finally: sv.kill()
print('erros',er); W=Image.new('RGB',(844*3,390*4))
for i,f in enumerate(A): a=Image.open(f).convert('RGB'); a=a.resize((a.width//2,a.height//2)); W.paste(a,(i%3*844,i//3*390))
W.save('/tmp/CO.png')
