"""Arte das missões pessoais do Dallarian (folhas do dono em ref/pessoais, fundo verde):
- dallarian_cima.png (3x2) -> img/ali_teodora/livia/esp_tome/esp_beatriz/esp_caio (idle; andar/atacar = heroi_anim2.py) e img/mob_pd_anselmo.png (chefe)
- dallarian_retratos.png (4x2) -> img/ui/ret_*.png (conversa em balões)
- dallarian_objetos.png (3x3, vista de cima) -> img/pdp_*.png (cenário) e ícones pd_medalhao / pd_carta na tira hsi
Uso: python3 gpt/pessoais_dallarian.py  (depois heroi_anim2.py em cada ali_*)"""
import sys, types, math, json, numpy as np
sys.modules.setdefault('slice', types.SimpleNamespace(cut=None)); sys.path.insert(0, 'gpt')
try: import cortar
except Exception: sys.modules['cortar'] = types.SimpleNamespace(cortar=None)
import mobs_cima as M, build
from PIL import Image
from scipy import ndimage
# ---- personagens
M.LIMIAR = 100; L = M.cortar('ref/pessoais/dallarian_cima.png', 3, 2); C = 128
for k, (nome, F) in {0: ('teodora', .112), 1: ('livia', .108), 3: ('esp_tome', .108), 4: ('esp_beatriz', .105), 5: ('esp_caio', .108)}.items():
    sq, _ = L[k]; sh = Image.new('RGBA', (C * 6, C * 4))
    for r, g in enumerate((0, 3, 1, 2)):
        sp = build.shrink(Image.fromarray(np.rot90(sq, g).copy()), F)
        for f in range(6): sh.alpha_composite(sp, (f * C + C // 2 - sp.width // 2, r * C + C // 2 - sp.height // 2 - (1 if f in (2, 3) else 0)))
    sh.save(f'dist/img/ali_{nome}_idle.png'); print(nome, sp.size)
    if nome == 'esp_beatriz':
        import os; a = Image.new('RGBA', (C * 8, C * 4))
        for f in range(8): a.alpha_composite(sh.crop((0, 0, C, C * 4)), (f * C, 0))
        a.save(f'dist/img/ali_{nome}_attack.png')
M.CENTRO_CAIXA = False; sq, t = L[2]; M.tam_src[0] = t; M.folha(sq, 132, 'pancada', 208, True).save('dist/img/mob_pd_anselmo.png', optimize=True)
# ---- recorte genérico por grade
def grade(src, cols, rows, buraco=3):
    a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]; v = (g > 150) & (g > r + 70) & (g > b + 70)
    lab, n = ndimage.label(v); t = ndimage.sum(v, lab, range(1, n + 1)); bid = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fundo = np.isin(lab, list(bid) + list(1 + np.nonzero(t > buraco)[0])); fig = ~fundo; bd = ndimage.binary_dilation(fundo, iterations=3) & fig
    g = np.where(bd, np.minimum(g, np.maximum(r, b)), g); A = np.dstack([r, g, b, fig * 255]).astype(np.uint8); H, W = fig.shape; out = []
    lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); cm = ndimage.center_of_mass(fig, lf, range(1, nf + 1)); cel = {}
    for i in range(nf):
        if tf[i] > 60: cel.setdefault(min(rows - 1, int(cm[i][0] // (H / rows))) * cols + int(cm[i][1] // (W / cols)), []).append(i + 1)
    for k in range(cols * rows):
        m = np.isin(lf, cel[k]); ys, xs = np.nonzero(m); B = A.copy(); B[~m] = 0; out.append(Image.fromarray(B[ys.min():ys.max() + 1, xs.min():xs.max() + 1]))
    return out
for im, n in zip(grade('ref/pessoais/dallarian_retratos.png', 4, 2), ['teodora', 'livia', 'anselmo', 'anselmo_caido', 'tome', 'beatriz', 'caio', 'corvo']):
    im.save(f'dist/img/ui/ret_{n}.png', optimize=True)
O = grade('ref/pessoais/dallarian_objetos.png', 3, 3); LARG = {'portao': 150, 'parede': 170, 'canto': 140, 'camas': 104, 'tumulo': 46, 'armario': 104, 'sino': 96}
for im, n in zip(O, LARG):
    w = LARG[n]; q = np.array(im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)); q[..., 3] = np.where(q[..., 3] > 110, 255, 0); Image.fromarray(q).save(f'dist/img/pdp_{n}.png'); print(n, q.shape)
for n, k in (('canto', 'canto'),): pass
# ---- ícones (tira nova hab8 = pd/xama)
def quadro(im, fundo, m=8):
    q = Image.new('RGBA', (96, 96)); g = np.zeros((96, 96, 4), np.uint8); yy, xx = np.mgrid[0:96, 0:96]; d = np.clip(np.hypot(xx - 48, yy - 48) / 62, 0, 1)[..., None]
    g[..., :3] = np.array(fundo[0]) * (1 - d) + np.array(fundo[1]) * d; g[..., 3] = 255; q = Image.fromarray(g); s = min((96 - 2 * m) / im.width, (96 - 2 * m) / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    q.alpha_composite(im, (48 - im.width // 2, 48 - im.height // 2)); return moldura(q)
def moldura(q):
    from PIL import ImageDraw
    d = ImageDraw.Draw(q); d.rounded_rectangle([0, 0, 95, 95], 8, outline=(20, 12, 16, 255), width=5); d.rounded_rectangle([3, 3, 92, 92], 7, outline=(214, 160, 60, 255), width=2)
    m = Image.new('L', (96, 96)); ImageDraw.Draw(m).rounded_rectangle([0, 0, 95, 95], 8, fill=255); q.putalpha(m); return q
IC = {'pd_medalhao': quadro(O[7], ((70, 96, 150), (14, 20, 46))), 'pd_carta': quadro(O[8], ((120, 70, 40), (34, 16, 20)))}
# xamã (provisórios feitos com a arte do dono)
from PIL import ImageDraw
xa = np.array(Image.open('ref/herois/xama_cima.png').convert('RGB')).astype(int); r, g, b = xa[..., 0], xa[..., 1], xa[..., 2]; f = ~((g > 150) & (g > r + 70) & (g > b + 70))
def corte(x0, y0, x1, y1): g2 = np.minimum(g, np.maximum(r, b) + 10); return Image.fromarray(np.dstack([r, np.where(f, g2, g), b, f * 255]).astype(np.uint8)[y0:y1, x0:x1])
def base(c0, c1): return quadro(Image.new('RGBA', (4, 4)), (c0, c1))
q = base((190, 40, 30), (40, 8, 14)); d = ImageDraw.Draw(q)
for k in range(3): d.line([(20 + k * 22, 12), (4 + k * 22, 84)], fill=(255, 190, 150, 120), width=5); d.line([(20 + k * 22, 12), (4 + k * 22, 84)], fill=(255, 244, 230, 230), width=2)
g_ = corte(150, 755, 400, 1010).resize((80, 82), Image.LANCZOS); q.alpha_composite(g_, (12, 4)); IC['xam_garras'] = moldura(q)
q = base((40, 120, 190), (8, 14, 44)); pts = [(62, 4), (34, 38), (52, 42), (28, 70), (44, 72), (30, 93)]; br = Image.new('RGBA', (96, 96)); d = ImageDraw.Draw(br)
for w, c in ((20, (40, 190, 255, 70)), (12, (90, 220, 255, 150)), (6, (235, 255, 255, 255))): d.line(pts, fill=c, width=w, joint='curve')
for p0, p1, p2 in (((48, 42), (70, 54), (84, 48)), ((36, 60), (16, 52), (8, 60)), ((70, 54), (78, 70), (90, 74))): d.line([p0, p1, p2], fill=(120, 235, 255, 200), width=5); d.line([p0, p1, p2], fill=(240, 255, 255, 255), width=2)
q.alpha_composite(br); IC['xam_raio'] = moldura(q)
T = grade('ref/orc_camp_cima.png', 4, 3)[10]; T.save('/tmp/totem.png'); w = 62; t = np.array(T.resize((w, round(T.height * w / T.width)), Image.LANCZOS)); t[..., 3] = np.where(t[..., 3] > 110, 255, 0); Image.fromarray(t).save('dist/img/xam_totem.png')
q = quadro(T, ((60, 150, 80), (10, 40, 30)), 6); d = ImageDraw.Draw(q); d.rectangle([66, 70, 88, 78], fill=(14, 50, 24)); d.rectangle([73, 63, 81, 85], fill=(14, 50, 24)); d.rectangle([68, 72, 86, 76], fill=(130, 255, 140)); d.rectangle([75, 65, 79, 83], fill=(130, 255, 140)); IC['xam_totem'] = moldura(q)
tira = Image.new('RGBA', (96 * len(IC), 96))
for k, n in enumerate(IC): tira.paste(IC[n], (k * 96, 0))
tira.save('dist/img/hab8.png'); json.dump(list(IC), open('dist/img/hab8.json', 'w')); p = 'dist/hab_listas.js'; s = open(p).read(); H = json.loads(s[s.index('{'):s.rindex('}') + 1]); H['hab8'] = list(IC); open(p, 'w').write('window.HAB_TIRAS = ' + json.dumps(H, ensure_ascii=False) + ';\n')
import subprocess; subprocess.run([sys.executable, 'gpt/xama_icones.py'], check=True)   # ícones definitivos da xamã por cima dos provisórios
