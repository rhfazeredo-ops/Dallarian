"""Monta as folhas de sprite do TOCA a partir das tiras (filmstrips) renderizadas
pelo Pixelwright (render_preview, zoom 1, fundo transparente).

Layout da tira: celulas de FW x FH, 1 px de separador entre colunas, e uma faixa de
rotulo (numero do quadro) acima de cada linha de celulas.

Saida em ../art/: <nome>.png (uma linha por animacao), <nome>.json e preview/<nome>_<anim>.gif
"""
import json
import os
import sys

from PIL import Image

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STRIPS = os.path.join(BASE, "dl", "strips")
ART = os.path.join(BASE, "art")
PREV = os.path.join(ART, "preview")
FW = FH = 48
GIF_SCALE = 4

# duracao de cada quadro (ms), lida das respostas do Pixelwright; "size" = lado do quadro
CHARS = {
    "sobrevivente": {"size": 64, "anims": {
        "idle": ([220, 180, 220, 220, 180, 180], True),
        "walk": ([167] * 8, True),
        "run": ([111] * 6, True),
        "shoot": ([70, 60, 80, 90, 120], False),
        "hurt": ([70, 60, 80, 60, 100], False),
        "death": ([140, 160, 160, 180, 600], False),
    }},
    "aliada_rosa": {"size": 64, "anims": {
        "idle": ([220, 180, 220, 220, 180, 180], True),
        "walk": ([167] * 8, True),
        "run": ([111] * 6, True),
        "shoot": ([70, 60, 80, 90, 120], False),
        "hurt": ([70, 60, 80, 60, 100], False),
        "death": ([140, 160, 160, 180, 600], False),
    }},
    "aliado_capuz": {"size": 64, "anims": {
        "idle": ([220, 180, 220, 220, 180, 180], True),
        "walk": ([167] * 8, True),
        "run": ([111] * 6, True),
        "shoot": ([70, 70, 90, 100, 140], False),
        "hurt": ([70, 60, 80, 60, 100], False),
        "death": ([140, 160, 160, 180, 600], False),
    }},
    "cao": {"size": 48, "anims": {
        "idle": ([556] * 6, True),
        "run": ([95] * 6, True),
        "bite": ([190, 190, 190, 120, 190, 190, 190], False),
    }},
    "vigia": {"size": 48, "anims": {
        "idle": ([80] * 6, True),
        "alarm": ([80] * 6, True),
    }},
    "atirador": {"size": 48, "anims": {
        "idle": ([350, 250, 350, 250], True),
        "walk": ([200] * 8, True),
        "shoot": ([150, 80, 100, 100, 150], False),
    }},
}


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def cut_strip(path, n, FW, FH):
    im = Image.open(path).convert("RGBA")
    W, H = im.size
    cols = (W + 1) // (FW + 1)
    rows = (n + cols - 1) // cols
    label = H // rows - FH
    frames = []
    for i in range(n):
        c, r = i % cols, i // cols
        x = c * (FW + 1)
        y = r * (FH + label) + label
        frames.append(im.crop((x, y, x + FW, y + FH)))
    return frames


def recolor(img, mapping):
    m = {hex2rgb(k): hex2rgb(v) for k, v in mapping.items()}
    out = img.copy()
    px = out.load()
    for y in range(out.height):
        for x in range(out.width):
            r, g, b, a = px[x, y]
            if a and (r, g, b) in m:
                px[x, y] = m[(r, g, b)] + (a,)
    return out


def feet_pivot(img):
    """Pivo nos pes: centro dos pixels opacos da linha mais baixa, y logo abaixo dela."""
    a = img.getchannel("A")
    for y in range(img.height - 1, -1, -1):
        xs = [x for x in range(img.width) if a.getpixel((x, y))]
        if xs:
            return [round((min(xs) + max(xs)) / 2), y + 1]
    return [img.width // 2, img.height]


def save_gif(frames, durations, loop, path, FW, FH):
    big = [f.resize((FW * GIF_SCALE, FH * GIF_SCALE), Image.NEAREST) for f in frames]
    # fundo creme de papel, para ver o contorno escuro
    bg = hex2rgb("#fff3dc")
    flat = []
    for f in big:
        canvas = Image.new("RGBA", f.size, bg + (255,))
        canvas.alpha_composite(f)
        flat.append(canvas.convert("P", palette=Image.ADAPTIVE, colors=64))
    kw = {"loop": 0} if loop else {}
    flat[0].save(path, save_all=True, append_images=flat[1:], duration=durations,
                 disposal=2, optimize=False, **kw)


def build(name, size, anims):
    FW = FH = size
    rows = []
    for anim, (durs, loop) in anims.items():
        frames = cut_strip(os.path.join(STRIPS, f"{name}_{anim}.png"), len(durs), FW, FH)
        rows.append((anim, frames, durs, loop))
    width = max(len(r[1]) for r in rows) * FW
    sheet = Image.new("RGBA", (width, FH * len(rows)), (0, 0, 0, 0))
    meta = {"image": f"{name}.png", "frameW": FW, "frameH": FH, "anims": {}}
    for ri, (anim, frames, durs, loop) in enumerate(rows):
        rects = []
        for fi, f in enumerate(frames):
            sheet.alpha_composite(f, (fi * FW, ri * FH))
            rects.append([fi * FW, ri * FH, FW, FH])
        avg = sum(durs) / len(durs)
        meta["anims"][anim] = {
            "row": ri,
            "frames": rects,
            "fps": round(1000 / avg, 2),
            "durations_ms": durs,
            "loop": loop,
        }
        save_gif(frames, durs, loop, os.path.join(PREV, f"{name}_{anim}.gif"), FW, FH)
    meta["pivo"] = feet_pivot(rows[0][1][0])
    meta["facing"] = "direita (E); vire horizontalmente para a esquerda"
    sheet.save(os.path.join(ART, f"{name}.png"))
    with open(os.path.join(ART, f"{name}.json"), "w") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(name, sheet.size, meta["pivo"], {k: v["fps"] for k, v in meta["anims"].items()})


def main():
    os.makedirs(PREV, exist_ok=True)
    for f in os.listdir(PREV):
        if f.endswith(".gif"):
            os.remove(os.path.join(PREV, f))
    for name, cfg in CHARS.items():
        build(name, cfg["size"], cfg["anims"])


if __name__ == "__main__":
    sys.exit(main())
