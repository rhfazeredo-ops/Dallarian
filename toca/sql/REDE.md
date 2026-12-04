# TOCA — parte online (etapas 2 e 3)

Arquivos:

- `rede.js`: módulo do cliente. Expõe `window.Rede`. Tem uma lista completa das funções e do formato das mensagens no comentário do topo.
- `supabase_toca_rede.sql`: cópia da migração que já foi aplicada no Supabase (`toca_rede_amigos_esquadrao`). Fica só como referência, não precisa rodar de novo.

O Supabase usado é o mesmo do Dallarian (`vopbcslkjwumphjqmlbl`). **Nada do Dallarian foi alterado**: tudo o que é novo começa com `toca_`.

---

## 1. O que foi criado no banco

| Tabela | Para que serve | Quem pode ler |
|---|---|---|
| `toca_perfis` | apelido único, código de amigo de 6 letras gerado sozinho (ex.: `K7QF2M`, sem 0/O/1/I), criado_em, ultimo_visto | qualquer jogador logado, mas **só** `id`, `apelido` e `codigo_amigo`. O `ultimo_visto` só aparece para amigos |
| `toca_amizades` | pedido, aceito ou recusado entre duas pessoas (um registro por par) | só as duas pessoas |
| `toca_esquadroes` | o lobby: líder, estado (`lobby`, `em_partida` ou `encerrado`), id da partida | membros e quem foi convidado |
| `toca_esquadrao_membros` | quem está em cada esquadrão (**máximo 2: solo ou duo**, ver seção 6) | só os membros |
| `toca_convites` | convite para o esquadrão: de, para, esquadrao_id, estado, expira_em (5 min) | quem mandou e quem recebeu |

- O RLS está ligado em todas as tabelas. **Ninguém escreve direto nas tabelas.** Toda mudança passa por funções no servidor (RPC), que conferem as regras: só convida amigo, só o líder inicia, esquadrão cheio, convite expirado etc.
- Funções RPC (todas `toca_*`, só para quem está logado): `garantir_perfil`, `ping`, `definir_apelido`, `adicionar_amigo` (pelo código; se o outro já tinha pedido, a amizade vira aceita), `responder_amizade`, `remover_amigo`, `listar_amigos`, `criar_esquadrao`, `sair_esquadrao` (se o líder sai, a liderança passa para o próximo), `convidar`, `meus_convites`, `responder_convite`, `meu_esquadrao`, `iniciar_partida` e `voltar_lobby`.
- O perfil é criado na primeira vez que a pessoa entra no TOCA, com o apelido `Rato<código>`. Não coloquei gatilho em `auth.users`, para não criar perfil do TOCA para quem só joga o Dallarian.
- `toca_convites` e `toca_amizades` foram ligadas ao Realtime. Assim, convites e pedidos de amizade chegam na hora, e o RLS continua valendo.

**Testes feitos** (com 3 usuários de mentira, numa transação desfeita no fim; não sobrou nada no banco):

- O apelido repetido é recusado.
- Ninguém consegue adicionar o próprio código.
- O pedido de amizade e o aceite funcionam.
- Tentar escrever direto na tabela dá "permission denied".
- Ler o `ultimo_visto` de estranhos é bloqueado.
- Convidar quem não é amigo é recusado.
- Um terceiro (convidado anônimo) não vê os convites, amizades e esquadrões dos outros e não consegue aceitar um convite que não é dele.
- Aceitar o convite coloca a pessoa no esquadrão.
- Quem não é líder não consegue iniciar a partida; o líder consegue.
- Quando o líder sai, a liderança passa para o outro membro.

**Avisos de segurança (get_advisors)**

- Aparecem 16 avisos "Signed-In Users Can Execute SECURITY DEFINER Function" para as funções `toca_*`. São **de propósito**: essas funções são a API do jogo e cada uma confere `auth.uid()`. Nenhuma função do TOCA pode ser chamada sem login.
- Os outros avisos são do **Dallarian** e não foram mexidos: `salvar_jogo` e `carregar_jogo` podem ser chamadas sem login, e `saves_aparelho` tem RLS sem política.

## 2. Login

- **E-mail e senha**: funciona pelo `Rede.criarConta` / `Rede.entrarEmail`.
- **Convidado (anônimo)**: `Rede.entrarConvidado()`. Daqui não deu para conferir se está ligado, porque a minha máquina não acessa o servidor do Supabase e a ferramenta não tem esse ajuste. Se estiver desligado, o módulo dá o erro `codigo === 'convidado_desligado'` com uma mensagem pronta, e o jogo pode mostrar só o login por e-mail.
- Um convidado pode virar conta de e-mail depois, sem perder os amigos e o código: `Rede.vincularEmail(email, senha)`.
- A sessão fica salva no aparelho, e o `Rede.iniciar()` já entra sozinho.
- Google fica para depois.

### O que você (Rafael) precisa fazer no painel do Supabase

1. **Authentication → Sign In / Providers → "Allow anonymous sign-ins"**: ligar. Sem isso, o botão "Jogar como convidado" não funciona.
2. **Authentication → Sign In / Providers → Email → "Confirm email"**: recomendo **desligar** por enquanto.
   - Se ficar ligado, quem cria conta precisa clicar no link do e-mail antes de entrar. Nesse caso, `criarConta` devolve `{ precisaConfirmar: true }` e o jogo deve mostrar "confira seu e-mail".
   - O servidor de e-mail grátis do Supabase também manda pouquíssimos e-mails por hora.
3. (Opcional) Ligar o **CAPTCHA** (Attack Protection) mais para frente, porque o login anônimo deixa qualquer um criar contas.

## 3. Como o jogo usa (exemplo)

```html
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.119.1/dist/umd/supabase.js"></script>
<script src="rede.js"></script>
<script>
(async () => {
  const r = await Rede.iniciar();               // já logado de antes?
  if (!r.logado) await Rede.entrarConvidado();  // ou entrarEmail / criarConta
  mostrarCodigo(Rede.meuCodigo());

  Rede.ouvirAmigos(lista => desenharAmigos(lista));      // online/offline em tempo real
  await Rede.listarAmigos();
  Rede.ouvirConvites(c => perguntar(c.deApelido + ' te chamou!', () => Rede.aceitarConvite(c.id)));
  Rede.ouvirEsquadrao(e => desenharLobby(e));            // membros, pronto, líder

  // botões: Rede.adicionarAmigo('K7QF2M'), Rede.convidar(amigo.id), Rede.pronto(true)
  // líder:  Rede.iniciarPartida({ mapa: 'cidade' })

  Rede.aoIniciarPartida(async info => {
    await Rede.partida.entrar(info);
    comecarRaid(info.semente);   // mesma semente = mesmo mapa para todos
  });
})();

// dentro do loop do jogo, todo quadro:
Rede.partida.meuEstado(jog.x, jog.z, jog.ang, jog.anim, jog.vida);
if (Rede.partida.souHost()) Rede.partida.robos(robos.map(r => [r.id, r.x, r.z, r.ang, r.anim, r.vida]));
for (const j of Rede.partida.jogadores()) {
  const s = Rede.partida.interpolado(j.id); if (s) moverBoneco(j.id, s);
}
// ao atirar: Rede.partida.tiro(x, z, ang, arma)
// eventos: Rede.partida.evento('dano', {robo: 3, qto: 25}) / 'morte' / 'caixa' / 'extracao'
// Rede.partida.aoRobos(lista => ...)  (quem não é host desenha os robôs que o host mandou)
// Rede.partida.aoHost((id, souEu) => { if (souEu) assumirRobos(Rede.partida.ultimosRobos()); })
// fim: await Rede.partida.sair(); se for o líder: await Rede.voltarLobby();
</script>
```

## 4. Partida online: como funciona e o limite do plano grátis

- **Estrela.** Cada celular manda a sua posição só para o **host**, por um canal só dele (`toca-raid-<id>-u-<seuId>`). O host é o celular do líder: ele simula os robôs e manda **um pacote único** para todos no canal `toca-raid-<id>`, com todos os jogadores, os tiros e os robôs.
  - Gasta bem menos mensagens do que todo mundo falar com todo mundo.
  - Se o host cair, quem está há mais tempo na partida vira host sozinho, e o jogo recebe `aoHost`.
- **Eventos** (dano, morte, caixa, extração): o cliente manda para o host, o host pode recusar (`aoValidarEvento`) e repassa para todos.
- **Limite do Supabase grátis: 100 mensagens por segundo no projeto inteiro**, contando as enviadas e as recebidas.
  - O módulo calcula sozinho a frequência para caber em `Rede.config.orcamentoMsgs = 80`.
  - **Com 2 a 4 jogadores** dá a taxa cheia: 10 envios por segundo por jogador e 8 pacotes por segundo do host.
  - **Com 10 jogadores** cai para uns 3 por segundo (a interpolação suaviza, mas fica menos preciso).
  - Duas partidas ao mesmo tempo dividem esse limite.
  - **Para 10 jogadores fluidos:** plano Pro (500 por segundo), e mudar `Rede.config.orcamentoMsgs = 400`.
- Testei a parte da partida com um simulador em memória, com 3 clientes. Funcionaram:
  - posições e tiros chegando pelo host;
  - robôs chegando aos outros;
  - evento repassado para os 3;
  - troca de host quando o host sai;
  - interpolação;
  - 62 mensagens por segundo com 3 jogadores (bate com a conta).
- O `rede.js` também foi carregado junto com o supabase-js 2.119.1 de verdade: carrega sem erro, e quando não tem rede mostra "Sem conexão com o servidor".
- **Ainda não foi testado contra o servidor de verdade**, porque a minha máquina não acessa o Supabase pela rede. O primeiro teste real é abrir o jogo em 2 celulares.

## 6. Mudanças de 04/12 (jogo ligado à rede)

- **Esquadrão = solo ou duo (máximo 2).** A partida continua com até 10 sobreviventes: os outros são bots (só o host controla os bots).
  - No cliente já está travado: `Rede.config.maxEsquadrao = 2` (o `convidar` recusa com `esquadrao_cheio`), e o lobby mostra `x/2`.
  - **No banco ainda está 10.** A migração `toca_esquadrao_max_2` está pronta em `supabase_toca_esquadrao_max2.sql` (convidar e responder_convite com limite 2 + gatilho que trava o 3º membro), mas o `apply_migration` pede aprovação e foi cancelado automaticamente. Falta o dono aprovar/aplicar (e depois testar numa transação desfeita).
- **Expedição de 20 minutos** (`S.dur = 1200`).
- **Correção no `rede.js` (host):** a presença pode chegar fora de ordem; um cliente que entrava antes de "ver" o líder se promovia a host (dois hosts = robôs duplicados). Agora o host original sempre vence quando está presente e há 6 s de tolerância até ele aparecer (`escolherHost` + checagem no `tick`).
- **Jogo ligado** (`index.html`): tela de entrada (convidado / e-mail / offline), apelido no primeiro acesso, painel Amigos, Lobby do esquadrão, convite como aviso em qualquer tela, partida online:
  - mesma semente de mapa e missão (o líder manda em `iniciarPartida({missao})`); o mapa da superfície é gerado com gerador semeado;
  - host: IA dos robôs, Colosso, caixas, drops e bots; manda `Rede.partida.robos` 10x/s com `[id,x,z,lado,código,vida%]` (código = tipo*10 + bits 1 piscando, 2 caído, 4 atacando; bots levam nome e paleta; Colosso tem id `'C'`);
  - outros: desenham o estado; tiros vão por `Rede.partida.tiro` (arma 0 rifle, 1 escopeta, 2 bot, 10 vigia, 11 atirador). O dano em robô vai como evento `dano` e o host aplica (não é repassado); bala de robô e artilharia são calculadas por quem leva; mordida de cão vem do host como `ferido`;
  - eventos: `caixa`, `drop`, `pega` (o host confere se ainda existe), `morto`, `art`, `alarme`, `caes`, `fim`;
  - extração/morte é individual; quem termina sai da partida; se for o host, o próximo assume os robôs (`aoHost`).
- **Teste sem servidor:** `index.html?rede=fake` carrega `teste/supabase-fake.js` no lugar do supabase-js; o `rede.js` de verdade roda em cima dele. O "banco" fica num SharedWorker (`teste/fake-banco-worker.js`) e o Realtime passa por BroadcastChannel. `node teste/teste-rede.js` abre 2 abas e confere entrada, amigos, convite, lobby, partida, troca de host, convidado desligado e modo offline (prints em `teste/prints/`). Esses arquivos não vão para o bucket.

## 5. O que falta / próximos passos

- ~~Ligar o jogo ao módulo~~ (feito, ver seção 6). Falta o **teste real em 2 celulares** e aplicar a migração do limite 2.
- **Segurança dos canais.** Os canais Realtime são públicos, com ids impossíveis de adivinhar. Dá para trapacear na própria partida mandando posição falsa, o que num PvE cooperativo é aceitável. Mais para frente dá para trocar por "canais privados" com regras no banco.
- **Presença online.** O `toca-lobby` é um canal só, para todo mundo. Serve bem até algumas centenas de jogadores online.
- **Login com Google** (depois).
