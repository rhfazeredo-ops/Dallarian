import subprocess,time,json
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8789','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url)); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:200]))
    pg.goto('http://localhost:8789/index.html'); R=['redea_castanho','redea_negro','redea_tigre_neve','redea_tigre_cinza','redea_lobo_cinzento','redea_lobo_saber','redea_ave_violeta','redea_ave_rubra']
    pg.evaluate("R=>{localStorage.pa40_save_orc=JSON.stringify({lv:33,mapa:'campos',ou:999999,mts:R,mt:R[0],voo:['ribeira','trigais','lunaria','rakkgor','ossos','cidade'],inv:[['bolsa_couro',1],['bolsa_azul',1],['pocao',3]]});localStorage.pa40_ultimo='\"orc\"'}",R); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(400); pg.tap('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]
    f.evaluate("(()=>{const J=JOGO;J.MB.length=0;const M=J.M,ok=(x,y)=>M.mask[Math.floor(y/M.g)*M.gw+Math.floor(x/M.g)]==='1';for(let t=0;t<3000;t++){const a=300+Math.random()*(M.w-600),b=300+Math.random()*(M.h-600);let s=1;for(let u=-60;u<=60;u+=20)for(let v=-40;v<=40;v+=20)if(!ok(a+u,b+v))s=0;if(s&&!M.pecas.some(p=>a>p[2]-60&&a<p[2]+p[4]+60&&b>p[3]-60&&b<p[3]+p[5]+60)){J.P.x=a;J.P.y=b;break}}})()"); pg.wait_for_timeout(400)
    W=Image.new('RGB',(1680,1680)); k=0
    for i,r in enumerate(R):
        f.evaluate(f"JOGO.S.mt='{r}'"); f.evaluate("(async()=>{const e=document.getElementById('E');e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))})()"); pg.wait_for_timeout(700)
        if i: f.evaluate("document.getElementById('E').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))"); pg.wait_for_timeout(700)
        for d in(1,2,0,4)[:4 if i in(0,5) else 2]:
            f.evaluate(f"JOGO.P.d={d}"); pg.wait_for_timeout(120); im=pg.screenshot(path='/tmp/q.png'); a=Image.open('/tmp/q.png').convert('RGB').crop((634,120,1054,540)); W.paste(a,(k%4*420,k//4*420)); k+=1
    W=W.crop((0,0,1680,(k+3)//4*420)); W.save('/tmp/V1.png')
    f.evaluate("JOGO.soltaDragao()"); pg.wait_for_timeout(4600); pg.screenshot(path='/tmp/w1.png')
    f.locator('#bb').tap(); pg.wait_for_timeout(300); n0=f.locator('.be small',has_text='Itens').inner_text(); f.locator('.gr .sl').nth(11).tap(); pg.wait_for_timeout(200); f.locator('.fb .sim').tap(); pg.wait_for_timeout(300); f.locator('.gr .sl').nth(11).tap(); pg.wait_for_timeout(200); f.locator('.fb .sim').tap(); pg.wait_for_timeout(300); f.locator('.bls .sl').nth(2).tap(); pg.wait_for_timeout(200); print(n0,'->',f.locator('.be small',has_text='Itens').inner_text(),f.evaluate("JOGO.S.bls")); pg.screenshot(path='/tmp/w2.png'); f.locator('.fb button').tap(); pg.wait_for_timeout(200); print('tirou',f.evaluate("[JOGO.S.bls,JOGO.S.inv.map(i=>i[0])]")); f.locator('.jh button').last.tap()
    f.evaluate("JOGO.abreColecao(1)"); pg.wait_for_timeout(2500); f.locator('.mo').nth(16).scroll_into_view_if_needed(); f.locator('.mo').nth(16).tap(); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/w3.png'); f.locator('.jh button').last.tap()
    f.evaluate("JOGO.abreLoja('gunnar')"); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/w4.png'); f.locator('.jh button').last.tap()
    print('erros',er)
    for i,(m,to) in enumerate((('cidade','Vila de Ribeira'),('lunaria','Vila de Ribeira'),('rakkgor','Vila de Ribeira'))):
        f.evaluate(f"JOGO.vai('{m}')"); pg.wait_for_timeout(4500); pg.screenshot(path=f'/tmp/w{5+i}.png'); f.evaluate("JOGO.abreVoo&&JOGO.abreVoo()"); 
        if f.locator('.li',has_text=to).count(): f.locator('.li',has_text=to).tap(); pg.wait_for_timeout(1300); pg.screenshot(path=f'/tmp/v{i}a.png'); pg.wait_for_timeout(1500); pg.screenshot(path=f'/tmp/v{i}b.png'); pg.wait_for_timeout(9000)
        else: print('sem voo',m)
    print('erros',er); b.close()
finally: sv.kill()
