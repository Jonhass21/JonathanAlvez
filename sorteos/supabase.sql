-- Plataforma de sorteos: base de datos en Supabase
-- Pegá todo este archivo en Supabase > SQL Editor > New query y tocá "Run".
-- Se puede correr más de una vez sin romper nada.

create extension if not exists pgcrypto;

-- Quiénes pueden entrar al panel (se cargan a mano, ver README)
create table if not exists public.admins (
  user_id uuid primary key references auth.users(id) on delete cascade
);

create table if not exists public.sorteos (
  id uuid primary key default gen_random_uuid(),
  slug text unique not null check (slug ~ '^[a-z0-9-]{2,40}$'),
  titulo text not null check (char_length(titulo) between 1 and 80),
  premio text not null default '',
  precio numeric(12,2) not null default 0 check (precio >= 0),
  desde int not null default 0,
  hasta int not null default 50,
  fecha date,
  info_pago text not null default '',
  whatsapp text not null default '',
  abierto boolean not null default true,
  ganador int,
  created_at timestamptz not null default now(),
  check (desde >= 0 and hasta >= desde and hasta - desde < 1000)
);

create table if not exists public.reservas (
  id bigint generated always as identity primary key,
  sorteo_id uuid not null references public.sorteos(id) on delete cascade,
  numero int not null,
  nombre text not null check (char_length(btrim(nombre)) between 1 and 60),
  telefono text not null default '' check (char_length(telefono) <= 30),
  pagado boolean not null default false,
  nota text not null default '' check (char_length(nota) <= 200),
  created_at timestamptz not null default now(),
  unique (sorteo_id, numero)
);

create or replace function public.es_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where user_id = auth.uid())
$$;

create or replace function public.numero_valido(s uuid, n int) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.sorteos where id = s and abierto and n between desde and hasta)
$$;

alter table public.admins enable row level security;
alter table public.sorteos enable row level security;
alter table public.reservas enable row level security;

-- Permisos por columna: el público nunca ve teléfonos, notas ni pagos
revoke all on public.admins, public.sorteos, public.reservas from anon, authenticated;
grant select on public.sorteos to anon;
grant select, insert, update, delete on public.sorteos to authenticated;
grant select (id, sorteo_id, numero, nombre, created_at) on public.reservas to anon;
grant insert (sorteo_id, numero, nombre, telefono) on public.reservas to anon;
grant select, insert, update, delete on public.reservas to authenticated;
grant select on public.admins to authenticated;
grant execute on function public.es_admin(), public.numero_valido(uuid, int) to anon, authenticated;

drop policy if exists "admins se ven a si mismos" on public.admins;
create policy "admins se ven a si mismos" on public.admins for select to authenticated using (user_id = auth.uid());

drop policy if exists "todos ven sorteos" on public.sorteos;
create policy "todos ven sorteos" on public.sorteos for select to anon, authenticated using (true);
drop policy if exists "admin maneja sorteos" on public.sorteos;
create policy "admin maneja sorteos" on public.sorteos for all to authenticated using (public.es_admin()) with check (public.es_admin());

drop policy if exists "publico ve numeros" on public.reservas;
create policy "publico ve numeros" on public.reservas for select to anon using (true);
drop policy if exists "admin ve reservas" on public.reservas;
create policy "admin ve reservas" on public.reservas for select to authenticated using (public.es_admin());
drop policy if exists "publico reserva" on public.reservas;
create policy "publico reserva" on public.reservas for insert to anon, authenticated
  with check ((pagado = false and nota = '' and public.numero_valido(sorteo_id, numero)) or public.es_admin());
drop policy if exists "admin edita reservas" on public.reservas;
create policy "admin edita reservas" on public.reservas for update to authenticated using (public.es_admin()) with check (public.es_admin());
drop policy if exists "admin borra reservas" on public.reservas;
create policy "admin borra reservas" on public.reservas for delete to authenticated using (public.es_admin());
