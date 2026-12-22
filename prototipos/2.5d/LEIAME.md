# Protótipo 2.5D do Dallarian (22/dez/2026)
Pedido do dono: herói em 2.5D, câmera em ~65° (nem 90° nem de frente). Página HTML jogável, troca entre 65° e 50°.
- Personagem: Knight do KayKit (CC0) recolorido + cabelo, ombreiras, tabardo e martelo feitos por código (`ferramentas/heroi3d.py`); inimigo = Skeleton Warrior do KayKit; cenário = KayKit Medieval Hexagon Pack (github.com/KayKit-Game-Assets, CC0).
- `cena3d.py`: Blender sem tela (`pip install bpy`), câmera ortográfica no ângulo, reduz para pixel art, contorno, linhas internas e paleta única. `gerar.py <heroi|esq> <ângulo>` faz a folha de 8 direções; `cenario.py 65 50` faz o cenário. Esperam os pacotes em `/tmp/rep` (ver `biblioteca/baixar.sh`; o hexagon pack fica em `/tmp/rep/hex`) e rodam na pasta atual.
- 32 px = 1 unidade; ordem de desenho pelo y do chão; na tela y = chão × seno(ângulo).
