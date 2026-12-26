"""Botões e ícones da tela de início (img/tela/b_ouro, b_azul, i_engr, i_grupo). python3 botoes_inicio.py"""
from PIL import Image,ImageDraw
E_='/home/claude/dallarian/aventura/jogo/img/tela/'
def botao(nome,borda,luz,esc,grad):   # moldura 9 fatias (corte 14) de 44x44: aro duplo, cantos com tachinha e miolo em degradê
    S=44; i=Image.new('RGBA',(S,S)); g=ImageDraw.Draw(i); K=(20,11,28,255)
    g.rounded_rectangle([0,0,S-1,S-1],7,fill=K); g.rounded_rectangle([1,1,S-2,S-2],6,fill=borda); g.rounded_rectangle([1,1,S-2,S-4],6,fill=luz); g.rounded_rectangle([2,3,S-3,S-4],5,fill=borda); g.rounded_rectangle([4,5,S-5,S-6],4,fill=K)
    y0,y1=6,S-7
    for y in range(y0,y1+1):
        t=(y-y0)/(y1-y0)*(len(grad)-1); k=min(len(grad)-2,int(t)); u=t-k; c=tuple(round(grad[k][j]*(1-u)+grad[k+1][j]*u) for j in range(3)); d=2 if y in(y0,y1) else 0; g.line([(5+d,y),(S-6-d,y)],fill=c)
    g.line([(8,7),(S-9,7)],fill=tuple(min(255,v+46) for v in grad[0])); g.line([(8,S-8),(S-9,S-8)],fill=esc)
    for x in(5,S-9):
        for y in(6,S-10): g.rectangle([x,y,x+3,y+3],fill=K); g.rectangle([x+1,y+1,x+2,y+2],fill=luz)
    i.save(E_+nome+'.png')
botao('b_ouro',(196,128,38),(255,226,128),(120,54,12),[(250,190,70),(226,138,34),(176,86,18)])
botao('b_azul',(150,116,60),(236,204,130),(16,22,66),[(66,98,196),(42,64,150),(28,40,104)])
def icone(nome,L,c):
    i=Image.new('RGBA',(len(L[0]),len(L)))
    for y,l in enumerate(L):
        for x,q in enumerate(l):
            if q in c: i.putpixel((x,y),c[q]+(255,))
    i.save(E_+nome+'.png')
P={'#':(255,246,220),'o':(214,186,140),'k':(20,11,28)}
icone('i_engr',['......##......','..#..####..#..','.############.','..##########..','..####oo####..','.####o..o####.','####o....o####','####o....o####','.####o..o####.','..####oo####..','..##########..','.############.','..#..####..#..','......##......'],P)
icone('i_grupo',['.....####.....','....######....','.##.######.##.','####.####.####','####..##..####','.##.######.##.','...########...','##.########.##'[:14],'##.########.##'[:14],'##.########.##'[:14]],P)
