import json, base64, sys, numpy as np
from PIL import Image, ImageDraw
w = json.load(open('dist/data/world.json'))
def dec(M): return np.unpackbits(np.frombuffer(base64.b64decode(M['data']), np.uint8))[:M['w'] * M['h']].reshape(M['h'], M['w']).astype(bool)
def ov(rid, box=None, sc=4):
    R = w['regions'][rid]; im = Image.open(f'px/world/{rid}.png').convert('RGBA')
    top = None
    try: top = Image.open(f'px/world/{rid}_top.png').convert('RGBA'); im.alpha_composite(top)
    except Exception: pass
    lay = Image.new('RGBA', im.size); d = ImageDraw.Draw(lay)
    if R.get('mask'):
        M = dec(R['mask']); C = R['mask']['cell']
        ys, xs = np.nonzero(M)
        for y, x in zip(ys, xs): d.rectangle([x * C, y * C, x * C + C - 1, y * C + C - 1], fill=(255, 0, 40, 90))
    for c in R['cols']:
        if c[0] == 'r': d.rectangle([c[1], c[2], c[1] + c[3], c[2] + c[4]], fill=(255, 0, 40, 90), outline=(255, 0, 40, 200))
        else: d.ellipse([c[0] - c[2], c[1] - c[2], c[0] + c[2], c[1] + c[2]], fill=(255, 0, 40, 90))
    for n in R.get('npcs', []):
        d.ellipse([n['x'] - 10, n['y'] - 10, n['x'] + 10, n['y'] + 10], fill=(40, 255, 80, 255))
        if n.get('gryph'): g = n['gryph']; d.ellipse([g[0] - 34, g[1] - 40, g[0] + 34, g[1] + 48], outline=(255, 255, 0, 255), width=4)
    im.alpha_composite(lay)
    if box: im = im.crop(box)
    im = im.resize((im.width // sc, im.height // sc), Image.BOX); im.save(f'/tmp/ov_{rid}.png'); return im.size
for a in sys.argv[1:]:
    p = a.split(':'); rid = p[0]; box = tuple(map(int, p[1].split(','))) if len(p) > 1 else None; sc = int(p[2]) if len(p) > 2 else 4
    print(rid, ov(rid, box, sc))
