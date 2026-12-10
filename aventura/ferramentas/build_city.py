"""Build Vila de Aldren and Valsanthar from the user's city plans (scaled 3x), with a collision mask, NPCs, guards and patrols."""
import json, math, random, base64, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..')
import worldgen as WG
from props import tree
import mask as MK
SC = 4; PLAN = 1254; CW = 6016; CH = 5632; OX = 496; OY = 304
CELL = 16
def P(x, y): return (OX + x * SC, OY + y * SC)
ROAD = [(222, 206, 172), (190, 166, 126)]
def octagon_inside(size=PLAN):
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).polygon([(380, 24), (872, 24), (1226, 350), (1226, 895), (905, 1226), (350, 1226), (28, 895), (28, 350)], fill=255)
    return np.array(m) > 0
def build(rid, plan, kind, exits, npcs, labels, statue):
    rnd = random.Random(sum(map(ord, rid)))
    g1 = WG.ground([(74, 112, 52), (90, 132, 60), (106, 148, 68), (124, 164, 80), (150, 186, 96)] if kind == 'human' else
                   [(124, 112, 46), (150, 136, 58), (174, 158, 72), (198, 180, 92), (222, 204, 120)], seed=11 if kind == 'human' else 71)
    im = Image.new('RGB', (CW, CH))
    for gy in range(0, CH, g1.height):
        for gx in range(0, CW, g1.width): im.paste(g1, (gx, gy))   # chão repetido em toda a cidade (antes sobrava faixa preta)
    dr = ImageDraw.Draw(im, 'RGBA')
    gate = P(627, 1254)
    # roads around the walls to the south gate
    sides = [e['side'] for e in exits]
    def road(pts): WG.path(dr, pts, 70, ROAD[0], ROAD[1]); WG.road_noise(dr, pts, 70, ROAD[1], 900)
    road([(gate[0], CH), (gate[0], gate[1] - 30)])
    if kind == 'human':   # portões laterais da muralha ligados às estradas de fora
        GY = OY + 672 * SC
        if 'W' in sides: road([(260, GY), (OX + 60 * SC, GY)])
        if 'E' in sides: road([(CW - 260, GY), (OX + 1194 * SC, GY)])
    if 'W' in sides or 'N' in sides: road([(0 if 'W' in sides else 260, CH // 2), (260, CH // 2), (260, CH - 110), (gate[0], CH - 110)])
    if 'E' in sides: road([(CW, CH // 2), (CW - 260, CH // 2), (CW - 260, CH - 110), (gate[0], CH - 110)])
    if 'N' in sides: road([(gate[0], 0), (gate[0], 110), (260, 110), (260, CH // 2)])
    cols = []
    # border trees with openings at the exits
    pal = [(30, 70, 34), (46, 100, 46), (70, 130, 56), (110, 160, 80)] if kind == 'human' else [(120, 70, 20), (184, 124, 30), (228, 172, 50), (252, 222, 110)]
    def gapat(x, y):
        return (('W' in sides and x < 200 and abs(y - CH / 2) < 200) or ('E' in sides and x > CW - 200 and abs(y - CH / 2) < 200) or
                ('N' in sides and y < 200 and abs(x - CW / 2) < 200) or (y > CH - 200 and abs(x - CW / 2) < 200 and 'S' in sides))
    for k in range(0, CW, 70):
        for (x, y) in ((k, 40), (k, CH - 40)):
            if not gapat(x, y): r = rnd.randint(34, 46); tree(dr, x, y, r, pal); cols.append([x, y, int(r * .8)])
    for k in range(0, CH, 70):
        for (x, y) in ((40, k), (CW - 40, k)):
            if not gapat(x, y): r = rnd.randint(34, 46); tree(dr, x, y, r, pal); cols.append([x, y, int(r * .8)])
    for _ in range(420):
        x, y = rnd.randrange(120, CW - 120), rnd.randrange(120, CH - 120)
        if OX - 160 < x < OX + PLAN * SC + 160 and OY - 160 < y < OY + PLAN * SC + 220: continue
        if abs(x - 260) < 110 or abs(x - (CW - 260)) < 110 or abs(y - 110) < 110 or abs(y - (CH - 110)) < 110 or abs(x - gate[0]) < 110 or abs(y - CH / 2) < 90 or abs(y - (OY + 672 * SC)) < 110: continue
        r = rnd.randint(26, 40); tree(dr, x, y, r, pal); cols.append([x, y, int(r * .78)])
    # the plan itself
    pl = Image.open(plan).convert('RGB').resize((PLAN * SC, PLAN * SC), Image.NEAREST)
    im.paste(pl, (OX, OY))
    top = None; GH = None
    if True:   # cidade desenhada do zero em pixel art, com o traçado da planta
        import pixelcity
        im, topim, tg, GH, cena = pixelcity.run(im, plan, OX, OY, SC, CW, CH, CELL, cols=cols, kind=kind)
        json.dump(cena, open(f'../px/world/{rid}_cena.json', 'w'))   # lista das peças por camada (para editar depois)
        topim.save(f'../px/world/{rid}_top.png', optimize=True)
        top = {'cell': CELL, 'w': tg.shape[1], 'h': tg.shape[0], 'data': base64.b64encode(np.packbits(tg.astype(np.uint8).ravel()).tobytes()).decode()}
    im.save(f'../px/world/{rid}.png', optimize=True)
    # collision mask: plan (blocked buildings, walls, water, trees) + everything walkable outside it
    a, M = MK.build(plan, kind, soft=(kind == 'human'))
    if kind == 'human':     # outside the octagon wall nothing blocks (fields, grass)
        ins = octagon_inside(); walls = MK.walls('human')
        n = M.shape[0]
        for y in range(n):
            for x in range(n):
                py, px = min(PLAN - 1, y * 4 + 2), min(PLAN - 1, x * 4 + 2)
                if not ins[py, px] and not walls[y * 4:(y + 1) * 4, x * 4:(x + 1) * 4].any(): M[y, x] = False
    gw, gh = CW // CELL, CH // CELL
    G = np.zeros((gh, gw), np.uint8)
    for y in range(M.shape[0]):
        for x in range(M.shape[1]):
            if M[y, x]:
                gy, gx = OY // CELL + y, OX // CELL + x   # one plan mask cell (4 px) = one 16-unit cell
                if gy < gh and gx < gw: G[gy, gx] = 1
    if GH is not None: G = GH.astype(np.uint8)
    bits = np.packbits(G.reshape(-1))
    mask = {'cell': CELL, 'w': gw, 'h': gh, 'data': base64.b64encode(bits.tobytes()).decode()}
    return {'labels': [{'k': 'label', 'x': P(*xy)[0], 'y': P(*xy)[1], 't': t} for xy, t in labels], 'id': rid, 'cont': 'aldren', 'name': None, 'lvl': None,
            'img': f'img/world/{rid}.png', 'w': CW, 'h': CH, 'exits': exits, 'cols': cols, 'spawns': [], 'nodes': [], 'props': [],
            'npcs': npcs, 'safe': True, 'statue': list(P(*statue)), 'mask': mask, 'plan': True, **({'top': top} if top else {})}
def pnpc(i, x, y, **kw):
    X, Y = P(x, y); d = {'id': i, 'x': X, 'y': Y}; d.update(kw)
    if 'gryph' in kw: d['gryph'] = list(P(*kw['gryph']))
    if 'patrol' in kw: d['patrol'] = [list(P(*q)) for q in kw['patrol']]
    if 'horses' in kw: d['horses'] = [list(P(hx, hy)) + [c, r] for hx, hy, c, r in kw['horses']]
    return d
if __name__ == '__main__':
    w = json.load(open('../px/world/world.json'))
    V = build('vila', 'human.png', 'human', w['regions']['vila']['exits'], [
        pnpc('mirena', 627, 440), pnpc('hilda', 345, 1010), pnpc('garrik', 698, 474, gryph=(730, 468)), pnpc('rolan', 549, 479, horses=[(592, 501, 0, 1), (592, 515, 1, 2)]), pnpc('brann', 1000, 640),
        pnpc('elena', 250, 405), pnpc('tobias', 260, 860), pnpc('yorik', 300, 655), pnpc('orivaldo', 990, 470),
        pnpc('gd_h1', 598, 1185, guard='up'), pnpc('gd_h2', 656, 1185, guard='up'), pnpc('gd_h3', 598, 1265, guard='down'), pnpc('gd_h4', 656, 1265, guard='down'),
        pnpc('gd_h2', 600, 425, guard='down'), pnpc('gd_h3', 654, 425, guard='down'), pnpc('gd_h1', 565, 590, guard='down'), pnpc('gd_h4', 690, 720, guard='up'),
        pnpc('mt_h1', 627, 1150, patrol=[(627, 1150), (627, 775), (545, 700), (545, 610), (627, 540), (627, 470)]),
        pnpc('mt_h3', 80, 655, patrol=[(70, 655), (520, 655), (627, 545), (735, 655), (1185, 655)]),
        pnpc('mt_h2', 627, 1300, patrol=[(627, 1300), (-50, 1300), (-50, 640)]),
    ], [((627, 470), 'Castelo de Aldren'), ((627, 585), 'Praça da Fonte'), ((300, 840), 'Mercado'), ((345, 970), 'Taverna do Javali'),
        ((1060, 560), 'Forja'), ((250, 200), 'Catedral'), ((855, 980), 'Campo de Treino'), ((990, 300), 'Jardim Arcano'), ((549, 486), 'Estábulo')], (627, 655))
    V['name'] = 'Vila de Aldren'; V['grid'] = w['regions']['vila']['grid']
    E = build('valsanthar', 'elf.png', 'elf', w['regions']['valsanthar']['exits'], [
        pnpc('velanis', 627, 330), pnpc('faelan', 595, 1130), pnpc('ithren', 175, 300), pnpc('sylvaris', 300, 960), pnpc('lorien', 760, 1185),
        pnpc('caelan', 1090, 1010, gryph=(1150, 1060)), pnpc('saelis', 250, 920), pnpc('tarel', 1016, 1092),
        pnpc('gd_e1', 596, 1195, guard='up'), pnpc('gd_e2', 658, 1195, guard='up'), pnpc('gd_e3', 590, 1268, guard='down'), pnpc('gd_e4', 664, 1268, guard='down'),
        pnpc('gd_e1', 590, 360, guard='down'), pnpc('gd_e2', 664, 360, guard='down'), pnpc('gd_e3', 560, 560, guard='down'), pnpc('gd_e4', 694, 560, guard='down'),
        pnpc('mt_e1', 627, 1150, patrol=[(627, 1150), (627, 790), (520, 730), (520, 580), (627, 520), (627, 420)]),
        pnpc('mt_e2', 627, 1300, patrol=[(627, 1300), (-50, 1300), (-50, 640)]),
    ], [((627, 230), 'Palácio do Sol'), ((627, 540), 'Fonte do Sol'), ((1040, 300), 'Templo da Estrela'), ((280, 880), 'Bazar Sanvari'),
        ((850, 900), 'Salão Rubro'), ((1120, 920), 'Ninho dos Grifos'), ((175, 120), 'Círculo Arcano')], (627, 760))
    E['name'] = 'Valsanthar'; E['grid'] = w['regions']['valsanthar']['grid']; E['faction'] = 'sanvari'
    op = MK.orc_p
    old_r = w['regions']['rakkgor']
    O = build('rakkgor', 'orc.png', 'orc', old_r['exits'], [
        pnpc('thrakka', *op(607, 335)), pnpc('moktal', *op(300, 410)), pnpc('borga', *op(470, 760)), pnpc('grok', *op(330, 960)),
        pnpc('uzra', *op(607, 1080)),
    ], [(op(607, 300), "Salão de Thrakka"), (op(610, 470), 'Arena do Clã'), (op(300, 260), 'Círculo dos Ancestrais'), (op(940, 260), 'Forja de Guerra'),
        (op(470, 820), 'Mercado'), (op(200, 880), 'Toca do Grok'), (op(900, 620), 'Campo de Treino')], op(607, 900))
    O['name'] = "Rakk'Gor"; O['grid'] = old_r['grid']; O['faction'] = 'gor'; O['cont'] = 'alem'
    w['regions']['vila'] = V; w['regions']['valsanthar'] = E; w['regions']['rakkgor'] = O
    json.dump(w, open('../px/world/world.json', 'w'))
    print('ok', V['statue'], E['statue'])
