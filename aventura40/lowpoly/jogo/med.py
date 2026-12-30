from poses import *
clip('parado',0); T=h.T; Y=[]
for n,m in P.items():
    if n in('martelo','espada','escudo'): continue
    for p,b in zip(m.P,m.B): w=sum(k*(T[o][0]@p+T[o][1]) for o,k in b); Y.append(w[2]*.766+w[1]*.643)
print(HERO,'altura na tela por metro',max(Y)-min(Y),min(Y),max(Y))
