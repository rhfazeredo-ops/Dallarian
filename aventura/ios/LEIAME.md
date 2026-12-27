# Pequena Aventura no iPhone

O jogo é o mesmo do Android: mora no Supabase e se atualiza sozinho ao abrir. São duas versões:

1. **Grátis (`aventura/web`)**: https://rhfazeredo-ops.github.io/Dallarian/aventura/ aberto no Safari > Compartilhar > Adicionar à Tela de Início.
   Só a casca mora no GitHub Pages (`pages.yml` copia a pasta). `sw.js` guarda o que já foi baixado (abre sem internet o que já foi visitado; música não).
   O iPhone separa o progresso do Safari e o do ícone instalado.
2. **App (`aventura/ios`)**: `montar.sh` cria o projeto do Xcode com Capacitor; `aventura-ios.yml` compila num Mac da nuvem e testa no iPhone simulado
   (fotos no artefato `fotos-iphone`). Só precisa de versão nova na Apple quando mudar o lançador, o ícone ou o próprio app.

Ajustes de iPhone dentro do jogo: `aventura/jogo/ios.js` (música e volume, sons em mp3, recorte da câmera, zoom). Testar no computador: `localStorage.pa_ios=1`.
Mudou `audio/sfx.ogg`? Refazer o mp3: `ffmpeg -i audio/sfx.ogg -c:a libmp3lame -q:a 3 audio/sfx.mp3`.

## Mandar para o TestFlight (precisa da conta paga da Apple)
1. No App Store Connect, criar o app com o identificador `com.rhfazeredo.pequenaaventura` (registrar o identificador antes, em developer.apple.com).
2. Em Usuários e Acesso > Integrações, criar uma chave da API do App Store Connect com acesso Admin e baixar o arquivo `.p8`.
3. No GitHub: Settings > Secrets and variables > Actions, cadastrar `APPLE_TEAM_ID`, `ASC_KEY_ID`, `ASC_ISSUER_ID` e `ASC_KEY_P8` (conteúdo do arquivo). Nunca mandar a chave por chat.
4. Actions > "App de iPhone da Pequena Aventura" > Run workflow > marcar "enviar".
