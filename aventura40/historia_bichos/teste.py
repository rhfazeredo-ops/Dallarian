from playwright.sync_api import sync_playwright
import os,mimetypes
D={'m':'/home/claude/mundo40/','h':'/home/claude/hist_art/'}
def serve(r):
    p=r.request.url.split('://x/')[1].split('?')[0]; q=p.split('/',1)
    f=D[q[0]]+q[1] if q[0] in D else (D['h'] if os.path.exists(D['h']+p) else D['m'])+p
    r.fulfill(path=f) if os.path.exists(f) else r.fulfill(status=404)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=1520,height=780)); g.route('**/*',serve); g.goto('http://x/teste.html'); g.wait_for_function('window.ok',timeout=60000); print(g.evaluate('erros')); g.screenshot(path='/home/claude/hist_art/prova_motor.png'); b.close()
