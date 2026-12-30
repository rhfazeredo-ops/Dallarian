import subprocess,time; from playwright.sync_api import sync_playwright; from PIL import Image
s=subprocess.Popen(['python3','-m','http.server','8961','-d','/home/claude/lyandra_lp/pagina'],stdout=-3,stderr=-3); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=390,height=760)); g.on('pageerror',lambda e:print('ERRO',e)); g.on('console',lambda m:print('CONSOLE',m.text) if m.type=='error' and 'ERR_FAILED' not in m.text else 0)
    g.route('**/three.min.js',lambda r:r.fulfill(path='/tmp/t128/package/build/three.min.js',content_type='text/javascript')); g.route('**/fonts.*/**',lambda r:r.abort()); g.goto('http://localhost:8961/'); g.wait_for_timeout(3000); g.evaluate('V.set("Golpe",.55,.32,1.45)')
    L=[]; ult=None
    for i in range(150):
        g.wait_for_timeout(150); q=g.evaluate('V.qual()'); L.append(q[5])
    print(''.join(L)); o=Image.new('RGB',(1560,1520)); k=0
    for n in('GolpeLado','GolpeCima'):
        for f in((12,16,18,20.5) if n=='GolpeLado' else (17,20.5,22,24)):
            g.evaluate(f"V.golpe('{n}',{f}*1000/30)"); g.screenshot(path='/tmp/x.png'); o.paste(Image.open('/tmp/x.png').convert('RGB'),(k%4*390,k//4*760)); k+=1
    o.save('/tmp/lya_pg.png'); o=Image.new('RGB',(1560,760)); k=0
    for m,z in(('Modelo',1),('Parado',.45),('Correr',1),('Parado',1)):
        g.evaluate(f'V.set("{m}",{-.5 if k==1 else .35},.12,{z})'); g.wait_for_timeout(500); g.screenshot(path='/tmp/x.png'); o.paste(Image.open('/tmp/x.png').convert('RGB'),(k*390,0)); k+=1
    o.save('/tmp/lya_pg2.png'); b.close()
s.kill()
