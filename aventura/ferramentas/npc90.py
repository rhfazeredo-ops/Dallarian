"""NPCs vistos EXATAMENTE de cima (90°) feitos pelo dono, a partir de UMA pose (braços esticados para a frente).
Recorta os braços abaixo do tronco, sobe-os para o lado do corpo (braço abaixado) e anima: parado (respira), andando
(pés de pes.py saindo do corpo como nos heróis + braços balançando ao contrário das pernas + corpo subindo 1 px).
4 direções = a mesma vista girada. Entra no FIM de img/npcs.png (slots novos) e remapeia os ids no npcsheet.js.
Uso: python3 gpt/npc90.py <folha.png> <id0,id1,...> [F]   (ids = nomes dos slots novos, na ordem da folha: linha a linha)
Depois: python3 gpt/npc90_ids.py para apontar cid_* para os slots novos."""
import sys, json, re, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build, pes
C = 96; SRC, NOMES = sys.argv[1], sys.argv[2].split(','); F = float(sys.argv[3]) if len(sys.argv) > 3 else .145
INTEIRO = len(sys.argv) > 4 and sys.argv[4] == 'inteiro'   # vendedor segurando mercadoria / aventureiro armado: braços ficam como estão (só pés e corpo subindo)
def pe(cal=(70, 46, 32), bot=(96, 62, 38)):   # sapato simples (sem o punho dourado dos heróis)
    sh = lambda c, k: tuple(min(255, int(v * k)) for v in c) + (255,)
    im = Image.new('RGBA', (8, 12)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, 7, 11], 3, fill=pes.INK)
    d.rounded_rectangle([1, 1, 6, 10], 2, fill=sh(bot, 1)); d.line([(2, 3), (2, 8)], fill=sh(bot, 1.35)); d.line([(5, 4), (5, 9)], fill=sh(bot, .7))
    return im.resize((9, 13), Image.NEAREST)
pes.pe = pe
a = np.array(Image.open(SRC).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 140) & (g > r + 60) & (g > b + 60)
fig = ~verde; lab, n = ndimage.label(fig); t = ndimage.sum(fig, lab, range(1, n + 1))
ids = [i + 1 for i in range(n) if t[i] > 5000]
cm = ndimage.center_of_mass(fig, lab, ids); ordem = sorted(zip(ids, cm), key=lambda e: (round(e[1][0] / 200), e[1][1]))
assert len(ordem) == len(NOMES), (len(ordem), len(NOMES))
ordem = [(o, nm) for o, nm in zip(ordem, NOMES) if nm != '-']   # '-' = pular este da folha
NOMES = [nm for _, nm in ordem]; ordem = [o for o, _ in ordem]
gfix = np.where(ndimage.binary_dilation(verde, iterations=2) & fig, np.minimum(g, np.maximum(r, b)), g)
RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8)
def preparar(i):
    sl = ndimage.find_objects(lab)[i - 1]; m = lab[sl] == i; sub = RGBA[sl].copy(); sub[~m, 3] = 0; h, w = m.shape
    # tronco: coluna do meio, de cima até o primeiro buraco (entre os braços só tem verde)
    if INTEIRO:
        d = ndimage.gaussian_filter(ndimage.distance_transform_edt(m), 8); cy, cx = np.unravel_index(np.argmax(d), d.shape)
        return ('inteiro', sub, int(cx), int(cy))
    cx = int(round(np.nonzero(m)[1].mean())); col = m[:, cx - 3:cx + 4].all(1); yc = int(np.argmin(col[int(h * .3):]) + int(h * .3)) if not col[int(h * .3):].all() else h
    corpo = sub.copy(); corpo[yc:, :, 3] = 0
    L = h - yc; mao = sub.copy(); mao[:h - int(L * .5), :, 3] = 0   # só a mão (ponta do braço); o antebraço some
    mE, mD = mao.copy(), mao.copy(); mE[:, cx:, 3] = 0; mD[:, :cx, 3] = 0
    def solta(mm):   # recorta a mão e devolve (img, x do centro, largura)
        ys, xs = np.nonzero(mm[..., 3]); return mm[ys.min():ys.max() + 1, xs.min():xs.max() + 1], (xs.min() + xs.max()) / 2, xs.max() - xs.min()
    lin = np.nonzero(corpo[..., 3][: yc].any(0))[0]   # largura do corpo (ombros)
    return corpo, solta(mE), solta(mD), lin.min(), lin.max(), cx, int(yc * .55), yc
def compor(P, sE, sD, bob):
    if isinstance(P[0], str):
        _, sub, cx, cy = P; h, w = sub.shape[:2]; S = int(max(w, h) * 1.6); q = Image.new('RGBA', (S, S)); q.alpha_composite(Image.fromarray(sub), (S // 2 - cx, S // 2 - cy + bob)); return q
    corpo, (hE, _, wE), (hD, _, wD), x0, x1, cx, cy, yc = P; h, w = corpo.shape[:2]; S = int(max(w, h) * 1.6); q = Image.new('RGBA', (S, S))
    ox, oy = S // 2 - cx, S // 2 - cy + bob; my = yc - 6   # mão na ponta da manga, ao lado do quadril (por cima do corpo)
    q.alpha_composite(Image.fromarray(corpo), (ox, oy))
    for hm, xm, s in ((hE, x0 + wE * .45, sE), (hD, x1 - wD * .45, sD)):
        hi = Image.fromarray(hm); hi = hi.resize((int(hi.width * .8), int(hi.height * .8)), Image.LANCZOS)
        q.alpha_composite(hi, (int(ox + xm - hi.width / 2), int(oy + my - hi.height * .35 + s)))
    return q
folha = Image.open('../dist/img/npcs.png').convert('RGBA') if False else Image.open('dist/img/npcs.png').convert('RGBA')
S0 = json.loads(open('dist/npcsheet.js').read().split('=', 1)[1].strip().rstrip(';'))
k0 = max(S0['ids'].values(), default=-1) + 1; tot = k0 + len(NOMES); linhas = -(-tot // 6)
nova = Image.new('RGBA', (C * 36, C * 4 * linhas)); nova.alpha_composite(folha)
KS = (0, 3, 1, 2)
def cel(img):
    c = Image.new('RGBA', (C, C)); c.alpha_composite(img, (C // 2 - img.width // 2, C // 2 - img.height // 2 + 4)); return c
for j, (i, _) in enumerate(ordem):
    P = preparar(i); A = 0 if isinstance(P[0], str) else max(8, int(P[7] * .12))   # balanço do braço
    poses = [(0, 0, 0), (-3, -3, 0), (A, -A, -6), (0, 0, -6), (-A, A, -6), (0, 0, 0)]   # (braço esq, braço dir, sobe) idle0, idle1, passo+, meio, passo-, meio
    passos = [0, 0, 1, 0, 3, 0]
    vis = {}
    for ri in range(4):
        for f, (sE, sD, bob) in enumerate(poses):
            im = compor(P, sE, sD, bob); im = Image.fromarray(np.rot90(np.array(im), KS[ri]).copy()); vis[ri, f] = cel(build.shrink(im, F))
    if A == 0:   # segurando algo / armado: pernas POR BAIXO do corpo (dono): mede o alcance num corpo de mentira pequeno, pés quase escondidos
        prox = Image.new('RGBA', (C, C)); ImageDraw.Draw(prox).ellipse([C // 2 - 9, C // 2 - 9, C // 2 + 9, C // 2 + 9], fill=(0, 0, 0, 255))
        legs = pes.fazer([prox] * 4, C, lat=3, frente=-4, tras=-4)
    else: legs = pes.fazer([vis[ri, 0] for ri in range(4)], C, lat=3, frente=1, tras=0)   # pernas juntas (não tão largas)
    k = k0 + j; x0, y0 = (k % 6) * C * 6, (k // 6) * C * 4
    for ri in range(4):
        for f in range(6):
            c = Image.new('RGBA', (C, C)); c.alpha_composite(legs(ri, passos[f])); c.alpha_composite(vis[ri, f]); nova.alpha_composite(c, (x0 + f * C, y0 + ri * C))
    S0['ids'][NOMES[j]] = k
nova.save('dist/img/npcs.png', optimize=True)
open('dist/npcsheet.js', 'w').write('window.NPC_SHEET = ' + json.dumps(S0) + ';\n')
prev = Image.new('RGBA', (C * 6, C * 4 * len(NOMES)), (90, 120, 80, 255))
for j in range(len(NOMES)):
    k = k0 + j; prev.alpha_composite(nova.crop(((k % 6) * C * 6, (k // 6) * C * 4, (k % 6) * C * 6 + C * 6, (k // 6) * C * 4 + C * 4)), (0, j * C * 4))
prev.save('/tmp/npc90_prev.png'); print('ok', k0, tot, nova.size)
