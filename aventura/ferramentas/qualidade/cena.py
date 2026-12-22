"""Abre o jogo de verdade (tela de celular deitada, 2x) com um herói e tira prints.
Uso: python3 cena.py <classe> <saida.png> [--nv 20] [--regiao pradaria --x 2400 --y 1440] [--js "código"] [--espera ms] [--quadros N --cada ms] [--corpo larg]
classes: paladino maga arqueiro arcano paladina sacerdotisa druida orc xama. O --js roda dentro do jogo depois de entrar (variáveis P, mobs, SV, R...).
--quadros N tira N prints seguidos numa folha (para ver animação); --corpo corta um quadrado em volta do herói."""
import argparse, io, json, os, threading, functools, http.server
from PIL import Image
from playwright.sync_api import sync_playwright
a = argparse.ArgumentParser(); a.add_argument('classe'); a.add_argument('saida'); a.add_argument('--nv', type=int, default=20); a.add_argument('--regiao', default='pradaria')
a.add_argument('--x', type=int, default=2400); a.add_argument('--y', type=int, default=1440); a.add_argument('--js', default=''); a.add_argument('--espera', type=int, default=500)
a.add_argument('--quadros', type=int, default=1); a.add_argument('--cada', type=int, default=60); a.add_argument('--corpo', type=int, default=0); a.add_argument('--visual', default=''); A = a.parse_args()
JOGO = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../jogo'))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *k): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=JOGO)); threading.Thread(target=srv.serve_forever, daemon=True).start()
sv = {'lvl': A.nv, 'region': A.regiao, 'x': A.x, 'y': A.y, 'gold': 0}
if A.visual: sv['visual'] = A.visual
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 800, 'height': 360}, device_scale_factor=2); erros = []
    pg.on('pageerror', lambda e: erros.append(str(e)[:300])); url = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    pg.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url or r.request.url.startswith(('data:', 'blob:')) else r.abort())
    pg.add_init_script("if(!localStorage.getItem('pa_last')){localStorage.setItem('@K@',JSON.stringify([{id:'t1',name:'Teste',cls:'%s'}]));localStorage.setItem('pa_last','\"t1\"');localStorage.setItem('pa_hero_t1',%s)}".replace('@K@', __import__('re').search(r"HKEY = '([^']+)'", open(JOGO + '/front.js').read()).group(1)) % (A.classe, json.dumps(json.dumps(sv))))
    pg.goto(url); pg.wait_for_selector('#go', timeout=60000); pg.click('#go'); pg.wait_for_selector('#enter'); pg.click('#enter')
    pg.wait_for_function("window.DBG && DBG('!!(R&&P&&IM.idle&&IM.idle.width)')", timeout=60000, polling=250); pg.wait_for_timeout(3000)
    if A.js: pg.evaluate("c=>{DBG(c);return 0}", A.js)
    pg.wait_for_timeout(A.espera); fs = []
    for _ in range(A.quadros):
        im = Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
        if A.corpo: w = A.corpo; im = im.crop((800 - w // 2, 360 - w // 2, 800 + w // 2, 360 + w // 2))
        fs.append(im); A.quadros > 1 and pg.wait_for_timeout(A.cada)
    c = min(6, len(fs)); W = Image.new('RGB', (c * fs[0].width, -(-len(fs) // c) * fs[0].height)); [W.paste(f, (i % c * f.width, i // c * f.height)) for i, f in enumerate(fs)]
    W.save(A.saida); print('ok', A.saida, W.size, '| erros do jogo:', erros or 'nenhum'); b.close()
