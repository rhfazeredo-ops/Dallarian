import sys,time,subprocess; from playwright.sync_api import sync_playwright; from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8890','-d','/home/claude/mundo_lp/pagina'],stdout=-3,stderr=-3); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2.5,has_touch=True,is_mobile=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:500])); g.on('console',lambda m:m.type in('error','warning') and er.append(m.text[:400])); g.goto('http://localhost:8890/index.html')
    for _ in range(60):
        time.sleep(1)
        if g.evaluate("!!window.TESTE"): break
    print('erros',er); 
    if g.evaluate("!!window.TESTE"):
        g.evaluate("window.PARA=1"); print(g.evaluate("TESTE.n()")); L=eval(sys.argv[1]) if len(sys.argv)>1 else [('inicio',"")]
        for n,j in L: g.evaluate("(()=>{"+j+";for(let i=0;i<20;i++)TESTE.upd(1/60);TESTE.des()})()"); g.evaluate("TESTE.des()"); open(f'/tmp/m_{n}.png','wb').write(g.screenshot())
    print('erros',er); b.close()
sv.kill()
