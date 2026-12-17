# Capital, portão do castelo v2 (dono, dez/2026): parte do vila.png/top ORIGINAL (backup do capital.py) e
# - portão 30% maior que o original (sc .8 -> 1.04 da peça cheia), com a base encostada no fosso;
# - o fosso passa INTEIRO por baixo da ponte (a faixa de pedra entre os dois fossos virou água) e a ponte levadiça atravessa o fosso todo;
# - na camada de cima só ficam as torres e o arco do portão (a passagem fica embaixo do herói, nada cobre o jogador);
# - bandeiras que boiavam no fosso tiradas; máscara/água/topo refeitos na área; guardas e o Comandante Aldric reposicionados.
# Uso: python3 city/castelo_portao2.py <vila_orig.png> <vila_top_orig.png> <world_orig.json>
import json, base64, os, sys, shutil, numpy as np, cv2
from PIL import Image
SRC = [os.path.abspath(a) for a in sys.argv[1:4]]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from montar import peca, orient
base = Image.open(SRC[0]).convert('RGBA'); top = Image.open(SRC[1]).convert('RGBA'); wj = json.load(open(SRC[2])); R = wj['regions']['vila']; C = 16
un = lambda G: np.unpackbits(np.frombuffer(base64.b64decode(G['data']), np.uint8))[:G['w'] * G['h']].reshape(G['h'], G['w']).astype(bool)
pk = lambda M: base64.b64encode(np.packbits(M.astype(np.uint8).ravel()).tobytes()).decode()
mask, tmask, water = un(R['mask']), un(R['top']), un(R['water'])
b = np.array(base); t = np.array(top)
CX = 5350
# 1) bandeiras fora do fosso
for (x, y, w, h, d) in ((5113, 1819, 73, 32, -100), (5513, 1819, 73, 32, 110)):
    b[y - 6:y + h + 6, x - 6:x + w + 6] = b[y - 6:y + h + 6, x - 6 + d:x + w + 6 + d]; t[y - 6:y + h + 6, x - 6:x + w + 6, 3] = 0
# 1b) apaga o portão e a ponte antigos: copia o mesmo trecho de muralha/pátio mais à esquerda e o caminho de pedra mais abaixo
b[1596:1686, 5190:5510] = b[1506:1596, 5190:5510]; t[1596:1686, 5190:5510] = t[1506:1596, 5190:5510]   # pátio: o calçamento logo acima
b[1686:1768, 5190:5350] = b[1686:1768, 5190 - 300:5350 - 300]; t[1686:1768, 5190:5350] = t[1686:1768, 5190 - 300:5350 - 300]   # muralha + grama: o pedaço da esquerda
b[1686:1768, 5350:5510] = b[1686:1768, 5350 + 300:5510 + 300]; t[1686:1768, 5350:5510] = t[1686:1768, 5350 + 300:5510 + 300]   # e o da direita
b[1930:2006, 5272:5430] = b[2010:2086, 5272:5430]
for x0 in (5160, 5460):   # restos de lampião que vieram junto com o calçamento copiado
    b[1615:1686, x0:x0 + 80] = b[1615:1686, x0 - 90:x0 - 10]; t[1615:1686, x0:x0 + 80] = t[1615:1686, x0 - 90:x0 - 10]
# 2) fosso contínuo: a faixa de pedra entre os fossos vira água (com a borda de cima e de baixo do fosso seguindo reto)
FX0, FX1, FY0, FY1 = 5272, 5430, 1742, 1932
b[FY0:FY1, FX0:FX1] = b[FY0:FY1, FX0 - 170:FX1 - 170]
t[FY0 - 40:FY1, FX0:FX1, 3] = 0
# 3) portão maior, base no fosso
o = orient(peca('portao_castelo'), 0); s = 1.3; w, h = round(o.width * s), round(o.height * s); X, Y = int(CX - w / 2), int(FY0 + 26 - h)
p = o.resize((w, h), Image.LANCZOS); a = np.array(p); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); pim = Image.fromarray(a)
base = Image.fromarray(b); base.alpha_composite(pim, (X, Y))
ac = a.copy(); ac[int(h * .46):, int(w * .27):int(w * .73), 3] = 0   # em cima: tudo menos a passagem (o herói anda por cima dela)
t[Y + int(h * .46):FY0 + 40, X + int(w * .27):X + int(w * .73), 3] = 0   # muralha copiada não pode passar por cima da passagem
top = Image.fromarray(t); top.alpha_composite(Image.fromarray(ac), (X, Y))
# 4) ponte levadiça atravessando o fosso inteiro
pb = orient(peca('ponte_levadica'), 1); BH = FY1 - FY0 + 46; BW = round(pb.width * BH / pb.height)
pq = np.array(pb.resize((BW, BH), Image.LANCZOS)); pq[..., 3] = np.where(pq[..., 3] > 110, 255, 0)
BX, BY = int(CX - BW / 2), FY0 - 18; base.alpha_composite(Image.fromarray(pq), (BX, BY))
# 5) máscara, água e topo da área mexida
gx0, gy0, gx1, gy1 = (X - 40) // C, (Y - 40) // C, (X + w + 40) // C + 1, (FY1 + 20) // C + 1
mask[gy0:gy1, gx0:gx1] = False
pm = a[..., 3] > 0; bm = pm.copy(); bm[:, int(w * .27):int(w * .73)] = False; bm = cv2.erode(bm.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
orig_mask = un(json.load(open(SRC[2]))['regions']['vila']['mask'])
for gy in range(gy0, gy1):
    for gx in range(gx0, gx1):
        x0, y0 = gx * C, gy * C
        if y0 < Y or x0 + C <= X or x0 >= X + w: mask[gy, gx] = orig_mask[gy, gx] if not (FY0 <= y0 < FY1) else mask[gy, gx]
        sub = bm[max(0, y0 - Y):max(0, y0 - Y + C), max(0, x0 - X):max(0, x0 - X + C)]
        if sub.size and sub.mean() > .35: mask[gy, gx] = True
        if FY0 <= y0 + 8 < FY1:   # fosso: água bloqueia, menos o tabuleiro da ponte
            na_ponte = BX + BW * .2 <= x0 + 8 <= BX + BW * .8
            if not na_ponte and (x0 + 8 < X or x0 + 8 > X + w or orig_mask[gy, gx] or FX0 <= x0 + 8 < FX1): mask[gy, gx] = True; water[gy, gx] = True
            if na_ponte: mask[gy, gx] = False; water[gy, gx] = False
ta = np.array(top)[..., 3] > 100
for gy in range(gy0 - 3, gy1):
    for gx in range(gx0, gx1): tmask[gy, gx] = ta[gy * C:gy * C + C, gx * C:gx * C + C].any()
R['mask']['data'] = pk(mask); R['top']['data'] = pk(tmask); R['water']['data'] = pk(water)
# 6) NPCs: guardas nos pés da ponte e nos lados do portão (lado de dentro); Comandante no pátio logo depois do portão
for n in R['npcs']:
    if n['id'] in ('gd_h1', 'gd_h2') and n['y'] in (1845, 1968): n.update(x=CX - 95 if n['id'] == 'gd_h1' else CX + 95, y=FY1 + 40, guard='down')
    if n['id'] in ('gd_h3', 'gd_h4') and n['y'] == 1580: n.update(x=X + 20 if n['id'] == 'gd_h3' else X + w - 20, y=Y - 34, guard='down')
base.convert('RGB').save('../px/world/vila.png'); top.save('../px/world/vila_top.png')
json.dump(wj, open('../px/world/world.json', 'w')); shutil.copy('../px/world/world.json', '../dist/data/world.json')
from PIL import Image; REG = 'vila'; src = open('integrar_capital.py').read(); exec(src[src.index('T = 2048'):].replace("print('ok', len(npcs),", "print('ok', 0,"))
print('portão', (X, Y, w, h), 'ponte', (BX, BY, BW, BH), 'aldric ->', (CX, Y - 60))
