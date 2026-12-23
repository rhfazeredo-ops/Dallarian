import subprocess,time,json
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8787','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for i,(c,sv_) in enumerate((('paladino','pa40_save'),('xama','pa40_save_xama'),('druida','pa40_save_druida'))):
      x=b.new_context(viewport={'width':667,'height':375},device_scale_factor=2,has_touch=True,is_mobile=True); g=x.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200]))
      g.goto('http://localhost:8787/index.html'); g.evaluate(f"localStorage.{sv_}='{{\"lv\":1}}';localStorage.pa40_ultimo='\"{c}\"'"); g.reload(); g.tap('#go'); g.wait_for_timeout(500); g.tap(f'[data-k={c}]'); g.tap('#jg'); g.wait_for_timeout(6500); f=g.frames[-1]
      f.evaluate("JOGO.vai('campos')"); g.wait_for_timeout(2500); f.evaluate("JOGO.P.hp=30"); a=f.evaluate("[JOGO.P.hp,JOGO.P.mp]")
      q=f.locator('#hb button[aria-label]').nth(2); q.tap(); g.wait_for_timeout(1100); g.screenshot(path=f'/tmp/s_{i}.png'); g.wait_for_timeout(1500)
      print(c,q.get_attribute('aria-label'),a,f.evaluate("[JOGO.S.lv,Math.round(JOGO.P.hp),Math.round(JOGO.P.mp),JOGO.P.esc?'escudo':'']"),er); x.close()
    b.close()
finally: sv.kill()
