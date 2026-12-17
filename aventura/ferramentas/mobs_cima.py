"""Folhas de monstro a partir das vistas de cima do dono (fundo verde, cabeça para BAIXO), por grade.
Cada monstro: (nome, tipo de ataque, tamanho alvo em px, célula, pernas?). Direções por rotação (câmera 90°).
tipo: corte | pancada | estocada | tiro | bote (avanço sem efeito) | magia (pulsa, sem avanço).
Uso: python3 gpt/mobs_cima.py kobolds | bosque"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build, pes
FOLHAS = {
  'kobolds': ('ref_ui/kobolds_cima.png', 3, 2, [('dg_kobold', 'pancada', 50, 112, True), ('dg_kobold_cavador', 'pancada', 52, 112, True), ('dg_kobold_furtivo', 'corte', 46, 112, True),
              ('dg_kobold_xama', 'tiro', 52, 112, True), ('dg_besouro', 'bote', 54, 112, False), ('dgb_minas', 'pancada', 104, 176, True)]),
  'chefes1': ('ref_ui/chefes1_cima.png', 3, 2, [('lobo_rei', 'bote', 100, 160, False), ('golem_anciao', 'pancada', 122, 208, True), ('boss_rei_vorath', 'corte', 122, 208, True),
              ('boss_tyrvax', 'bote', 150, 240, False), ('rare_rasga_areia', 'bote', 108, 160, False), ('rare_hidra_lodo', 'bote', 110, 192, False)]),
  'chefes2': ('ref_ui/chefes2_cima.png', 3, 2, [('rare_cervo_trovao', 'estocada', 108, 160, False), ('rare_mae_musgo', 'pancada', 112, 192, True), ('rare_olho_vazio', 'magia', 100, 160, False),
              ('rare_yeti', 'pancada', 110, 192, True), ('rare_rainha_carnivora', 'bote', 110, 160, False), ('rare_escaravelho_rei', 'estocada', 100, 192, False)]),
  'chefes3': ('ref_ui/chefes3_cima.png', 2, 2, [('rare_rei_pantera', 'bote', 104, 160, False), ('rare_colosso_cristal', 'pancada', 114, 192, True), ('rare_lorde_espectral', 'corte', 112, 192, False),
              ('rare_senhor_tempestade', 'magia', 114, 160, False)]),
  'chefes_raid': ('ref_ui/raid_chefes_cima.png', 2, 2, [('rdb_maelor', 'magia', 130, 192, True), ('rdb_syrith', 'bote', 150, 208, False), ('rdb_ignarok', 'pancada', 140, 208, True),
              ('rdb_nyxaros', 'bote', 260, 288, False)]),
  'raid': ('ref_ui/raid_mobs_cima.png', 4, 2, [('rd_dragonete', 'bote', 62, 112, False), ('rd_cuspidor', 'tiro', 64, 112, False), ('rd_draconato', 'corte', 58, 112, True), ('rd_guardiao', 'pancada', 86, 144, True),
              ('rd_ovo', 'magia', 54, 112, False), ('rd_oraculo', 'magia', 62, 112, False), ('rd_serpe', 'bote', 70, 112, False), ('rd_cultista', 'pancada', 54, 112, True)]),
  'lobos': ('ref_ui/lobos_cima.png', 2, 2, [('lobo', 'bote', 88, 112, False), ('lobo_sombrio', 'bote', 90, 112, False), ('lobo_gelo', 'bote', 90, 112, False), ('dg_lobo_inverno', 'bote', 94, 112, False)]),
  'historia': ('ref_ui/historia_mobs_cima.png', 3, 2, [('hs_cultista', 'corte', 60, 112, True), ('hs_iniciado', 'pancada', 64, 112, True), ('hs_oraculo', 'magia', 64, 112, True),
              ('hs_draconato', 'estocada', 66, 112, True), ('hs_dragonete', 'bote', 78, 112, False), ('hs_cavaleiro', 'corte', 64, 112, True)]),
  'chefes_historia': ('ref_ui/historia_chefes_cima.png', 2, 1, [('hs_arauto', 'magia', 140, 208, True), ('hs_guardiao', 'pancada', 150, 208, True)]),
  'bosque': ('ref_ui/bosque_cima.png', 2, 2, [('enguia', 'bote', 62, 112, False), ('elemental', 'magia', 36, 112, False), ('serpe_ancia', 'bote', 130, 160, False), None]),
}
FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
def cortar(src, cols, rows):
    a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g > 190) & (r < 90) & (b < 90) & (g - r > 120)
    lab, n = ndimage.label(verde); bid = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); t = ndimage.sum(verde, lab, range(1, n + 1))
    fundo = np.isin(lab, [i for i in bid if i] + list(1 + np.nonzero(t > LIMIAR)[0])); fig = ~fundo
    borda = ndimage.binary_dilation(fundo, iterations=2) & fig; gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g)
    RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8); H, W = fig.shape; out = []
    lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); cm = ndimage.center_of_mass(fig, lf, range(1, nf + 1))
    grandes = [i for i in range(nf) if tf[i] > 1500]
    dono = {}   # cada pedaço vai para a célula do pedaço grande mais perto (o rabo que passa da linha da grade fica com o dono)
    for i in range(nf):
        if tf[i] < 20: continue
        j = min(grandes, key=lambda g_: (cm[g_][0] - cm[i][0]) ** 2 + (cm[g_][1] - cm[i][1]) ** 2) if i not in grandes else i
        cel = int(cm[j][0] // (H / rows)) * cols + int(cm[j][1] // (W / cols)); dono.setdefault(cel, []).append(i + 1)
    for k in range(cols * rows):
        if k not in dono: out.append(None); continue
        f = np.isin(lf, dono[k]); ys, xs = np.nonzero(f); sub = RGBA.copy(); sub[~f, 3] = 0; sub = sub[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        m = sub[..., 3] > 0; d = ndimage.distance_transform_edt(m); cy, cx = np.unravel_index(np.argmax(ndimage.gaussian_filter(d, 6)), d.shape)
        if CENTRO_CAIXA: cy, cx = sub.shape[0] // 2, sub.shape[1] // 2   # chefes grandes: centro da figura inteira (cabe na célula)
        h, w = sub.shape[:2]; S = int(max(cx, w - cx, cy, h - cy) * 2 + 16); sq = np.zeros((S, S, 4), np.uint8); oy, ox = S // 2 - cy, S // 2 - cx; sq[oy:oy + h, ox:ox + w] = sub
        out.append((sq, max(h, w)))
    return out
def folha(sq, tam, tipo, C, pernas):
    F = tam / tam_src[0]; dirs = [build.shrink(Image.fromarray(np.rot90(sq, k).copy()), F) for k in (0, 3, 1, 2)]
    def cel(sp, dx=0, dy=0, ang=0, esc=1.0):
        c = Image.new('RGBA', (C, C))
        if esc != 1: sp = sp.resize((max(1, round(sp.width * esc)), max(1, round(sp.height * esc))), Image.NEAREST)
        if ang: sp = sp.rotate(ang, resample=Image.NEAREST, expand=True)
        c.alpha_composite(sp, (C // 2 - sp.width // 2 + int(dx), C // 2 - sp.height // 2 + int(dy))); return c
    corpos = [cel(s) for s in dirs]
    legs = pes.fazer(corpos, C, lat=5, frente=-3, tras=-3, so_tras=False, cal=(70, 50, 36), bot=(90, 60, 36)) if pernas else None
    sh = Image.new('RGBA', (C * 8, C * 12))
    for ri in range(4):
        fx, fy = FW[ri]
        for f in range(4): sh.alpha_composite(cel(dirs[ri], 0, -1 if f in (1, 2) else 0, 0, 1 + (.06 * math.sin(f * 1.57) if tipo == 'magia' else 0)), (f * C, ri * C))
        for f in range(8):
            c = Image.new('RGBA', (C, C))
            if legs: c.alpha_composite(legs(ri, f))
            ang = (math.sin(f / 8 * 6.283) * 8) if not pernas and tipo != 'magia' else 0   # bichos sem pernas: corpo serpenteia
            c.alpha_composite(cel(dirs[ri], -fy * math.sin(f / 8 * 6.283) * (2 if not pernas else 0), (-1 if f % 4 in (1, 2) else 0) if pernas else 0, ang)); sh.alpha_composite(c, (f * C, (4 + ri) * C))
        # ataque bem marcado: recua/agacha (quadro 1), avança forte (2-3) e volta; giro do corpo maior em corte/pancada
        av, gi = {'tiro': ([0, -2, -6, -4, -2, 0], [0, -6, 4, 2, 0, 0]), 'estocada': ([0, -6, 10, 14, 6, 1], [0] * 6), 'bote': ([0, -7, 13, 18, 8, 1], [0, 0, 0, 0, 0, 0]),
                  'magia': ([0] * 6, [0] * 6)}.get(tipo, ([0, -5, 9, 13, 6, 1], [0, -30, 16, 32, 12, 0]))
        es = {'magia': [0, .08, .16, .1, .04, 0]}.get(tipo, [0, .07, .03, -.03, 0, 0])   # incha ao tomar impulso
        K = C / 112
        for f in range(6):
            c = cel(dirs[ri], fx * av[f] * K, fy * av[f] * K, gi[f] * (1 if ri in (0, 1) else -1), 1 + es[f])
            d = ImageDraw.Draw(c); cx_, cy_ = C // 2 + fx * C * .22, C // 2 + fy * C * .22
            if tipo == 'corte' and f in (2, 3):
                base = math.atan2(fy, fx)
                for k in range(18):
                    an = base - 1.4 + 2.8 * k / 17; R0 = C * .2; x, y = C // 2 + math.cos(an) * R0 + fx * 4, C // 2 + math.sin(an) * R0 + fy * 4
                    d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=(255, 255, 255, 230) if k > 6 else (200, 214, 236, 170))
            if tipo == 'pancada' and f in (3, 4):
                L0 = 1 if f == 3 else 1.5
                for k in range(8):
                    an = k * math.pi / 4 + (.4 if f == 4 else 0); L = C * (.09 if k % 2 == 0 else .05) * L0; r0 = 0 if f == 3 else C * .05
                    d.line([(cx_ + math.cos(an) * r0, cy_ + math.sin(an) * r0), (cx_ + math.cos(an) * L, cy_ + math.sin(an) * L)], fill=(255, 236, 150, 255 if f == 3 else 150), width=2)
            if tipo == 'tiro' and f == 2:   # clarão do disparo
                x, y = C // 2 + fx * C * .28, C // 2 + fy * C * .28; d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 220, 140, 220)); d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(255, 255, 230, 255))
            if tipo == 'bote' and f in (2, 3):   # rastro do bote
                for k in range(3):
                    x, y = C // 2 - fx * (10 + k * 7), C // 2 - fy * (10 + k * 7); d.line([(x - fy * 8, y - fx * 8), (x + fy * 8, y + fx * 8)], fill=(255, 255, 255, 150 - k * 40), width=1)
            if tipo == 'magia' and f in (2, 3):
                d.ellipse([C // 2 - 16, C // 2 - 16, C // 2 + 16, C // 2 + 16], outline=(170, 255, 255, 200), width=2)
            sh.alpha_composite(c, (f * C, (8 + ri) * C))
    return sh
CENTRO_CAIXA = False; tam_src = [1]; LIMIAR = 4000   # buracos verdes maiores que isto (px) viram fundo
if __name__ == '__main__':
    qual = sys.argv[1]; src, cols, rows, specs = FOLHAS[qual]; CENTRO_CAIXA = qual.startswith('chefes'); LIMIAR = 150 if 'raid' in qual else 4000
    for item, spec in zip(cortar(src, cols, rows), specs):
        if spec is None or item is None: continue
        nome, tipo, tam, C, pernas = spec; sq, tsrc = item; tam_src = [tsrc]
        folha(sq, tam, tipo, C, pernas).save(f'dist/img/{nome if nome.startswith(("rare_", "boss_")) else "mob_" + nome}.png', optimize=True); print(nome, C)
