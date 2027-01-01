# Montarias novas (dez/2026)
Uma malha por bicho, com ossos; cada face tem uma classe de cor e o jogo pinta depois. `base6.py` é a base comum; uma espécie por arquivo.
`foto6.py <especie>` tira as 88 fotos (8 de corrida + 3 parado, 8 direções) em `q/mt_<chave>`; `poe.sh mt_x mt_y` leva para o jogo.
Testes: `testa6.py` (pata não desliza, ciclo fecha, juntas para o lado certo). Ver no jogo: `monta5.py`.
Espécies: cavalo, felino, canino, urso, cervo, lagarto, raptor (`foto6.py`, filas `todas*6.py`); alado, ave, aranha, vassoura (`fotoa6.py`, fila `todasa6.py`).
Voo: a asa de perto precisa do recorte `_w` (`ASAF=.27`; `SOASA=1` tira só ele) para passar na frente do cavaleiro. Antes e depois: `ferramentas/ad6.py`; voo no jogo: `voo5.py`.
