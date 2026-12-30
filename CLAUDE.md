# Dallarian — instruções para o Claude

- Jogo 3D de fantasia medieval em **primeira pessoa**, feito no **Godot 4.5**, com o mundo em **Gaussian splats
  estilo pixel art** (paleta reduzida, sombras em blocos, pixels grandes) e objetos modelados no Tripo 3D.
- O jogo roda **só em celular**: todo teste e print no **modo celular** (`--celular`, tela deitada de celular).
- Responder em **português do Brasil**. O dono e o Claude são um time.
- Antes de qualquer trabalho, ler a skill **`.claude/skills/time-jogos-godot/`** (SKILL.md e tecnicas.md):
  preferências do dono, prompts sempre prontos, caminho ChatGPT → multivisão → Tripo, testes do Godot sem tela,
  técnica dos pixel splats e publicação.
- Ao aprender algo novo que sirva para outros projetos, **acrescentar na skill** e fazer commit junto.
- A heroína se chama **Rachel**; **Dallarian** é o continente e o nome do jogo.
- A lore e o desenho do jogo ficam em `docs/GDD.md`.

- Jogo **TOCA** (mini extração PvE, 2.5D papercraft, pasta `toca/`): ler a skill `.claude/skills/toca-jogo/`.

- Jogo **Pequena Aventura** (mini WoW de celular em pixel art, câmera de cima 90°, herói Dallarian, pasta `aventura/`): ler `aventura/LEIAME.md`.
  Jogo HTML5 canvas em `aventura/jogo`, APK lançador Capacitor em `aventura/apk` que se atualiza sozinho pelo bucket `aventura` do Supabase.

- **Qualidade:** depois de mexer em animação chamar o agente `qualidade-animacao`; depois de mexer em arte, o `qualidade-arte` (`.claude/agents/`), sempre antes de publicar.
- **Modelos 3D low poly** (heróis, monstros, armas, cenário): chamar o agente `modelador-3d` (`.claude/agents/`), que já tem o estilo aprovado e os testes.
- **Biblioteca** de repositórios livres (ruído, terreno, física, efeitos): ver `biblioteca/README.md` antes de escrever do zero.
- **Pequena Aventura agora é 2.5D (dez/2026):** ler `aventura40/LEIAME.md` ANTES de mexer. O 2D de cima (90°) foi aposentado (commit git `2716994` (última versão 2D)). Tudo em escala real.
