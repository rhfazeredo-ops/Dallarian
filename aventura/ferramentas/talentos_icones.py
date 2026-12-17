"""Ícones das 144 passivas (folha única do dono 12x12, fundo verde) -> img/tal.png (tira de 96 px) + chave 'tal' em hab_listas.js.
Ordem = TAL_HEROI (paladino, paladina, maga, arqueiro, arcano, sacerdotisa, druida, orc; árvores a, b, c; 6 talentos cada).
Os ids saem como tal_<classe>_<id do talento>; o game.js troca o t.ic de cada talento por esse id. Uso: python3 gpt/talentos_icones.py [folha]"""
import sys, json, subprocess, numpy as np
from PIL import Image
src = sys.argv[1] if len(sys.argv) > 1 else 'ref_ui/talentos_icones.png'
a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 180) & (r < 120) & (b < 120) & (g - r > 90)
def faixas(perfil, n):
    on = perfil > .5; seg = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]: j += 1
            if j - i > 20: seg.append((i, j))
            i = j
        else: i += 1
    assert len(seg) == n, (len(seg), seg); return seg
cols = faixas((~verde).mean(0), 12); rows = faixas((~verde).mean(1), 12)
ids = json.loads(subprocess.check_output(['node', '-e', """global.window=global; require('./dist/data19.js'); const T=window.TAL_HEROI, o=[];
for (const c in T) for (const k of ['a','b','c']) for (const t of T[c][k].list) o.push('tal_'+c+'_'+t.id); console.log(JSON.stringify(o));"""]))
assert len(ids) == 144, len(ids)
S = 96; tira = Image.new('RGBA', (S * 144, S)); im = Image.open(src).convert('RGBA')
for k in range(144):
    y0, y1 = rows[k // 12]; x0, x1 = cols[k % 12]
    tira.paste(im.crop((x0, y0, x1, y1)).resize((S, S), Image.LANCZOS), (k * S, 0))
tira.save('dist/img/tal.png')
p = 'dist/hab_listas.js'; s = open(p).read(); H = json.loads(s[s.index('{'):s.rindex('}') + 1]); H['tal'] = ids
open(p, 'w').write('window.HAB_TIRAS = ' + json.dumps(H, ensure_ascii=False) + ';\n'); print('ok', cols[:2], rows[:2])
