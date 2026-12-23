# imita o APK: o lançador num endereço, os arquivos em outro (com CORS liberado, .html como texto), como o Supabase
import http.server,threading,functools,json,sys,re
from playwright.sync_api import sync_playwright
J='/home/claude/dallarian/aventura/jogo'
class S(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def end_headers(s): s.send_header('Access-Control-Allow-Origin','*'); super().end_headers()
    def guess_type(s,p): return 'text/plain' if p.split('?')[0].endswith('.html') else super().guess_type(p)
    def do_GET(s):
        if s.path.startswith('/versao.json'): b=b'{"n":'+str(N).encode()+b'}'; s.send_response(200); s.send_header('Content-Type','application/json'); s.end_headers(); s.wfile.write(b); return
        super().do_GET()
class L(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        h=open('/home/claude/dallarian/aventura/apk/www/index.html').read(); h=re.sub(r"const BASE='[^']+'","const BASE='http://127.0.0.1:8791/'",h); s.send_response(200); s.send_header('Content-Type','text/html'); s.end_headers(); s.wfile.write(h.encode())
N=123; a=http.server.ThreadingHTTPServer(('127.0.0.1',8791),functools.partial(S,directory=J)); b=http.server.ThreadingHTTPServer(('127.0.0.1',8792),L); [threading.Thread(target=x.serve_forever,daemon=True).start() for x in(a,b)]
with sync_playwright() as p:
    br=p.chromium.launch(); ok=True
    for cl,m,lv in(('paladino','ribeira',7),('xama','rakkgor',5),('druida','lunaria',22),('orc','rakkgor',21),('paladino','cidade',25)):
        er=[]; c=br.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:200])); pg.on('console',lambda q:q.type=='error' and er.append(q.text[:200])); 
        pg.goto('http://localhost:8792/'); pg.evaluate("([c,m,lv])=>{localStorage['pa40_save'+(c==='paladino'?'':'_'+c)]=JSON.stringify({lv,mapa:m});localStorage.pa40_ultimo=JSON.stringify(c)}",[cl,m,lv]); pg.goto('http://localhost:8792/'); pg.wait_for_selector('#go',timeout=20000); pg.tap('#go'); pg.wait_for_timeout(500); pg.tap('#jg'); pg.wait_for_timeout(9000)
        f=pg.frames[-1]; r=f.evaluate("[!!window.JOGO&&JOGO.id,window.JOGO&&JOGO.pausa,document.getElementById('veu').className+'|'+document.getElementById('veu').textContent]"); print(cl,m,r,er[:3]); pg.screenshot(path=f'/tmp/apk_{cl}.png'); c.close()
    br.close()
