"""Lunária 2 (dez/2026, pedido do dono): vila dos elfos noturnos maior e mais orgânica, inspirada (não copiada) nas vilas kaldorei
(poço da lua no centro, templo ao norte, salão-árvore como estalagem, casas-folha espalhadas por trilhas curvas, acampamento das sentinelas
com tendas em volta da fogueira, lago da lua com ponte, poleiro do hipogrifo, torres e arcos nas entradas).
- tira TODAS as rochas cinzentas do mapa (eram platôs bloqueados no meio do caminho) e pinta chão de floresta no lugar;
- trilhas curvas de pedra-lua (não mais a cruz reta); poucas lanternas (uma na frente de cada construção);
- construções bloqueiam quase inteiras (o herói não sobe mais em cima das casas);
- grava mask/top/road/water/statue/labels/NPCs no world.json.
Uso: python3 gpt/lunaria_vila2.py   (depois: tiles só da lunaria (top + one), lights.py, mapa_mundo.py)"""
import json, math, base64, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
exec(open('gpt/lunaria_vila.py').read().split('rng = np.random')[0].split('import json')[1].split('\n', 1)[1])   # pecas(), P, esc()
unpack = lambda G: np.unpackbits(np.frombuffer(base64.b64decode(G['data']), np.uint8))[:G['w'] * G['h']].reshape(G['h'], G['w']).astype(bool)
pack = lambda G: base64.b64encode(np.packbits(G.astype(np.uint8).ravel()).tobytes()).decode()
rng = np.random.default_rng(11)
W_, H_ = 4800, 2880; CX, CY, RX, RY = 2400, 1440, 1250, 830; CELL = 16; GW, GH = W_ // CELL, H_ // CELL
base = Image.open('px/world/lunaria_orig.png').convert('RGB'); top = Image.open('px/world/lunaria_top_orig.png').convert('RGBA')
wj = json.load(open('px/world/world.json')); orig = json.load(open('px/world/lunaria_orig.json')); R = wj['regions']['lunaria']
for k in ('mask', 'top', 'road', 'npcs', 'statue', 'labels', 'water'): R[k] = json.loads(json.dumps(orig[k]))
road0 = unpack(orig['road']); mask0 = unpack(orig['mask'])
yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
def ruido(e, s):
    n = np.random.default_rng(s).random((H_ // e + 3, W_ // e + 3)).astype(np.float32); return cv2.resize(n, (W_ + 3 * e, H_ + 3 * e), interpolation=cv2.INTER_CUBIC)[:H_, :W_]
px4 = lambda a: cv2.resize(cv2.resize(a, (W_ // 4, H_ // 4), interpolation=cv2.INTER_AREA), (W_, H_), interpolation=cv2.INTER_NEAREST)
up = lambda g: cv2.resize(g.astype(np.uint8), (W_, H_), interpolation=cv2.INTER_NEAREST).astype(bool)
b = np.array(base).astype(np.float32)
d = np.sqrt(((xx - CX) / RX) ** 2 + ((yy - CY) / RY) ** 2) + (ruido(70, 1) - .5) * .08
dentro = d < 1.0
# ---------- 1) fora com as rochas: platôs cinzentos viram chão de floresta (e deixam de bloquear)
n1 = px4(ruido(30, 2) + .5 * ruido(10, 3)); q1, q2 = np.quantile(n1, [.3, .72])
chao = np.where((n1 < q1)[..., None], np.float32([35, 45, 45]), np.where((n1 < q2)[..., None], np.float32([43, 57, 53]), np.float32([63, 79, 67])))
rr, gg, bb_ = b[..., 0], b[..., 1], b[..., 2]; mx, mn = b.max(2), b.min(2)
floresta = (mx - mn > 38) & ~((gg > rr) & (gg > bb_) & (mx < 110))   # roxo/turquesa das copas fica
rocha_px = ndimage.binary_dilation(up(mask0), iterations=6) & ~floresta
b[rocha_px] = chao[rocha_px]
mask = mask0.copy(); mask[:] = False   # recomeça a colisão: só o que eu puser bloqueia (a floresta nunca bloqueou)
# ---------- 2) clareira da vila: musgo noturno com florzinhas azuis
n2 = px4(ruido(28, 4) + .5 * ruido(9, 5)); a1, a2 = np.quantile(n2, [.33, .7])
musgo = np.where((n2 < a1)[..., None], np.float32([34, 52, 54]), np.where((n2 < a2)[..., None], np.float32([42, 64, 62]), np.float32([52, 76, 70])))
flor = px4((rng.random((H_, W_)) > .9984).astype(np.float32)) > .5; musgo[flor] = (120, 200, 255)
b[dentro] = musgo[dentro]
borda = dentro & ~ndimage.binary_erosion(dentro, iterations=5); b[borda] *= .82
t = np.array(top); t[d < 1.04, 3] = 0
# ---------- 3) estrada principal (L-O) atravessa a vila; dentro dela trilhas curvas de pedra-lua
road = road0.copy(); gy_, gx_ = np.mgrid[0:GH, 0:GW]
dv = np.sqrt(((gx_ * CELL + 8 - CX) / RX) ** 2 + ((gy_ * CELL + 8 - CY) / RY) ** 2)
road[dv < 1.0] = False   # a cruz reta antiga sai
trilha = np.zeros((H_, W_), np.uint8)
def curva(p0, p1, larg, curv=.18, s=0):
    (x0, y0), (x1, y1) = p0, p1; mx_, my_ = (x0 + x1) / 2, (y0 + y1) / 2; nx, ny = -(y1 - y0), x1 - x0
    k = curv * (1 if s % 2 else -1); cx_, cy_ = mx_ + nx * k, my_ + ny * k
    pts = [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx_ + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy_ + u * u * y1) for u in np.linspace(0, 1, 60)]
    cv2.polylines(trilha, [np.int32(pts)], False, 1, int(larg)); return pts
# estrada principal: liga as duas saídas da estrada antiga passando pela praça, com ondulação
ys_l = np.nonzero(road0[:, int((CX - RX - 40) // CELL)])[0]; ys_r = np.nonzero(road0[:, int((CX + RX + 40) // CELL)])[0]
el = (CX - RX - 60, ys_l.mean() * CELL + 8); er = (CX + RX + 60, ys_r.mean() * CELL + 8)
curva(el, (CX - 230, CY + 10), 92, .10, 1); curva((CX + 230, CY + 10), er, 92, .10, 0)
cv2.circle(trilha, (CX, CY), 250, 1, -1)   # praça do Poço da Lua
# ---------- 4) peças
ocup = []
def livre(x, y, w, h, pode_trilha=False):
    if not pode_trilha:
        sub = trilha[int(max(0, y - h * .45)):int(y + h * .45), int(max(0, x - w * .45)):int(x + w * .45)]
        if sub.any(): return False
    if math.hypot((x - CX) / RX, (y - CY) / RY) > .97: return False
    return all(abs(x - ox) * 2 > (w + ow) * .9 or abs(y - oy) * 2 > (h + oh) * .9 for _, ox, oy, ow, oh in ocup)
def sombra(x, y, w, h, a=110):
    s = Image.new('RGBA', (int(w) + 40, int(h) + 40)); ImageDraw.Draw(s).ellipse([20, 20, 20 + w, 20 + h], fill=(6, 4, 14, a))
    s = s.filter(ImageFilter.GaussianBlur(9)); camada_chao.alpha_composite(s, (int(x - w / 2 - 20 + 10), int(y - h / 2 - 20 + 12)))
def bloquear(im, x0, y0, fator):
    a = np.array(im)[..., 3] > 100
    if fator < 1: a = ndimage.binary_erosion(a, iterations=max(1, int(min(a.shape) * (1 - fator) / 2)))
    ys, xs = np.nonzero(a)
    for y, x in zip(ys[::2], xs[::2]):
        cx_, cy_ = (x0 + x) // CELL, (y0 + y) // CELL
        if 0 <= cy_ < GH and 0 <= cx_ < GW: mask[cy_, cx_] = True
camada_chao = Image.fromarray(b.clip(0, 255).astype(np.uint8)).convert('RGBA'); top = Image.fromarray(t)
def por(nome, x, y, larg, camada='top', col=.9, pode_trilha=False, tenta=True, sombra_=True):
    im = esc(P[nome], larg)
    if tenta and not livre(x, y, im.width, im.height, pode_trilha):
        ok = False
        for r in range(16, 400, 16):
            for a in np.linspace(0, 2 * math.pi, 16, endpoint=False):
                x2, y2 = x + r * math.cos(a), y + r * .75 * math.sin(a)
                if livre(x2, y2, im.width, im.height, pode_trilha): x, y, ok = x2, y2, True; break
            if ok: break
        if not ok: print('sem lugar', nome, int(x), int(y)); return None
    x0, y0 = int(x - im.width / 2), int(y - im.height / 2)
    if sombra_ and camada != 'chao': sombra(x, y, im.width * .9, im.height * .9)
    (top if camada == 'top' else camada_chao).alpha_composite(im, (x0, y0))
    if col: bloquear(im, x0, y0, col)
    ocup.append((nome, x, y, im.width, im.height)); return (x, y, im.width, im.height)
def reservar(x, y, w, h): ocup.append(('res', x, y, w, h))
# lago da lua (sudeste) com ponte: água escura com reflexo e margem de pedra
LX, LY, LRX, LRY = CX + 640, CY + 500, 135, 185
dl = np.sqrt(((xx - LX) / LRX) ** 2 + ((yy - LY) / LRY) ** 2) + (ruido(30, 9) - .5) * .1
lago = dl < 1; margem = (dl < 1.08) & ~lago
nl = px4(ruido(7, 10)); agua = np.where((nl > .62)[..., None], np.float32([44, 78, 128]), np.where((nl > .4)[..., None], np.float32([30, 56, 102]), np.float32([22, 42, 82])))
agua[(dl > .86)] = (56, 96, 140)
brilho = px4((rng.random((H_, W_)) > .9993).astype(np.float32)) > .5
cc = np.array(camada_chao).astype(np.float32)
cc[lago, :3] = agua[lago]; cc[lago & brilho, :3] = (170, 220, 255); cc[margem, :3] = (110, 118, 140)
camada_chao = Image.fromarray(cc.clip(0, 255).astype(np.uint8), 'RGBA')
lago_g = cv2.resize(lago.astype(np.uint8), (GW, GH), interpolation=cv2.INTER_AREA) > 0
reservar(LX, LY, LRX * 2 + 40, LRY * 2 + 40)
# trilhas até cada construção (portas), desenhadas antes das peças para elas desviarem
SITIOS = {   # nome: (peça, x, y, largura)
    'templo': ('templo', CX, CY - 540, 340), 'salao': ('casa_arvore', CX - 700, CY - 430, 380),
    'c1': ('casa', CX + 640, CY - 470, 220), 'c2': ('casa', CX - 1040, CY - 120, 210), 'c3': ('casa', CX + 1040, CY - 150, 210),
    'c4': ('casa', CX - 1000, CY + 330, 210), 'c5': ('casa', CX + 260, CY + 700, 200), 'c6': ('casa', CX - 300, CY + 700, 200),
}
porta = {}
ERX, ERY = 640, 400   # anel de trilha em volta da praça liga todas as construções
anel = [(CX + ERX * math.cos(u), CY + ERY * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 120)]
cv2.polylines(trilha, [np.int32(anel)], True, 1, 50)
for u in (-math.pi / 2, math.pi / 2): curva((CX + 240 * math.cos(u), CY + 240 * math.sin(u)), (CX + ERX * math.cos(u), CY + ERY * math.sin(u)), 54, .0, 0)
def no_anel(x, y):
    u = math.atan2((y - CY) / ERY, (x - CX) / ERX); return (CX + ERX * math.cos(u), CY + ERY * math.sin(u))
for i, (k, (nome, x, y, w)) in enumerate(SITIOS.items()):
    hh = esc(P[nome], w).height; dentro_anel = math.hypot((x - CX) / ERX, (y - CY) / ERY) < 1
    py = y + hh / 2 + 6 if (y < CY) != dentro_anel else y - hh / 2 - 6   # porta virada para o anel
    porta[k] = (x, py); curva(no_anel(x, py), (x, py), 42, .12, i)
# acampamento das sentinelas (sudoeste): clareira de terra batida com fogueira no meio
AX, AY = CX - 560, CY + 470
da = np.sqrt(((xx - AX) / 300) ** 2 + ((yy - AY) / 190) ** 2) + (ruido(30, 12) - .5) * .1
terra = da < 1; nt = px4(ruido(12, 13)); cc = np.array(camada_chao).astype(np.float32)
cc[terra, :3] = np.where((nt > .5)[..., None], np.float32([70, 62, 74]), np.float32([60, 54, 66]))[terra]
camada_chao = Image.fromarray(cc.clip(0, 255).astype(np.uint8), 'RGBA'); curva(no_anel(AX + 40, AY), (AX + 90, AY - 120), 42, .1, 3)
# trilha até o lago e a ponte sobre ele
curva(no_anel(LX - 260, LY - 60), (LX - 135, LY), 42, .1, 2); curva((LX + 135, LY), (CX + 960, CY + 380), 42, .1, 1)
b2 = np.array(camada_chao).astype(np.float32)
# pinta as trilhas: lajes irregulares de pedra-lua com junta escura (estilo pedra assentada, não grade)
tr = trilha.astype(bool) & ~lago
from scipy.spatial import cKDTree
pts = np.array([(x + rng.uniform(-7, 7), y + rng.uniform(-7, 7)) for y in range(0, H_ + 20, 18) for x in range(0, W_ + 20, 22)], np.float32)
q = np.stack(np.mgrid[0:H_:2, 0:W_:2][::-1], -1).reshape(-1, 2).astype(np.float32); _, lab = cKDTree(pts).query(q)
lab = cv2.resize(lab.reshape(H_ // 2, W_ // 2).astype(np.float32), (W_, H_), interpolation=cv2.INTER_NEAREST).astype(np.int64)
junta = (lab != np.roll(lab, 1, 0)) | (lab != np.roll(lab, 1, 1)); junta = ndimage.binary_dilation(junta) & ~ndimage.binary_erosion(junta, iterations=0) if False else ndimage.binary_dilation(junta)
tom = (lab * 2654435761 % 7).astype(np.int64)
pedra = np.stack([np.float32([152, 158, 180]), np.float32([140, 146, 170]), np.float32([128, 134, 158]), np.float32([146, 150, 172]), np.float32([134, 140, 162]), np.float32([158, 162, 184]), np.float32([122, 128, 150])])[tom]
luz = (cv2.Sobel(lab.astype(np.float32), cv2.CV_32F, 0, 1) != 0) & ~junta; pedra[junta] = (64, 66, 88)
b2[tr, :3] = pedra[tr]
bt = tr & ~ndimage.binary_erosion(tr, iterations=3); b2[bt, :3] = (58, 62, 80)
camada_chao = Image.fromarray(b2.clip(0, 255).astype(np.uint8), 'RGBA')
road |= cv2.resize(tr.astype(np.uint8), (GW, GH), interpolation=cv2.INTER_AREA) > 0
# construções (bloqueiam quase inteiras)
obj = {}
pc = por('poco', CX, CY, 250, 'chao', .66, pode_trilha=True, tenta=False); obj['poco'] = pc
for k, (nome, x, y, w) in SITIOS.items(): obj[k] = por(nome, x, y, w, 'top', .92)
tendas = []
for a in (180, 250, 320):   # 3 tendas em arco (o lado leste fica aberto para a trilha e para a vendedora de sabres)
    r = math.radians(a); tendas.append(por('tenda', AX + 225 * math.cos(r), AY + 140 * math.sin(r), 160, 'top', .9, pode_trilha=True, tenta=False))
tendas.append(por('tenda', AX - 120, AY + 165, 150, 'top', .9, pode_trilha=True, tenta=False))   # 4ª tenda no canto de baixo (saiu da lateral, a pedido do dono)
# fogueira: pedras em roda + brasas
fg = ImageDraw.Draw(camada_chao)
for k in range(10):
    a = 2 * math.pi * k / 10; x, y = AX + 34 * math.cos(a), AY + 26 * math.sin(a); fg.ellipse([x - 9, y - 7, x + 9, y + 7], fill=(96, 98, 118), outline=(30, 28, 40))
fg.ellipse([AX - 22, AY - 16, AX + 22, AY + 16], fill=(40, 22, 20))
for c, r_ in (((255, 120, 40), 15), ((255, 190, 80), 9), ((255, 245, 200), 4)): fg.ellipse([AX - r_, AY - r_ * .8, AX + r_, AY + r_ * .8], fill=c)
for x, y in [(AX - 20, AY + 92)]: por('banco', x, y, 80, 'chao', .7, pode_trilha=True, tenta=False)
reservar(AX, AY, 640, 400)   # nada de enfeite solto dentro do acampamento
mask[int((AY - 22) // CELL):int((AY + 22) // CELL) + 1, int((AX - 26) // CELL):int((AX + 26) // CELL) + 1] = True
# ponte sobre o lago (atravessa de oeste a leste; quem anda passa por cima)
ponte = por("ponte", LX, LY, 250, 'chao', 0, pode_trilha=True, tenta=False, sombra_=False)
torres = []
for lado in (-1, 1):   # torres de vigia nas entradas + arco sobre a estrada
    ex_, ey_ = (el if lado < 0 else er)
    torres.append(por('torre', ex_ + (-lado) * 150, ey_ - 170, 160, 'top', .9))
    por('arco', ex_ + (-lado) * 70, ey_ - 10, 220, 'top', 0, pode_trilha=True, tenta=False)
estat = por('estatua', CX - 330, CY - 210, 112, 'top', .8)
por('pedra_lua', CX + 330, CY - 210, 96, 'chao', .7)
for a in (150, 30, 210, 330): r = math.radians(a); por('banco', CX + 300 * math.cos(r), CY + 230 * math.sin(r), 84, 'chao', .7)
pl = por('poleiro', CX + 1010, CY + 300, 180, 'chao', .8)
# lanternas: só uma ao lado de cada porta (nada de fileira)
n_l = 0
for k, (x, y) in porta.items():
    if por('lanterna', x + 70, y, 54, 'top', .5, tenta=True): n_l += 1
# árvores lunares em volta da clareira e bosquinhos dentro; flores e cogumelos brilhando (não bloqueiam)
for k in range(34):
    a = 2 * math.pi * k / 34 + rng.uniform(-.06, .06); r = rng.uniform(.86, .98)
    por('arvore' if k % 3 else 'arvorezinha', CX + RX * r * math.cos(a), CY + RY * r * math.sin(a), int(rng.uniform(200, 270) if k % 3 else 150), 'top', .22)
for x, y in [(CX - 360, CY - 650), (CX + 380, CY - 690), (CX - 1150, CY + 80), (CX + 1150, CY + 80), (CX + 120, CY + 690), (CX - 820, CY + 680)]:
    por('arvore', x, y, 220, 'top', .22)
for nome, larg, qt in (('flores', 64, 22), ('cogumelos', 58, 18), ('arvorezinha', 120, 5)):
    for _ in range(qt):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(.3, .9)
        por(nome, CX + RX * r * math.cos(a), CY + RY * r * math.sin(a), larg, 'chao' if nome != 'arvorezinha' else 'top', 0 if nome != 'arvorezinha' else .25)
mask |= lago_g
if ponte:   # a ponte é caminho: libera a faixa dela por cima da água
    x, y, w, h = ponte; mask[int((y - h * .22) // CELL):int((y + h * .22) // CELL) + 1, int((x - w / 2) // CELL):int((x + w / 2) // CELL) + 1] = False
# borda da floresta fora da clareira continua livre como antes; mapa inteiro sem rochas
# ---------- NPCs
def frente(k): x, y = porta[k]; return [int(x - 40), int(y + (30 if y > CY - 300 and y < CY + 200 or y < CY else -30))]
pos = {'lirien': frente('salao'), 'aelyra': frente('templo'), 'thalion': frente('c2'), 'selene': frente('c1'), 'elandor': [CX + 200, CY + 300]}
for npc in R['npcs']:
    if npc['id'] in pos: npc['x'], npc['y'] = pos[npc['id']]
    if npc.get('gryph') and pl: npc['gryph'] = [int(pl[0]), int(pl[1])]; npc['x'], npc['y'] = int(pl[0] - 110), int(pl[1] + 10)
R['statue'] = [CX - 60, CY + 300]
R['labels'] = [{'k': 'label', 'x': CX, 'y': CY - 150, 't': 'Poço da Lua'}, {'k': 'label', 'x': AX, 'y': AY - 120, 't': 'Acampamento das Sentinelas'}, {'k': 'label', 'x': LX, 'y': LY - 190, 't': 'Lago da Lua'}]
R['acamp'] = [AX, AY]
# colisões redondas antigas (troncos/enfeites do mapa original): fora as que ficavam dentro da vila nova e em cima das rochas que sumiram (eram invisíveis)
R['cols'] = [c for c in orig['cols'] if c[0] == 'r' or not (math.hypot((c[0] - CX) / RX, (c[1] - CY) / RY) < 1.06 or (0 <= int(c[1]) < H_ and 0 <= int(c[0]) < W_ and rocha_px[int(c[1]), int(c[0])]))]
print('cols', len(orig['cols']), '->', len(R['cols']))
wt = unpack(R['water']); wt[:] = False; wt |= lago_g; R['water']['data'] = pack(wt); R['water']['kind'] = 'agua'
top_mask = np.array(top)[..., 3] > 100
R['mask']['data'] = pack(mask); R['road']['data'] = pack(road)
R['top']['data'] = pack(cv2.resize(top_mask.astype(np.uint8), (GW, GH), interpolation=cv2.INTER_AREA) > 0)
camada_chao.convert('RGB').save('px/world/lunaria.png'); top.save('px/world/lunaria_top.png')
json.dump(wj, open('px/world/world.json', 'w'))
print('ok', len(ocup), 'peças; lanternas', n_l, pos, 'sylvara ->', tendas[1] and [int(tendas[1][0]), int(tendas[1][1] + 80)])
