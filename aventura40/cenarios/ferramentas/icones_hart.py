"""Folha de 30 ícones do dono (5x6, fundo magenta) -> img/hart.png (24 artefatos de herói, célula 192) e img/bolsas.png (pano, couro, reforçada, estrelas, mochila, moedas; célula 192).
Célula de 192 (o dobro das outras tiras) para ficar nítida nas telas grandes; `icone()` usa background-size, então o tamanho da célula não importa."""
import sys; from icones_dono import corta,J; from PIL import Image,ImageFilter
C=corta(sys.argv[1],6,5,8); n=192-24   # moldura limpa: escuro, três tons de ouro, escuro
M=Image.new('RGBA',(192,192))
for k,c in enumerate(((18,12,26),(18,12,26),(150,92,22),(240,180,44),(255,226,110),(255,226,110),(232,166,38),(196,128,28),(130,78,20),(60,34,20),(18,12,26),(18,12,26))): M.paste(c+(255,),(k,k,192-k,192-k))
def tira(q,arq):
    W=Image.new('RGBA',(192*len(q),192))
    for i,c in enumerate(q): f=M.copy(); f.paste(c.resize((n,n),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.6,45,2)),(12,12)); W.paste(f,(i*192,0))
    W.save(J+arq)
tira(C[:24],'hart.png'); tira(C[24:],'bolsas.png')
