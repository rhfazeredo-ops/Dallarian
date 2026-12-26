import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8866','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]; O=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for cl in __import__('sys').argv[1:]:
      c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=1,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url[-60:])); W=pg.wait_for_timeout; K='pa40_save'+('' if cl=='paladino' else '_'+cl)
      pg.goto('http://localhost:8866/index.html'); pg.evaluate(f"localStorage.{K}=JSON.stringify({{lv:60,mapa:'ribeira',q:{{}},mts:['redea_castanho'],mt:'redea_castanho'}});localStorage.pa40_ultimo='\"{cl}\"'"); pg.reload(); W(900); pg.tap('#jg'); W(7500); f=pg.frames[-1]
      pass
      f.evaluate("abreColecao(0);0"); W(900); n=f.locator('.pt_ .pb').count(); fs=[]
      for i in range(n): f.locator('.pt_ .pb').nth(i).tap(); W(700); q=f'/tmp/p_{cl}{i}.png'; pg.screenshot(path=q); fs.append(q)
      o=Image.new('RGB',(330*5,412)); [o.paste(Image.open(q).convert('RGB').crop((190,0,520,412)),(i*330,0)) for i,q in enumerate(fs[:5])]; o.save(f'/tmp/pp_{cl}.png'); O.append(f'/tmp/pp_{cl}.png'); c.close()
    print(er); b.close()
finally: sv.kill()
o=Image.new('RGB',(1650,len(O)*412)); [o.paste(Image.open(q),(0,i*412)) for i,q in enumerate(O)]; o.save('/tmp/v.png')
