import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8795','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url)); s=lambda n:pg.screenshot(path=f'/tmp/g{n}.png'); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8795/index.html'); pg.evaluate("localStorage.pa40_save_orc=JSON.stringify({lv:9,mapa:'trigais',q:{}});localStorage.pa40_ultimo='\"orc\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(7000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    porta="(()=>{const p=PDG[0];MB.length=0;P.x=p.x;P.y=p.y+20;P.mx=P.my=0})()"
    J(porta); W(500); print('botão',f.locator('#C').inner_text()); f.locator('#C').tap(); W(400); print('selado:',f.locator('#fala').inner_text().replace('\n',' | ')); s(1); f.locator('#fala button').first.tap()
    print('marca',J("marca('dgn_gaspar')")); J("(()=>{const n=NP.find(n=>n.k==='dgn_gaspar');P.x=n.x;P.y=n.y+40})()"); W(400); s(2); f.locator('#C').tap(); W(400); print('missão:',f.locator('#fala').inner_text().replace('\n',' | ')[:330]); 
    J("fecha();S.q.dg_minas={s:'a',n:0};quadro()"); J("abreDGs()"); W(600); s(3); print('achada, não livre:',f.locator('.co .bd').inner_text().replace('\n',' | ')); J("fechaJan()"); J(porta); W(500); f.locator('#C').tap(); W(300); print('portal:',f.locator('#fala').inner_text().replace('\n',' | ')); f.locator('#fala button',has_text='Entrar').tap(); W(4500); print('dentro',J("[id,S.dge,S.dgr.d,MB.length]"))
    J("(()=>{const m=MB.find(m=>m.fim);MB=[m];P.x=m.x-30;P.y=m.y;P.d=2;m.hp=1;P.inv=99;golpe(0)})()"); W(3000); print('chefe',J("[S.dgl,est(mis('dg_minas')),!!BAU]")); s(4); J("abreBau()"); W(1000); J("fala&&0"); W(1200); J("JAN&&fechaJan()"); print('baú',J("[S.st.dg,S.dgr,S.inv.map(i=>i[0])]"))
    print('saída',J("S.volta")); J("vai(S.volta.m,{px:S.volta.x,py:S.volta.y})"); W(4000); J("abreDGs()"); W(500); s(5); print('livre:',f.locator('.co .bd').inner_text().replace('\n',' | ')); f.locator('.bd button',has_text='Difícil').tap(); W(200); f.locator('.gde').tap(); W(4500); print('difícil',J("[id,DGH,S.dge,S.volta,MB.find(m=>m.fim).mhp]"))
    J("vai('campos')"); W(3500); 
    for i in range(5): J("S.dgr=null;abreDGs()"); W(250); t=f.locator('.gde'); d=t.is_disabled(); print(i,'desabilitado' if d else 'ok',f.locator('.co .bd').inner_text().split('\n')[-3:]); 
    J("S.dge.dg_minas[1]=5;abreDGs()"); W(300); s(6); print('esgotou',f.locator('.gde').is_disabled(),f.locator('.co .bd').inner_text().split('\n')[-3:]); J("S.dge.dg_minas[0]-=864e5;abreDGs()"); W(200); print('dia seguinte',f.locator('.co .bd').inner_text().split('\n')[-3:]); J("abreDGs(1)"); W(400); s(7); J("abreMenu()"); W(400); s(8); print('erros',er); sv_=pg.evaluate("localStorage.pa40_save_orc"); c.close(); c=b.new_context(viewport={'width':667,'height':375},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.goto('http://localhost:8795/index.html'); pg.evaluate("v=>{localStorage.pa40_save_orc=v;localStorage.pa40_ultimo='\"orc\"'}",sv_); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(7000); f=pg.frames[-1]; J("abreMenu()"); W(300); s(9); J("abreDGs()"); W(400); s(0); b.close()
finally: sv.kill()
W=Image.new('RGB',(1690,1960))
for i,n in enumerate('1234567890'): a=Image.open(f'/tmp/g{n}.png').convert('RGB'); W.paste(a.resize((a.width//2,a.height//2)),(i%2*846,i//2*393))
W.save('/tmp/N.png')
