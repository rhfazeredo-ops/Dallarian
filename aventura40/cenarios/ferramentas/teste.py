import subprocess,time,collections
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8771'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)))
    pg.goto('http://localhost:8771/index.html'); pg.wait_for_timeout(2500)
    for m,x,y in(('ribeira',560,300),('garganta',560,250),('caldeira',520,300)):
        pg.evaluate(f"MUNDO.vai('{m}')"); pg.wait_for_timeout(1200); a=pg.evaluate("[MUNDO.P.x,MUNDO.P.y]")
        for k in('w','d'): pg.keyboard.down(k); pg.wait_for_timeout(700); pg.keyboard.up(k)
        print(m,a,pg.evaluate("[MUNDO.P.x,MUNDO.P.y].map(Math.round)")); pg.keyboard.down('w'); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/m_{m}.png'); pg.keyboard.up('w')
    print('fps',pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>1500?r(Math.round(n/1.5)):requestAnimationFrame(f)};f()})"))
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(300)
    bt=pg.evaluate("[...document.querySelectorAll('#abas button')].map(e=>{const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})"); pg.touchscreen.tap(*bt[3]); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/m_mapa.png')
    q=pg.evaluate("[...document.querySelectorAll('.pt')].map(e=>{const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})"); print(q); print('erros',er); b.close()
finally: sv.kill()
import json; 
for m in('ribeira','garganta','caldeira'): j=json.load(open(m+'.json')); print(m,[p[7] for p in j['pecas']].count('arv'),len(j['mask']))
