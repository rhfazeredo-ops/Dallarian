import os, json, shutil
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
T = 2048
w = json.load(open('px/world/world.json'))
def one(rid):
    im = Image.open(f'px/world/{rid}.png').convert('RGB')
    q = im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    d = f'dist/img/world/{rid}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    tot = 0
    for ty in range((im.height + T - 1) // T):
        for tx in range((im.width + T - 1) // T):
            t = q.crop((tx * T, ty * T, min(im.width, tx * T + T), min(im.height, ty * T + T)))
            fn = f'{d}/{tx}_{ty}.png'; t.save(fn, optimize=True); tot += os.path.getsize(fn)
    im.resize((im.width // 8, im.height // 8), Image.BOX).save(f'dist/img/world/mini/{rid}.png', optimize=True)
    return rid, tot
def top(rid):   # camada de cima (telhados e copas), com transparência
    f = f'px/world/{rid}_top.png'
    if not os.path.exists(f): return
    im = Image.open(f).convert('RGBA'); q = im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    d = f'dist/img/world/{rid}_top'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for ty in range((im.height + T - 1) // T):
        for tx in range((im.width + T - 1) // T):
            t = im.crop((tx * T, ty * T, min(im.width, tx * T + T), min(im.height, ty * T + T)))
            if t.getbbox(): t.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(f'{d}/{tx}_{ty}.png', optimize=True)
os.makedirs('dist/img/world/mini', exist_ok=True)
for rid in w['regions']: top(rid)
with ProcessPoolExecutor(4) as ex:
    res = list(ex.map(one, list(w['regions'])))
print(sum(t for _, t in res) / 1e6, 'MB')
