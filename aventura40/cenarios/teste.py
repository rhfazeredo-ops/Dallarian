import subprocess,time,json
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8772'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=3,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e))); pg.goto('http://localhost:8772/index.html'); pg.wait_for_timeout(2500)
    for m in('ribeira','cidade','porto','garganta','caldeira'):
        J=json.load(open(m+'.json')); pg.evaluate(f"MUNDO.vai('{m}')"); pg.wait_for_timeout(1500); a=pg.evaluate("[MUNDO.P.x,MUNDO.P.y]"); pg.keyboard.down('d'); pg.wait_for_timeout(900); pg.keyboard.up('d'); q=pg.evaluate("[MUNDO.P.x,MUNDO.P.y].map(Math.round)")
        g=J['g']; pr=sum(any(J['mask'][(int(y)//g+dy)*J['gw']+int(x)//g+dx]=='1' for dy in(-1,0,1,2) for dx in(-1,0,1)) for x,y,_ in J['portas']); print(m,a,q,'portas alcançáveis',pr,'/',len(J['portas']))
        d=next(((x,y) for x,y,_ in J['portas'] if J['mask'][(int(y)//g+1)*J['gw']+int(x)//g]=='1'),None)
        if d: pg.evaluate(f"MUNDO.P.x={d[0]};MUNDO.P.y={d[1]}+10"); pg.wait_for_timeout(300)
        pg.screenshot(path=f'/tmp/n_{m}.png'); print('  fps',pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>1000?r(n):requestAnimationFrame(f)};f()})"))
    pg.evaluate("MUNDO.vai('porto')"); pg.wait_for_timeout(300); pg.evaluate("MUNDO.P.x=1134;MUNDO.P.y=1190"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/n_cais.png'); print('erros',er); b.close()
finally: sv.kill()
