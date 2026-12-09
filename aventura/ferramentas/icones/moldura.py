# moldura de pedra 32x32 dos ícones (a mesma do Pixelwright, camada "fundo")
import numpy as np
ROWS = """aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
aKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKa
aK000000000000000000000000000000Ja
""".split()
FULL = ["aaaaaaaa|aaaaaaaa|aaaaaaaa|aaaaaaaa","aKKKKKKK|KKKKKKKK|KKKKKKKK|KKKKKKKa","aK000000|00000000|00000000|000000Ja","aK011122|22222222|22222121|111110Ja","aK021222|22222222|22222222|111110Ja","aK012122|222222!2|22222222|212110Ja","aK022222|22222!2!|2!222222|221110Ja","aK022222|22!2!2!!|!2!22222|212110Ja","aK022222|2!2!2!!!|2!2!2222|221210Ja","aK022222|22!!!!!!|!!!22222|222110Ja","aK022222|2!!!!!!!|!!!!2!22|221210Ja","aK022222|!2!!!!!!|!!!!!222|222110Ja","aK02222!|2!!!!!!!|!!!!2!22|222210Ja","aK0222!2|!!!!!!!!|!!!!!2!2|222110Ja","aK02222!|!!!!!!!!|!!!!!!22|221210Ja","aK022222|!2!!!!!!|!!!!!222|222110Ja","aK02222!|2!!!!!!!|!!!!2222|222210Ja","aK022222|22!!!!!!|!!!22222|222110Ja","aK022222|2!2!!!!!|!!2!2222|221110Ja","aK022222|22!2!2!!|!2!22222|212110Ja","aK021222|222!2!2!|22222222|121210Ja","aK012122|222222!2|22222222|212110Ja","aK011212|22222222|22222212|121110Ja","aK011122|22222222|22222121|111110Ja","aK011112|12222222|22221212|111110Ja","aK011121|21222122|21212121|111110Ja","aK011111|12121212|12111211|111110Ja","aK011111|11211121|11211111|111110Ja","aK011111|11111111|11111111|111110Ja","aK000000|00000000|00000000|000000Ja","aKJJJJJJ|JJJJJJJJ|JJJJJJJJ|JJJJJJJa","aaaaaaaa|aaaaaaaa|aaaaaaaa|aaaaaaaa"]
COR = {'a': '#1d1922', 'J': '#4a4c5c', 'K': '#737a8c', '0': '#0c0a12', '1': '#17131f', '2': '#231c2e', '!': '#1c2a44'}
def moldura(nevoa='#1c2a44'):
    c = dict(COR); c['!'] = nevoa
    a = np.zeros((32, 32, 4), np.uint8)
    for y, r in enumerate(FULL):
        for x, ch in enumerate(r.replace('|', '')):
            h = c[ch]; a[y, x] = [int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), 255]
    return a
