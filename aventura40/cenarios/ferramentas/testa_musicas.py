import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8793','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); c=b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True); c.add_init_script("window.TOC=[];const A=window.Audio;window.Audio=function(u){TOC.push(u.split('/').pop().split('?')[0]);return new A(u)}"); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:200]))
    pg.goto('http://localhost:8793/index.html'); pg.evaluate("localStorage.pa40_save_druida=JSON.stringify({lv:30,mapa:'lunaria'});localStorage.pa40_ultimo='\"druida\"'"); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(400); pg.tap('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]; pg.touchscreen.tap(420,150); pg.wait_for_timeout(500)
    T=lambda: f.evaluate("TOC.splice(0)"); print('lunaria',T())
    N=f.evaluate("Object.fromEntries(Object.keys(B.mapa).map(k=>[k,B.mapa[k].n]))"); R={}
    for m in N:
        f.evaluate("window.TOC.length=0;mq=''"); f.evaluate(f"JOGO.vai('{m}')")
        for _ in range(40):
            pg.wait_for_timeout(150)
            if f.evaluate("JOGO.id+(JOGO.pausa?'!':'')")==m and f.evaluate("TOC.length"): break
        R.setdefault((T() or ['NADA'])[-1],[]).append(N[m])
    for k in R: print(k,len(R[k]),', '.join(R[k]))
    f.evaluate("JOGO.vai('pradaria')"); pg.wait_for_timeout(3500); T(); print('chefe',f.evaluate("(()=>{const m=JOGO.MB.find(m=>m.B.ch);if(!m)return 0;JOGO.P.x=m.x+60;JOGO.P.y=m.y;m.st='caca';return m.nome})()")); pg.wait_for_timeout(700); print(T()); f.evaluate("(()=>{const m=JOGO.MB.find(m=>m.B.ch);m.hp=1;JOGO.P.d=6;JOGO.golpe(0)})()"); pg.wait_for_timeout(2500); print('morreu',T()); f.evaluate("JOGO.soltaDragao()"); pg.wait_for_timeout(500); print('dragão',T(),'erros',er); b.close()
finally: sv.kill()
