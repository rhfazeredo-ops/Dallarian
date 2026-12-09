# Desenha ícones 28x28 por formas e devolve linhas de texto + chaves para o pixels_write do Pixelwright.
import numpy as np, json, string
from PIL import Image, ImageDraw
from scipy import ndimage
LX, LY = -.7, -.7
W, H = 40, 64
class Ico:
    def __init__(s): s.tok = np.full((H, W), None, object); s.id = np.zeros((H, W), int); s.k = 0
    def mask_poly(s, pts, ss=4):
        im = Image.new('L', (W * ss, H * ss)); ImageDraw.Draw(im).polygon([(x * ss, y * ss) for x, y in pts], fill=255)
        return np.array(im.resize((W, H), Image.BOX)) > 110
    def mask_ell(s, x0, y0, x1, y1, ss=4):
        im = Image.new('L', (W * ss, H * ss)); ImageDraw.Draw(im).ellipse([x0 * ss, y0 * ss, x1 * ss, y1 * ss], fill=255)
        return np.array(im.resize((W, H), Image.BOX)) > 110
    def mask_line(s, pts, w, ss=4):
        im = Image.new('L', (W * ss, H * ss)); ImageDraw.Draw(im).line([(x * ss, y * ss) for x, y in pts], fill=255, width=int(w * ss), joint='curve')
        return np.array(im.resize((W, H), Image.BOX)) > 110
    def shape(s, m, ramp, mode='round', edge=True, lx=LX, ly=LY):
        """Pinta a máscara com a rampa (escuro->claro) iluminada de cima-esquerda."""
        s.k += 1; m = m.copy()
        if not m.any(): return m
        d = ndimage.distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1]
        if mode == 'flat': t = np.full((H, W), .5)
        else:
            gy, gx = np.gradient(ndimage.gaussian_filter(d, 1.2)); nr = np.hypot(gx, gy) + 1e-6
            lit = -(gx / nr * lx + gy / nr * ly)
            if mode == 'round':
                ys, xs = np.nonzero(m); cy, cx = ys.mean(), xs.mean(); R = max(1, d.max())
                yy, xx = np.mgrid[0:H, 0:W]; t = .5 - ((xx - cx) * lx + (yy - cy) * ly) / (R * 2.2) * -1
                t = .55 - ((xx - cx) * -lx + (yy - cy) * -ly) / (R * 2.4)
            else: t = .5 + lit * .35 * (d < 3)
        n = len(ramp); idx = np.clip((t * (n - .01)).astype(int), 0, n - 1)
        if edge: idx[m & (d < 1.5) & (idx > 0)] -= 1
        for i in range(n): s.tok[m & (idx == i)] = ramp[i]
        s.id[m] = s.k
        return m
    def pts(s, pts, tok):
        for x, y in pts:
            if 0 <= x < W and 0 <= y < H: s.tok[y, x] = tok; s.id[y, x] = max(s.id[y, x], 1)
    def finish(s, glow=None):
        filled = s.tok != None
        # contorno externo
        out = ndimage.binary_dilation(filled, structure=[[0, 1, 0], [1, 1, 1], [0, 1, 0]]) & ~filled
        s.tok[out] = 'outline'
        if glow:
            g2 = ndimage.binary_dilation(filled | out, iterations=1) & ~(filled | out)
            s.tok[g2] = glow
        toks = sorted({t for t in s.tok.ravel() if t}); ch = string.ascii_letters + string.digits
        keys = {ch[i]: t for i, t in enumerate(toks)}; inv = {t: c for c, t in keys.items()}; keys['.'] = 'keep'
        rows = []
        for y in range(H):
            r = ''.join(inv[t] if t else '.' for t in s.tok[y]); rows.append('|'.join(r[i:i + 8] for i in range(0, W, 8)))
        return {'rows': rows, 'keys': keys}
