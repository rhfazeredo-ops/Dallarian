import subprocess,time,json,sys
from playwright.sync_api import sync_playwright
W,H=(int(a) for a in (sys.argv[1:3] or (844,390)))
sv=subprocess.Popen(['python3','-m','http.server','8786','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:200])); pg.on('response',lambda r:r.status>399 and er.append(r.url))
    pg.goto('http://localhost:8786/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:1});localStorage.pa40_save_druida=JSON.stringify({lv:22,mapa:'ribeira',ou:34567,q:{hs_1:{s:'d'},hs_2:{s:'a',n:0}},mts:['redea_castanho','redea_ave_rubra'],mt:'redea_castanho',vis:['ribeira','campos'],pg:{velmor1:1}});localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(500); pg.tap('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]; s=lambda n:pg.screenshot(path=f'/tmp/m_{n}.png')
    s('1'); print(f.evaluate("[JOGO.id,[...document.querySelectorAll('#hb button')].map(b=>b.getAttribute('aria-label')),JOGO.PGS.length]"))
    f.locator('#bn').tap(); pg.wait_for_timeout(400); s('menu'); f.locator('.rod .verm').tap(); pg.wait_for_timeout(900); print('sair',pg.locator('#jg').count())
    pg.tap('[data-k=druida]'); pg.tap('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]; s('2'); f.evaluate("JOGO.vai('campos')"); pg.wait_for_timeout(3000); f.evaluate("(()=>{const m=JOGO.MB[0];JOGO.P.x=m.x-60;JOGO.P.y=m.y;m.hp=m.mhp=9999;JOGO.S.fraco=Date.now()+200000})()"); pg.wait_for_timeout(200); f.evaluate("JOGO.golpe(0)"); pg.wait_for_timeout(900); f.evaluate("JOGO.golpe(4)"); pg.wait_for_timeout(700); s('3')
    f.evaluate("(()=>{const q=JOGO.PGS[0];JOGO.P.x=q.x+16;JOGO.P.y=q.y+6;JOGO.MB.length=0})()"); pg.wait_for_timeout(500); s('4'); print('botão',f.locator('#C').inner_text()); f.locator('#C').tap(); pg.wait_for_timeout(500); s('5'); f.locator('.jh button').last.tap()
    pg.wait_for_timeout(200); f.locator('#bn').tap(); pg.wait_for_timeout(200); s('6')
    for i,n in enumerate(['Talentos','História','Coleção','Conquistas','Missões']):
        f.locator('.tl',has_text=n).tap(); pg.wait_for_timeout(500); s('t'+str(i))
        if n=='História': f.locator('.abs button').nth(1).tap(); pg.wait_for_timeout(300); s('t1b'); f.locator('.abs button').nth(2).tap(); pg.wait_for_timeout(300)
        if n=='Coleção': f.locator('.abs button').nth(1).tap(); pg.wait_for_timeout(1800); s('t2b'); f.locator('.mo').nth(3).tap(); pg.wait_for_timeout(200)
        f.locator('.vt').tap(); pg.wait_for_timeout(250)
    f.locator('.tl',has_text='Mapa').tap(); pg.wait_for_timeout(500); s('mapa'); f.locator('#fx').tap(); f.locator('#bb').tap(); pg.wait_for_timeout(400); s('bolsa'); f.locator('.jh button').last.tap(); f.locator('#mm').tap(); pg.wait_for_timeout(300); print('mapa',f.evaluate("document.getElementById('mapa').style.display")); f.locator('#fx').tap()
    print('conq',f.evaluate("[Object.keys(JOGO.S.conq),JOGO.S.st]"),'erros',er); b.close()
finally: sv.kill()
