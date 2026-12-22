# Animações humanoides (Quaternius, CC0: uso livre, até comercial, sem crédito obrigatório)
`UAL1.glb` e `UAL2.glb` = versões grátis (Standard) da Universal Animation Library 1 e 2, com um manequim. Convertidas do FBX de
github.com/IAFahim/humanoid-clips (commit c7623d3) com o Blender sem tela. Os dois têm o MESMO esqueleto (65 ossos, nomes estilo Unreal). Ainda não testadas dentro do Godot.
- **UAL1 (42 + pose T):** andar, trote, corrida, agachar, pular, rolar, nadar, sentar, dançar, morrer, levar golpe, soco, magia (preparar/segurar/soltar), espada (parada e golpe), pistola, tocha, empurrar, pegar, interagir.
- **UAL2 (42 + pose T):** combos de espada (A, B, C, pesado, investida, bloqueio), escudo (parado, quebra, investida), plantar/colher/regar, cortar árvore, carregar, consumir, escalar, deslizar, arremessar, lanterna, zumbi (parado, andar, arranhar), sim/não.
- **3D:** importar no Godot e fazer retarget (tecnicas.md, "Retarget certo entre esqueletos").
- **2D (Pequena Aventura):** `ver_movimento.py` mostra o movimento de lado e de cima; serve de guia de pose para braços, ombros e pernas. Blender aqui: `pip install --break-system-packages bpy` (sem tela, motor CYCLES na CPU).
