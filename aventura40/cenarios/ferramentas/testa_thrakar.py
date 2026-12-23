import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8788','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url))
    pg.goto('http://localhost:8788/index.html'); pg.wait_for_selector('#go'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:7,mapa:'pradaria'})"); pg.tap('#go'); pg.tap('#nv'); pg.tap('[data-r=gor]'); pg.wait_for_timeout(300); pg.tap('[data-h=orc]'); pg.wait_for_timeout(700); pg.screenshot(path='/tmp/o1.png'); pg.tap('#mk'); pg.wait_for_timeout(700); pg.screenshot(path='/tmp/o2.png')
    pg.tap('#jg'); pg.wait_for_timeout(8000); f=pg.frames[-1]; print(f.evaluate("[JOGO.id,JOGO.S.lv,JOGO.HAB.map(h=>h.n+h.nv).join()]")); pg.screenshot(path='/tmp/o3.png')
    f.evaluate("JOGO.vai('outono')"); pg.wait_for_timeout(3500); f.evaluate("(()=>{const m=JOGO.MB[0];JOGO.P.x=m.x-34;JOGO.P.y=m.y;JOGO.P.d=2;m.hp=m.mhp=9999;JOGO.P.hp=40;JOGO.P.fora=0})()")
    f.locator('#hb button[aria-label]').nth(2).tap(); pg.wait_for_timeout(430); pg.screenshot(path='/tmp/o4.png'); pg.wait_for_timeout(600); print('vida após sugar',f.evaluate("Math.round(JOGO.P.hp)")); f.locator('#hb button[aria-label]').nth(1).tap(); pg.wait_for_timeout(430); pg.screenshot(path='/tmp/o5.png'); print('atordoado',f.evaluate("JOGO.MB[0].at"))
    pg.wait_for_timeout(900); f.evaluate("JOGO.S.lv=22;JOGO.S.tal={braco:3};JOGO.S.mts=['redea_castanho'];JOGO.S.mt='redea_castanho'"); f.evaluate("JOGO.abreColecao()"); pg.wait_for_timeout(900); pg.screenshot(path='/tmp/o6.png'); f.locator('.jh button').last.tap(); f.evaluate("JOGO.abreTalentos()"); pg.wait_for_timeout(300); f.locator('.tn').nth(9).tap(); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/o7.png'); f.locator('.ab button').nth(1).tap(); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/o8.png'); print('erros',er); b.close()
finally: sv.kill()
W=Image.new('RGB',(1690,1570))
for i in range(8): W.paste(Image.open(f'/tmp/o{i+1}.png').convert('RGB').resize((844,390)),(i%2*846,i//2*393))
W.save('/tmp/N.png')
