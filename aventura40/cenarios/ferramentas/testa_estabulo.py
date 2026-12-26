import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8827','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]; O=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for w,a in((915,412),(740,360),(640,360)):
      c=b.new_context(viewport={'width':w,'height':a},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:200])); W=pg.wait_for_timeout
      pg.goto('http://localhost:8827/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:60,mapa:'ribeira',q:{},mts:['redea_castanho','redea_branco','redea_lobo_neve'],mt:'redea_branco'})"); pg.reload(); W(700); pg.tap('#jg'); W(6500); f=pg.frames[-1]; f.evaluate("S.fr={redea_varano_areia:4,redea_varano_rubro:15,redea_cervo_lua:7};abreColecao(1);0"); W(1500)
      for i in ((0,1,2,3,4,5,6) if w>800 else (5,6)):
        f.locator('.pt_ .pb').nth(i).tap(); W(700); pg.screenshot(path=f'/tmp/e{len(O)}.png'); O.append(f'/tmp/e{len(O)}.png')
      if w>800: f.locator('.pt_ .pb').nth(0).tap(); W(300); f.locator('.pc_ .pb').nth(0).tap(); W(300); f.locator('.pn_ button').tap(); W(300); print('usando',f.evaluate("S.mt"),f.locator('.pn_').inner_text())
      c.close()
    print(er); b.close()
finally: sv.kill()
o=Image.new('RGB',(1860,430*5))
for i,f in enumerate(O): a=Image.open(f).convert('RGB'); a.thumbnail((920,425),Image.LANCZOS); o.paste(a,(i%2*930,i//2*430))
o.save('/tmp/v.png')
