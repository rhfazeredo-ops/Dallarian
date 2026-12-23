import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8791','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[];A=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8791/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:22,mapa:'ribeira',q:{},teste:1});localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(9000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des()}")
    for m in 'cidade ribeira porto amanhecer sahrim folhaurea lunaria rakkgor'.split():
        J(f"vai('{m}')"); W(6500)
        n=J(f"ESTAB['{m}'].length")
        for i in range(n):
            print(m,J(f"(()=>{{const[x,y,e,k]=ESTAB['{m}'][{i}];P.x=x+30;P.y=y+72;const lv=livre(P.x,P.y);if(!lv){{const q=perto(P.x,P.y);P.x=q[0];P.y=q[1]}}PASSA(5);const v=NP.filter(n=>n.k===k),B_=NP.filter(n=>n.bicho&&GENTE[k].mt===n.bicho);return[lv,v.length,B_.length,nomeNpc(v[0]),v[0].pr!==undefined,NP.filter(n=>!n.bicho&&n.pr===undefined&&!n.r&&!n.R).map(nomeNpc)]}})()")); fn=f'/tmp/es_{len(A)}.png'; pg.screenshot(path=fn); A.append(fn)
    f.locator('#mm').tap(); W(500); pg.screenshot(path='/tmp/es_m.png'); A.append('/tmp/es_m.png'); print('erros',er); b.close()
finally: sv.kill()
w=Image.new('RGB',(1830,412*5)); [w.paste(Image.open(x).convert('RGB').resize((915,412),Image.LANCZOS),(i%2*915,i//2*412)) for i,x in enumerate(A)]; w.save('/tmp/ES.png')
