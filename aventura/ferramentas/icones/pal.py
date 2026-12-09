P={'outline':'#1d1922','eye':'#f4f1e8'}
R={'aco':['#2a2833','#4a4c5c','#737a8c','#a3adbd','#d6dde6','#f4f7fa'],'ouro':['#5a3a14','#94621f','#cf9a35','#f0cf6e','#fff0b8'],
'azul':['#141b3d','#22336f','#3552a8','#5a7fd6','#9dbaf2'],'rubi':['#3d0b12','#7a1622','#b8283a','#e8505c','#ffa3a3'],
'roxo':['#1f0f33','#43206b','#7038a8','#a66fe0','#dcbcff'],'couro':['#2e1d16','#4f3424','#764e34'],'leaf':['#2f5233','#4f8a4b','#93c46a'],
'sky':['#2c3e6b','#4f74b8','#9cc3ea'],'loiro':['#7a521c','#b8862e','#e2b552','#f6dc8c','#fff4cc'],'pele':['#7a4a3a','#b97c5e','#e0a888','#f6cdb0'],
'leather':['#3e2a22','#6b4532'],'metal':['#443a50','#5f6579','#93a0b0','#d2dae3']}
for k,v in R.items():
    for i,h in enumerate(v): P[f'{k}.{i}']=h
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
