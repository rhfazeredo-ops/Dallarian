import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8812','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; A=[]
CL=sys.argv[1:] or ['druida']
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for (w,h) in((844,390),(740,340),(915,412)):
      for cl in CL:
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300]))
        pg.goto('http://localhost:8812/index.html'); K='pa40_save'+('' if cl=='paladino' else '_'+cl)
        pg.evaluate("([k,c])=>{localStorage[k]=JSON.stringify({lv:41,mapa:'campos',q:{},mts:['redea_branco'],mt:'redea_branco'});localStorage.pa40_ultimo=JSON.stringify(c)}",[K,cl]); pg.goto('http://localhost:8812/mundo40/jogo.html'); pg.wait_for_timeout(6500)
        print(w,h,cl,pg.evaluate("""()=>{const R=[...document.querySelectorAll('button,.pt,.sl')].filter(e=>e.offsetParent&&e.getBoundingClientRect().left>innerWidth*.55&&e.getBoundingClientRect().top>innerHeight*.3).map(e=>{const r=e.getBoundingClientRect();return[e.id||e.className,Math.round(r.x+r.width/2),Math.round(r.y+r.height/2),Math.round(r.width)]});const o=[];R.forEach((a,i)=>R.slice(i+1).forEach(b=>{const g=Math.hypot(a[1]-b[1],a[2]-b[2])-(a[3]+b[3])/2;if(g<8)o.push([a[0],b[0],Math.round(g)])}));return JSON.stringify({R,folga:o})}"""))
        f=f'/tmp/hud{len(A)}.png'; pg.screenshot(path=f); A.append(f); c.close()
finally: sv.kill()
print('erros',er); im=[Image.open(f).convert('RGB') for f in A]; im=[a.crop((a.width//2,a.height//4,a.width,a.height)) for a in im]
W=Image.new('RGB',(max(a.width for a in im)*min(3,len(im)),sum(a.height for a in im[::3])+0)); x=y=0
for i,a in enumerate(im): W.paste(a,(i%3*max(b.width for b in im),y)); y+=a.height if i%3==2 else 0
W.save('/tmp/HUD.png')
