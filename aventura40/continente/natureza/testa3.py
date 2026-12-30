import sys,time,subprocess,json; from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8892','-d',sys.argv[1]],stdout=-3,stderr=-3); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--ignore-gpu-blocklist']); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2.77,has_touch=True,is_mobile=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:500])); g.on('console',lambda m:m.type in('error','warning') and 'ReadPixels' not in m.text and er.append(m.text[:300])); g.goto('http://localhost:8892/index.html'); t0=time.time()
    while not g.evaluate("!!window.TESTE") and time.time()-t0<40: time.sleep(.5)
    print(er)
    if g.evaluate("!!window.TESTE"):
        g.evaluate("window.PARA=1"); time.sleep(.5)
        if sys.argv[1].endswith('pagina'): g.evaluate("TESTE.zoom(1)")
        for n,j in (('a',''),('b','TESTE.vai(TESTE.DJ.lago[0]+430,TESTE.DJ.lago[1]+100)'),('c','TESTE.vai(760,4700)'),('d','TESTE.vai(4700,3300)')):
            g.evaluate("(()=>{"+j+";for(let i=0;i<30;i++){TESTE.upd(1/60);TESTE.des()}})()")
            t=g.evaluate("(()=>{const gl=document.getElementById('c').getContext('webgl'),px=new Uint8Array(4);const f=()=>{TESTE.des();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)};f();let a=performance.now();for(let i=0;i<8;i++)f();const T=(performance.now()-a)/8;a=performance.now();for(let i=0;i<30;i++)TESTE.upd(1/60);return[T.toFixed(0)+' ms por quadro (sem placa)']})()"); print(n,t); g.evaluate("TESTE.des()"); g.screenshot(path=f'/tmp/n_{n}.png')
        print(er)
    b.close()
sv.kill()
