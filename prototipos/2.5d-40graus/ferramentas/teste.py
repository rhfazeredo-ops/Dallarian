import threading,functools,http.server
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/demo40')); threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True); pg.on('pageerror',lambda e:print('ERRO',e)); pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    pg.goto(f'http://127.0.0.1:{S.server_address[1]}/index.html'); pg.wait_for_function('self.JOGO',timeout=60000); print('preso?',pg.evaluate('JOGO.bate(JOGO.P.x,JOGO.P.y,15)'))
    pg.wait_for_timeout(4500); print('aranhas',pg.evaluate('JOGO.E.map(e=>[Math.round(e.x),Math.round(e.y),e.st])')); pg.screenshot(path='/tmp/k1.png')
    pg.evaluate("JOGO.P.x=640;JOGO.P.y=480;JOGO.E.forEach((e,i)=>{e.sai=0;e.x=640+[60,-70,30,90][i%4];e.y=480+[14,20,-50,-20][i%4]});JOGO.golpe(1)"); pg.wait_for_timeout(430); pg.screenshot(path='/tmp/k2.png'); pg.wait_for_timeout(1500)
    pg.evaluate("JOGO.mata()"); pg.wait_for_timeout(2600); pg.evaluate("JOGO.P.x=760;JOGO.P.y=430;JOGO.P.hp=100;JOGO.K.x=.5;JOGO.K.y=-.6"); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/k3.png'); pg.evaluate("JOGO.K.x=JOGO.K.y=0")
    print('fps',pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t<2000?requestAnimationFrame(f):r(n/2)};f()})"))
    for _ in range(60):
        if not pg.evaluate("JOGO.E.some(e=>e.ch&&e.hp>0)"): break
        pg.evaluate("(()=>{const e=JOGO.E.find(e=>e.ch);JOGO.P.hp=100;JOGO.P.x=Math.max(60,e.x-60);JOGO.P.y=e.y+10;JOGO.P.f=1;JOGO.golpe(0)})()"); pg.wait_for_timeout(760)
    print('msg:',pg.inner_text('#msg')); pg.set_viewport_size({'width':390,'height':800}); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/k4.png'); b.close()
