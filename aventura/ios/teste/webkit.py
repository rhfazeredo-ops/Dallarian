# Abre a versão de navegador no WebKit (motor do Safari) com medidas de iPhone, toca de verdade na tela e mede. Fotos em fotos/.
import os, json, subprocess, time
from playwright.sync_api import sync_playwright
os.makedirs('fotos', exist_ok=True); sv = subprocess.Popen(['python3', '-m', 'http.server', '8000', '-d', 'aventura/web'], stdout=-3, stderr=-3); time.sleep(1); U = 'http://localhost:8000/'
VE = "[id,'monstros '+MB.length,'som '+(SFXB?SFXB.duration.toFixed(2)+' atraso '+SFXE.toFixed(3):'nao'),'ac '+(ac&&ac.state),'musica '+(mu?mu.s+' parada='+mu.paused:'nao'),'tela '+AW+'x'+AH+' rot '+rot].join(' | ')"
with sync_playwright() as p:
    b = p.webkit.launch(); er = []; ruim = 0
    def nova(ap):
        c = b.new_context(**p.devices[ap]); g = c.new_page(); g.on('pageerror', lambda e: er.append(str(e)[:300])); g.on('requestfailed', lambda r: er.append('falhou ' + r.url[-90:] + ' ' + str(r.failure))); g.on('response', lambda r: r.status > 399 and er.append(f'{r.status} {r.url[-90:]}')); return c, g
    c, g = nova('iPhone 14'); g.goto(U); g.wait_for_timeout(2000); g.screenshot(path='fotos/wk-guia.png'); c.close()
    for i, (ap, cl, mapa) in enumerate((('iPhone 14 landscape', 'paladino', 'ribeira'), ('iPhone 14', 'maga', 'ribeira'), ('iPhone SE landscape', 'arqueiro', 'dg_minas'))):
        c, g = nova(ap); g.goto(U + 'manifest.webmanifest'); k = 'pa40_save' + ('' if cl == 'paladino' else '_' + cl)
        g.evaluate("([k,s,c])=>{localStorage[k]=s;localStorage.pa40_ultimo=JSON.stringify(c)}", [k, json.dumps(dict(lv=30, mapa=mapa, q={}, teste=1, g=999)), cl])
        try:
            g.goto(U + '?jogar'); g.wait_for_selector('#jg', timeout=30000); g.wait_for_timeout(2500); g.screenshot(path=f'fotos/wk-{i}-inicio.png'); g.tap('#jg'); g.wait_for_timeout(15000)
            v = g.viewport_size; g.touchscreen.tap(v['width'] // 2, v['height'] // 2); g.wait_for_timeout(4000); f = g.frames[-1]; print(ap, cl, f.evaluate(VE)); g.screenshot(path=f'fotos/wk-{i}-jogo.png')
        except Exception as e: ruim = 1; print(ap, 'ERRO', str(e)[:400]); g.screenshot(path=f'fotos/wk-{i}-erro.png')
        c.close()
    print('ERROS', len(er), *er[:12], sep='\n'); b.close()
sv.kill(); raise SystemExit(ruim)
