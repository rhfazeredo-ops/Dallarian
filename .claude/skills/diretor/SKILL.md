---
name: diretor
description: Plano de direção antes de animar qualquer coisa em código — movimento, luz, câmera e som decididos antes do primeiro quadro. Use sempre que o pedido for animação, cutscene, cena, trailer ou vídeo, seja no jogo (Pequena Aventura, TOCA, Dallarian) ou para redes sociais.
---

# Diretor — as quatro decisões antes do primeiro quadro

Baseado no guia "Diretor" do BuildAI Vault (@buildaivault). O material original é de terceiros; esta é a adaptação para os projetos do dono.

## Regra de ouro

Se você não decidiu, o modelo decidiu por você — e ele quase sempre escolhe o caminho mais sem graça. Nada de código de animação antes do plano de direção escrito.

## Quando usar

- Animação, cutscene, cena, trailer, vinheta ou vídeo pedido pelo dono.
- Animação dentro do jogo: passada do herói, morte, habilidade, chefe, sombra do dragão, abertura.
- Vídeo para Reels, TikTok ou YouTube.

Na Pequena Aventura, a arte é desenhada por script em pixel art (pixel art 2.5D/40°): o plano de direção vale para o desenho dos quadros, o tempo entre eles e o som — não para uma câmera 3D real.

## O plano de direção (mostrar ANTES de codar)

Escrever e mostrar ao dono o plano completo antes de mexer em qualquer arquivo:

1. **Movimento** — para cada elemento: acelera e freia devagar (nunca velocidade constante), recua antes do movimento grande, as pontas (cabelo, tecido, cauda, partículas) assentam depois do corpo, o pesado demora a começar e a parar, o leve responde rápido, tudo em curva e não em linha reta.
2. **Luz** — um único ponto mais claro por cena, exatamente onde a atenção deve ir; o resto mais escuro e menos saturado; vinheta leve nas bordas; uma borda de luz atrás do personagem para separá-lo do fundo. Luz igual em tudo é a marca do vídeo barato.
3. **Câmera** — onde a câmera começa, onde termina e o porquê. Aproximar revela um detalhe, recuar mostra o todo, mover de lado acompanha a ação. Camadas em velocidades diferentes dão profundidade. Trocar de cena quando a ideia muda: em vídeo curto, de 1,5 a 3 segundos por cena.
4. **Som** — todo movimento grande ganha som, no quadro exato; coisa grande = som grave e longo, coisa pequena = som agudo e curto; um instante de silêncio antes da revelação principal; a voz na frente da mixagem; usar só som e música com direito de uso.

Formato sugerido por cena: nome da cena, o que se move e como, o ponto de luz, o movimento da câmera e o motivo, os sons no quadro exato.

## Conferência final (antes de entregar)

- [ ] Plano de direção escrito antes do código
- [ ] Movimento com aceleração e frenagem suaves, nada constante
- [ ] Um ponto de luz principal por cena
- [ ] Câmera com motivo em cada cena
- [ ] Som sincronizado nos movimentos grandes
- [ ] Confere o resultado sem som e de olhos fechados

## Se o resultado sair errado, pedir assim

- Duro e robótico: revisar o plano de movimento e aplicar aceleração e frenagem suaves em tudo.
- Não sei para onde olhar: um único ponto de luz principal e o fundo mais escuro.
- Parece foto parada: movimento de câmera com motivo e camadas em velocidades diferentes.
- Leve e sem impacto: som sincronizado nos movimentos grandes e silêncio antes da revelação.
- Revisão geral: "assiste o resultado como diretor: o que está sem direção em movimento, luz, câmera e som? Corrige um de cada vez e me mostra de novo."

## Ferramenta de montagem

Para exportar MP4 no computador existe o HyperFrames (HeyGen, Apache 2.0), com Node.js 22+ e FFmpeg. É ferramenta de fora: conferir a página oficial e instalar plugin só de fonte oficial, nunca por link de rede social.
