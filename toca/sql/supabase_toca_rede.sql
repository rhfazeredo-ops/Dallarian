-- Migração aplicada no Supabase em 2026-12-04 como 'toca_rede_amigos_esquadrao' (cópia de referência).
-- TOCA: perfis, amizades, esquadrões e convites (tudo com prefixo toca_)
-- Não mexe em nada do Dallarian. Escrita só por funções RPC (security definer).

-- ---------- utilidades ----------
create or replace function public.toca_gerar_codigo()
returns text
language plpgsql
volatile
set search_path = ''
as $$
declare
  alfabeto constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; -- sem 0/O/1/I
  c text;
  i int;
begin
  loop
    c := '';
    for i in 1..6 loop
      c := c || substr(alfabeto, 1 + floor(random() * length(alfabeto))::int, 1);
    end loop;
    exit when not exists (select 1 from public.toca_perfis p where p.codigo_amigo = c);
  end loop;
  return c;
end;
$$;

-- ---------- tabelas ----------
create table public.toca_perfis (
  id            uuid primary key references auth.users(id) on delete cascade,
  apelido       text not null check (apelido ~ '^[[:alnum:]_ .\-]{3,16}$'),
  codigo_amigo  text not null unique check (codigo_amigo ~ '^[A-Z0-9]{6}$'),
  criado_em     timestamptz not null default now(),
  ultimo_visto  timestamptz not null default now()
);
create unique index toca_perfis_apelido_unico on public.toca_perfis (lower(apelido));

create table public.toca_amizades (
  id            bigint generated always as identity primary key,
  de            uuid not null references public.toca_perfis(id) on delete cascade,
  para          uuid not null references public.toca_perfis(id) on delete cascade,
  estado        text not null default 'pedido' check (estado in ('pedido','aceito','recusado')),
  criado_em     timestamptz not null default now(),
  atualizado_em timestamptz not null default now(),
  check (de <> para)
);
create unique index toca_amizades_par_unico on public.toca_amizades (least(de, para), greatest(de, para));
create index toca_amizades_para_idx on public.toca_amizades (para);
create index toca_amizades_de_idx on public.toca_amizades (de);

create table public.toca_esquadroes (
  id         uuid primary key default gen_random_uuid(),
  lider      uuid not null references public.toca_perfis(id) on delete cascade,
  estado     text not null default 'lobby' check (estado in ('lobby','em_partida','encerrado')),
  partida_id uuid,
  criado_em  timestamptz not null default now()
);
create index toca_esquadroes_lider_idx on public.toca_esquadroes (lider);

create table public.toca_esquadrao_membros (
  esquadrao_id uuid not null references public.toca_esquadroes(id) on delete cascade,
  usuario      uuid not null references public.toca_perfis(id) on delete cascade,
  entrou_em    timestamptz not null default now(),
  primary key (esquadrao_id, usuario)
);
create index toca_esquadrao_membros_usuario_idx on public.toca_esquadrao_membros (usuario);

create table public.toca_convites (
  id           bigint generated always as identity primary key,
  de           uuid not null references public.toca_perfis(id) on delete cascade,
  para         uuid not null references public.toca_perfis(id) on delete cascade,
  esquadrao_id uuid not null references public.toca_esquadroes(id) on delete cascade,
  estado       text not null default 'pendente' check (estado in ('pendente','aceito','recusado','cancelado')),
  criado_em    timestamptz not null default now(),
  expira_em    timestamptz not null default now() + interval '5 minutes',
  check (de <> para)
);
create index toca_convites_para_idx on public.toca_convites (para, estado);
create index toca_convites_de_idx on public.toca_convites (de);
create index toca_convites_esq_idx on public.toca_convites (esquadrao_id);

-- ---------- RLS ----------
alter table public.toca_perfis            enable row level security;
alter table public.toca_amizades          enable row level security;
alter table public.toca_esquadroes        enable row level security;
alter table public.toca_esquadrao_membros enable row level security;
alter table public.toca_convites          enable row level security;

-- ninguém escreve direto: só RPC
revoke all on public.toca_perfis, public.toca_amizades, public.toca_esquadroes,
              public.toca_esquadrao_membros, public.toca_convites from anon, authenticated;

-- perfis: qualquer logado vê só apelido e código (colunas liberadas uma a uma)
grant select (id, apelido, codigo_amigo) on public.toca_perfis to authenticated;
create policy toca_perfis_ler on public.toca_perfis
  for select to authenticated using (true);

-- amizades: só as minhas
grant select on public.toca_amizades to authenticated;
create policy toca_amizades_ler on public.toca_amizades
  for select to authenticated
  using ((select auth.uid()) in (de, para));

-- convites: só os que mandei ou recebi
grant select on public.toca_convites to authenticated;
create policy toca_convites_ler on public.toca_convites
  for select to authenticated
  using ((select auth.uid()) in (de, para));

-- membros: só dos esquadrões em que eu estou
create or replace function public.toca_sou_membro(esq uuid)
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (select 1 from public.toca_esquadrao_membros m
                 where m.esquadrao_id = esq and m.usuario = auth.uid());
$$;

grant select on public.toca_esquadrao_membros to authenticated;
create policy toca_membros_ler on public.toca_esquadrao_membros
  for select to authenticated
  using ((select public.toca_sou_membro(esquadrao_id)));

-- esquadrões: os meus, ou um para o qual tenho convite
grant select on public.toca_esquadroes to authenticated;
create policy toca_esquadroes_ler on public.toca_esquadroes
  for select to authenticated
  using (
    (select public.toca_sou_membro(id))
    or exists (select 1 from public.toca_convites c
               where c.esquadrao_id = toca_esquadroes.id and c.para = (select auth.uid()))
  );

-- ---------- RPCs ----------

-- cria o perfil se não existir e marca "visto agora"; devolve o meu perfil completo
create or replace function public.toca_garantir_perfil()
returns table (id uuid, apelido text, codigo_amigo text, criado_em timestamptz, ultimo_visto timestamptz, convidado boolean)
language plpgsql
volatile
security definer
set search_path = ''
as $$
declare
  eu uuid := auth.uid();
  cod text;
begin
  if eu is null then raise exception 'precisa estar logado'; end if;
  if not exists (select 1 from public.toca_perfis p where p.id = eu) then
    cod := public.toca_gerar_codigo();
    insert into public.toca_perfis (id, apelido, codigo_amigo)
    values (eu, 'Rato' || cod, cod)
    on conflict do nothing;
  else
    update public.toca_perfis p set ultimo_visto = now() where p.id = eu;
  end if;
  return query
    select p.id, p.apelido, p.codigo_amigo, p.criado_em, p.ultimo_visto,
           coalesce((auth.jwt() ->> 'is_anonymous')::boolean, false)
    from public.toca_perfis p where p.id = eu;
end;
$$;

-- "batimento": atualiza ultimo_visto (chamar ~1x/min)
create or replace function public.toca_ping()
returns void
language sql
volatile
security definer
set search_path = ''
as $$
  update public.toca_perfis set ultimo_visto = now() where id = auth.uid();
$$;

create or replace function public.toca_definir_apelido(novo text)
returns text
language plpgsql
volatile
security definer
set search_path = ''
as $$
declare
  eu uuid := auth.uid();
  limpo text := btrim(novo);
begin
  if eu is null then raise exception 'precisa estar logado'; end if;
  if limpo is null or limpo !~ '^[[:alnum:]_ .\-]{3,16}$' then
    raise exception 'apelido_invalido' using hint = '3 a 16 letras, numeros, espaco, _ . -';
  end if;
  if exists (select 1 from public.toca_perfis p where lower(p.apelido) = lower(limpo) and p.id <> eu) then
    raise exception 'apelido_em_uso';
  end if;
  update public.toca_perfis set apelido = limpo where id = eu;
  if not found then raise exception 'sem_perfil'; end if;
  return limpo;
end;
$$;

-- adicionar amigo pelo código. Se a outra pessoa já tinha me pedido, vira amizade aceita.
create or replace function public.toca_adicionar_amigo(codigo text)
returns table (amizade_id bigint, estado text, amigo_id uuid, amigo_apelido text)
language plpgsql
volatile
security definer
set search_path = ''
as $$
declare
  eu uuid := auth.uid();
  alvo public.toca_perfis%rowtype;
  a public.toca_amizades%rowtype;
begin
  if eu is null then raise exception 'precisa estar logado'; end if;
  select * into alvo from public.toca_perfis p where p.codigo_amigo = upper(btrim(codigo));
  if not found then raise exception 'codigo_nao_encontrado'; end if;
  if alvo.id = eu then raise exception 'codigo_e_seu'; end if;

  select * into a from public.toca_amizades x
   where least(x.de, x.para) = least(eu, alvo.id) and greatest(x.de, x.para) = greatest(eu, alvo.id);

  if not found then
    insert into public.toca_amizades (de, para) values (eu, alvo.id) returning * into a;
  elsif a.estado = 'aceito' then
    null; -- já são amigos
  elsif a.de = alvo.id and a.estado = 'pedido' then
    update public.toca_amizades x set estado = 'aceito', atualizado_em = now() where x.id = a.id returning * into a;
  else
    -- eu já tinha pedido, ou foi recusado: refaz o pedido a partir de mim
    update public.toca_amizades x set de = eu, para = alvo.id, estado = 'pedido', atualizado_em = now()
     where x.id = a.id returning * into a;
  end if;
  return query select a.id, a.estado, alvo.id, alvo.apelido;
end;
$$;

-- aceitar/recusar pedido recebido
create or replace function public.toca_responder_amizade(amizade bigint, aceitar boolean)
returns text
language plpgsql
volatile
security definer
set search_path = ''
as $$
declare
  novo text := case when aceitar then 'aceito' else 'recusado' end;
begin
  update public.toca_amizades
     set estado = novo, atualizado_em = now()
   where id = amizade and para = auth.uid() and estado = 'pedido';
  if not found then raise exception 'pedido_nao_encontrado'; end if;
  return novo;
end;
$$;

create or replace function public.toca_remover_amigo(amigo uuid)
returns void
language sql
volatile
security definer
set search_path = ''
as $$
  delete from public.toca_amizades
   where least(de, para) = least(auth.uid(), amigo) and greatest(de, para) = greatest(auth.uid(), amigo);
$$;

-- lista amigos e pedidos (com ultimo_visto só para amigos)
create or replace function public.toca_listar_amigos()
returns table (amizade_id bigint, amigo_id uuid, apelido text, codigo_amigo text,
               estado text, enviado_por_mim boolean, ultimo_visto timestamptz)
language sql
stable
security definer
set search_path = ''
as $$
  select a.id,
         p.id, p.apelido, p.codigo_amigo, a.estado,
         a.de = auth.uid(),
         case when a.estado = 'aceito' then p.ultimo_visto end
    from public.toca_amizades a
    join public.toca_perfis p on p.id = case when a.de = auth.uid() then a.para else a.de end
   where auth.uid() in (a.de, a.para)
     and a.estado <> 'recusado'
   order by a.estado, p.apelido;
$$;

-- cria um esquadrão novo com eu como líder (sai de outros lobbies antes)
create or replace function public.toca_criar_esquadrao()
returns uuid
language plpgsql
volatile
security definer
set search_path = ''
as $$
declare
  eu uuid := auth.uid();
  novo uuid;
begin
  if eu is null then raise exception 'precisa estar logado'; end if;
  perform public.toca_sair_de_todos(eu);
  insert into public.toca_esquadroes (lider) values (eu) returning id into novo;
  insert into public.toca_esquadrao_membros (esquadrao_id, usuario) values (novo, eu);
  return novo;
end;
$$;

-- interna: tira o usuário de todos os esquadrões (passa a liderança ou encerra)
create or replace function public.toca_sair_de_todos(quem uuid)
returns void
language plpgsql
volatile
security definer
set search_path = ''
as $$
declare
  e record;
  sucessor uuid;
begin
  for e in select m.esquadrao_id from public.toca_esquadrao_membros m where m.usuario = quem loop
    delete from public.toca_esquadrao_membros m where m.esquadrao_id = e.esquadrao_id and m.usuario = quem;
    sucessor := null;
    select m.usuario into sucessor from public.toca_esquadrao_membros m
     where m.esquadrao_id = e.esquadrao_id order by m.entrou_em limit 1;
    if sucessor is null then
      update public.toca_esquadroes set estado = 'encerrado' where id = e.esquadrao_id;
      update public.toca_convites set estado = 'cancelado'
       where esquadrao_id = e.esquadrao_id and estado = 'pendente';
    else
      update public.toca_esquadroes set lider = sucessor where id = e.esquadrao_id and lider = quem;
    end if;
  end loop;
end;
$$;

create or replace function public.toca_sair_esquadrao()
returns void
language plpgsql
volatile
security definer
set search_path = ''
as $$
begin
  if auth.uid() is null then raise exception 'precisa estar logado'; end if;
  perform public.toca_sair_de_todos(auth.uid());
end;
$$;

-- convida um AMIGO para o meu esquadrão
create or replace function public.toca_convidar(amigo uuid, esquadrao uuid)
returns bigint
language plpgsql
volatile
security definer
set search_path = ''
as $$
declare
  eu uuid := auth.uid();
  cid bigint;
begin
  if eu is null then raise exception 'precisa estar logado'; end if;
  if not public.toca_sou_membro(esquadrao) then raise exception 'nao_esta_no_esquadrao'; end if;
  if not exists (select 1 from public.toca_esquadroes s where s.id = esquadrao and s.estado = 'lobby') then
    raise exception 'esquadrao_fechado';
  end if;
  if not exists (select 1 from public.toca_amizades a
                  where a.estado = 'aceito'
                    and least(a.de, a.para) = least(eu, amigo) and greatest(a.de, a.para) = greatest(eu, amigo)) then
    raise exception 'nao_e_amigo';
  end if;
  if exists (select 1 from public.toca_esquadrao_membros m where m.esquadrao_id = esquadrao and m.usuario = amigo) then
    raise exception 'ja_esta_no_esquadrao';
  end if;
  -- evita spam: cancela convite pendente anterior igual
  update public.toca_convites set estado = 'cancelado'
   where de = eu and para = amigo and esquadrao_id = esquadrao and estado = 'pendente';
  insert into public.toca_convites (de, para, esquadrao_id) values (eu, amigo, esquadrao) returning id into cid;
  return cid;
end;
$$;

-- convites pendentes e válidos que recebi
create or replace function public.toca_meus_convites()
returns table (id bigint, de uuid, de_apelido text, esquadrao_id uuid, criado_em timestamptz, expira_em timestamptz)
language sql
stable
security definer
set search_path = ''
as $$
  select c.id, c.de, p.apelido, c.esquadrao_id, c.criado_em, c.expira_em
    from public.toca_convites c
    join public.toca_perfis p on p.id = c.de
   where c.para = auth.uid() and c.estado = 'pendente' and c.expira_em > now()
   order by c.criado_em desc;
$$;

-- responder convite. Se aceitar: sai de outros esquadrões e entra neste. Devolve o id do esquadrão (ou null).
create or replace function public.toca_responder_convite(convite bigint, aceitar boolean)
returns uuid
language plpgsql
volatile
security definer
set search_path = ''
as $$
declare
  eu uuid := auth.uid();
  c public.toca_convites%rowtype;
  qtd int;
begin
  select * into c from public.toca_convites x where x.id = convite and x.para = eu for update;
  if not found or c.estado <> 'pendente' then raise exception 'convite_nao_encontrado'; end if;
  if not aceitar then
    update public.toca_convites set estado = 'recusado' where id = convite;
    return null;
  end if;
  if c.expira_em <= now() then raise exception 'convite_expirado'; end if;
  if not exists (select 1 from public.toca_esquadroes s where s.id = c.esquadrao_id and s.estado = 'lobby') then
    raise exception 'esquadrao_fechado';
  end if;
  select count(*) into qtd from public.toca_esquadrao_membros m where m.esquadrao_id = c.esquadrao_id;
  if qtd >= 10 then raise exception 'esquadrao_cheio'; end if;
  perform public.toca_sair_de_todos(eu);
  insert into public.toca_esquadrao_membros (esquadrao_id, usuario) values (c.esquadrao_id, eu)
  on conflict do nothing;
  update public.toca_convites set estado = 'aceito' where id = convite;
  return c.esquadrao_id;
end;
$$;

-- o esquadrão em que estou agora (se houver) com os membros
create or replace function public.toca_meu_esquadrao()
returns table (esquadrao_id uuid, lider uuid, estado text, partida_id uuid, usuario uuid, apelido text)
language sql
stable
security definer
set search_path = ''
as $$
  select s.id, s.lider, s.estado, s.partida_id, p.id, p.apelido
    from public.toca_esquadrao_membros eu
    join public.toca_esquadroes s on s.id = eu.esquadrao_id and s.estado <> 'encerrado'
    join public.toca_esquadrao_membros m on m.esquadrao_id = s.id
    join public.toca_perfis p on p.id = m.usuario
   where eu.usuario = auth.uid()
   order by m.entrou_em;
$$;

-- só o líder: marca a partida como iniciada e devolve o id da partida (canal toca-raid-<id>)
create or replace function public.toca_iniciar_partida(esquadrao uuid)
returns uuid
language plpgsql
volatile
security definer
set search_path = ''
as $$
declare
  pid uuid := gen_random_uuid();
begin
  update public.toca_esquadroes
     set estado = 'em_partida', partida_id = pid
   where id = esquadrao and lider = auth.uid() and estado = 'lobby';
  if not found then raise exception 'so_o_lider_no_lobby'; end if;
  update public.toca_convites set estado = 'cancelado' where esquadrao_id = esquadrao and estado = 'pendente';
  return pid;
end;
$$;

-- só o líder: volta o esquadrão ao lobby depois da partida
create or replace function public.toca_voltar_lobby(esquadrao uuid)
returns void
language plpgsql
volatile
security definer
set search_path = ''
as $$
begin
  update public.toca_esquadroes set estado = 'lobby', partida_id = null
   where id = esquadrao and lider = auth.uid() and estado = 'em_partida';
end;
$$;

-- ---------- permissões das funções ----------
revoke execute on function
  public.toca_gerar_codigo(), public.toca_sou_membro(uuid), public.toca_garantir_perfil(),
  public.toca_ping(), public.toca_definir_apelido(text), public.toca_adicionar_amigo(text),
  public.toca_responder_amizade(bigint, boolean), public.toca_remover_amigo(uuid),
  public.toca_listar_amigos(), public.toca_criar_esquadrao(), public.toca_sair_de_todos(uuid),
  public.toca_sair_esquadrao(), public.toca_convidar(uuid, uuid), public.toca_meus_convites(),
  public.toca_responder_convite(bigint, boolean), public.toca_meu_esquadrao(),
  public.toca_iniciar_partida(uuid), public.toca_voltar_lobby(uuid)
from public, anon, authenticated;

grant execute on function
  public.toca_sou_membro(uuid), public.toca_garantir_perfil(), public.toca_ping(),
  public.toca_definir_apelido(text), public.toca_adicionar_amigo(text),
  public.toca_responder_amizade(bigint, boolean), public.toca_remover_amigo(uuid),
  public.toca_listar_amigos(), public.toca_criar_esquadrao(), public.toca_sair_esquadrao(),
  public.toca_convidar(uuid, uuid), public.toca_meus_convites(),
  public.toca_responder_convite(bigint, boolean), public.toca_meu_esquadrao(),
  public.toca_iniciar_partida(uuid), public.toca_voltar_lobby(uuid)
to authenticated;

-- ---------- realtime (postgres_changes respeita o RLS acima) ----------
alter publication supabase_realtime add table public.toca_convites, public.toca_amizades;
