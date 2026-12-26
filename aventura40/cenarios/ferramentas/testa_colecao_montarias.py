import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8890','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=1,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300]))
    pg.goto('http://localhost:8890/index.html'); pg.evaluate("localStorage.pa40_save_paladino=JSON.stringify({lv:40,mapa:'campos',mts:['redea_castanho'],mt:'redea_castanho'});localStorage.pa40_save=localStorage.pa40_save_paladino;localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); pg.wait_for_timeout(700); pg.tap('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]
    f.evaluate("abreColecao(1)"); pg.wait_for_timeout(2500); n=f.locator('.pt_ .pb').count(); W=Image.new('RGB',(844*3,390*((n+2)//3))); print(n)
    for i in range(n):
        f.evaluate(f"document.querySelectorAll('.pt_ .pb')[{i}].click()"); pg.wait_for_timeout(700); pg.screenshot(path='/tmp/q.png'); W.paste(Image.open('/tmp/q.png').convert('RGB'),(i%3*844,i//3*390))
    W.save('/tmp/col.png'); print(er); b.close()
finally: sv.kill()
