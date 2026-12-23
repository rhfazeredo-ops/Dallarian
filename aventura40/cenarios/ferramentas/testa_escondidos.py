import subprocess,time,sys
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8796','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300]))
    pg.goto('http://localhost:8796/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:30,mapa:'campos'})"); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(400); pg.tap('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]; tot=0
    for m in f.evaluate("Object.keys(B.mapa).filter(k=>!B.mapa[k].dg)"):
        f.evaluate(f"JOGO.vai('{m}')")
        for _ in range(50):
            pg.wait_for_timeout(120)
            if f.evaluate("id+(indo?'!':'')")==m: break
        r=f.evaluate("NP.filter(n=>!n.R&&M.pecas.some(p=>n.x>p[2]+4&&n.x<p[2]+p[4]-4&&n.y<p[6]-2&&n.y-26>p[3]&&tapa(p,n.x,n.y-22))).map(n=>(nomeNpc(n)||'bicho')+(GENTE[n.k]?'*':''))"); tot+=len(r)
        if r: print(m,r)
    print('escondidos',tot,er); b.close()
finally: sv.kill()
