import time,subprocess; from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8891','-d','/home/claude/mundo_lp/pagina'],stdout=-3,stderr=-3); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--ignore-gpu-blocklist']); c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:500])); t0=time.time(); g.goto('http://localhost:8891/index.html')
    while not g.evaluate("!!window.TESTE"): time.sleep(.5)
    print('abriu',round(time.time()-t0,1)); g.evaluate("window.PARA=1")
    print(g.evaluate("""(()=>{const T=TESTE,r=[];const b=T.DJ.pontes[1];T.vai(b[0]-330,b[1]+5);T.mv.x=1;T.mv.y=0;for(let i=0;i<420;i++)T.upd(1/60);r.push(['atravessou',T.P.x-b[0]]);T.vai(b[0]-20,b[1]-10);T.mv.x=0;T.mv.y=-1;for(let i=0;i<200;i++)T.upd(1/60);r.push(['corrimão',T.P.y-b[1]]);
    let preso=0;for(let k=0;k<60;k++){const x=300+Math.random()*(T.DJ.w-600),y=300+Math.random()*(T.DJ.h-600);if(!T.livre(x,y))continue;T.vai(x,y);const a=Math.random()*6.28;let d=0;for(let q=0;q<4;q++){T.mv.x=Math.cos(a+q*1.57);T.mv.y=Math.sin(a+q*1.57);const X=T.P.x,Y=T.P.y;for(let i=0;i<60;i++)T.upd(1/60);d=Math.max(d,Math.hypot(T.P.x-X,T.P.y-Y))}if(d<30)preso++}r.push(['presos',preso]);T.mv.x=T.mv.y=0;const t=performance.now();for(let i=0;i<20;i++)T.upd(1/60);return JSON.stringify(r)})()"""))
    g.evaluate("TESTE.vai(TESTE.DJ.pontes[1][0]-100,TESTE.DJ.pontes[1][1]+5);TESTE.des()"); g.evaluate("TESTE.des()"); g.screenshot(path='/tmp/pe.png'); print(er); b.close()
sv.kill()
