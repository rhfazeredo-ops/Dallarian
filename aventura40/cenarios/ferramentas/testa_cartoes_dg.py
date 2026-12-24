import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8811','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url))
    pg.goto('http://localhost:8811/index.html'); pg.evaluate("localStorage.pa40_save_orc=JSON.stringify({lv:41,mapa:'campos',q:{}});localStorage.pa40_ultimo='\"orc\"'"); pg.goto('http://localhost:8811/mundo40/jogo.html'); pg.wait_for_timeout(7000)
    pg.evaluate("S.dgl=S.dgl||{};for(const k of['bastilha','arena','observatorio','palacio'])S.dgl['dg_'+k]=1")
    for i,k in enumerate(['bastilha','arena','observatorio','palacio']): pg.evaluate(f"abreDGs(0,'dg_{k}')"); pg.wait_for_timeout(700); pg.screenshot(path=f'/tmp/k{i}.png')
finally: sv.kill()
print('erros',er); W=Image.new('RGB',(1690,782))
for i in range(4): a=Image.open(f'/tmp/k{i}.png').convert('RGB').resize((844,390)); W.paste(a,(i%2*846,i//2*392))
W.save('/tmp/K.png')
