-- TOCA: esquadrão é solo ou duo (máximo 2 membros). A partida continua com até 10 sobreviventes (bots/outros).
-- AINDA NÃO APLICADA: aplicar como migração "toca_esquadrao_max_2" (apply_migration precisa de aprovação do dono).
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
  if (select count(*) from public.toca_esquadrao_membros m where m.esquadrao_id = esquadrao) >= 2 then
    raise exception 'esquadrao_cheio';
  end if;
  update public.toca_convites set estado = 'cancelado'
   where de = eu and para = amigo and esquadrao_id = esquadrao and estado = 'pendente';
  insert into public.toca_convites (de, para, esquadrao_id) values (eu, amigo, esquadrao) returning id into cid;
  return cid;
end;
$$;

create or replace function public.toca_responder_convite(convite bigint, aceitar boolean)
 returns uuid
 language plpgsql
 security definer
 set search_path to ''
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
  if qtd >= 2 then raise exception 'esquadrao_cheio'; end if;
  perform public.toca_sair_de_todos(eu);
  insert into public.toca_esquadrao_membros (esquadrao_id, usuario) values (c.esquadrao_id, eu)
  on conflict do nothing;
  update public.toca_convites set estado = 'aceito' where id = convite;
  return c.esquadrao_id;
end;
$$;

-- trava final no banco: nenhum esquadrão passa de 2 membros
create or replace function public.toca_limite_esquadrao()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  perform 1 from public.toca_esquadroes s where s.id = new.esquadrao_id for update;
  if (select count(*) from public.toca_esquadrao_membros m where m.esquadrao_id = new.esquadrao_id) >= 2 then
    raise exception 'esquadrao_cheio';
  end if;
  return new;
end;
$$;
revoke all on function public.toca_limite_esquadrao() from public, anon, authenticated;
drop trigger if exists toca_limite_esquadrao on public.toca_esquadrao_membros;
create trigger toca_limite_esquadrao before insert on public.toca_esquadrao_membros
for each row execute function public.toca_limite_esquadrao();
