import threading,functools,http.server
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/demo25')); threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True); pg.on('pageerror',lambda e:print('ERRO',e)); pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    pg.goto(f'http://127.0.0.1:{S.server_address[1]}/index.html'); pg.wait_for_function('self.JOGO',timeout=60000); pg.wait_for_timeout(600); print('preso?',pg.evaluate('JOGO.bate(JOGO.P.x,JOGO.P.y,13)'),pg.evaluate('JOGO.E.length'))
    pg.evaluate('JOGO.P.x=850;JOGO.P.y=560+170'); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/j1.png')
    pg.evaluate("JOGO.P.y=1000;JOGO.E.forEach((e,i)=>{e.x=850+[70,-60,20][i%3];e.y=1000+[20,30,-70][i%3]});JOGO.golpe(1)"); pg.wait_for_timeout(420); pg.screenshot(path='/tmp/j2.png')
    pg.click('#c50'); pg.evaluate("JOGO.P.x=640;JOGO.P.y=470;JOGO.P.d=1;JOGO.K.x=.01"); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/j3.png')
    x0=pg.evaluate('JOGO.P.x'); pg.keyboard.down('d'); pg.wait_for_timeout(700); pg.keyboard.up('d'); print('andou',pg.evaluate('JOGO.P.x')-x0)
    print('fps',pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t<2000?requestAnimationFrame(f):r(n/2)};f()})"))
    pg.set_viewport_size({'width':390,'height':800}); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/j4.png'); b.close()
