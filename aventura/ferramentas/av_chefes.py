"""Arte provisória dos chefes das aventuras (data15.js, window.AV_CHEFES = [id, img base, matiz]): recolore, aumenta 1,35x
e refaz andar/ataque com mobs_cima.folha. Uso: python3 gpt/av_chefes.py"""
import sys, json, subprocess, numpy as np
from PIL import Image
sys.path.insert(0, 'gpt'); import mobs_cima as MC
js = "global.window=global;const fs=require('fs');for(const f of ['data.js','data2.js','data3.js','data4.js','data5.js','data6.js','data7.js','data8.js','data9.js','data10.js','data11.js','data12.js','data13.js','data14.js','data15.js','data16.js','data17.js','data18.js','data19.js','data20.js','data21.js','data22.js','data23.js'])(0,eval)(fs.readFileSync(f,'utf8').replace(/^const /gm,'var ').replace(/^let /gm,'var '));console.log(JSON.stringify(AV_CHEFES))"
L = json.loads(subprocess.run(['node', '-e', js], cwd='dist', capture_output=True, text=True, check=True).stdout)
HUM = ('bd_', 'esqueleto', 'espectro', 'salteador')
SO = sys.argv[1:]   # opcional: só estes chefes (ids)
for bid, img, hue in L:
    if SO and bid not in SO: continue
    im = Image.open(f'dist/img/{img}.png').convert('RGBA'); C0 = im.width // 8
    cel = im.crop((0, 0, C0, C0)); a = np.array(cel)
    hsv = np.array(cel.convert('RGB').convert('HSV')).astype(float); hsv[..., 0] = (hsv[..., 0] + hue / 360 * 255) % 256; hsv[..., 1] = np.clip(hsv[..., 1] * 1.25, 0, 255)
    rgb = np.array(Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB')); cel = Image.fromarray(np.dstack([rgb, a[..., 3]]))
    C = round(C0 * 1.35); big = Image.new('RGBA', (C, C)); s = cel.resize((C, C), Image.NEAREST); big.alpha_composite(s)
    sq = np.array(big); ys, xs = np.nonzero(sq[..., 3] > 0); tam = max(ys.max() - ys.min(), xs.max() - xs.min()) + 1
    MC.tam_src[0] = tam; hum = any(h in img for h in HUM)
    MC.folha(sq, tam, 'corte' if hum else 'bote', C, hum).save(f'dist/img/mob_{bid}.png', optimize=True)
print('ok', len(L))
