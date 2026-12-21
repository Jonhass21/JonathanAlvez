# Sorteos online

Página pública donde la gente elige su número, y un panel privado donde el organizador ve quién reservó, marca los pagos y sortea.

- `index.html`: página para la gente. Link: `https://jonhass21.github.io/JonathanAlvez/sorteos/?s=<link-corto>`
- `admin.html`: panel del organizador (con usuario y contraseña).
- `supabase.sql`: crea la base de datos y los permisos.
- `config.js`: los datos de conexión a Supabase.

## Puesta en marcha (una sola vez, unos 10 minutos)

1. Creá una cuenta gratis en https://supabase.com y un proyecto nuevo (región São Paulo).
2. En el proyecto, andá a **SQL Editor > New query**, pegá todo `supabase.sql` y tocá **Run**.
3. Andá a **Authentication > Sign In / Providers** y desactivá **Allow new users to sign up** (así nadie más se puede crear una cuenta).
4. En **Authentication > Users > Add user > Create new user**, creá tu usuario con tu email y una contraseña. Marcá **Auto Confirm User**.
5. Volvé a **SQL Editor** y corré esto, con tu email:
   ```sql
   insert into public.admins (user_id)
   select id from auth.users where email = 'tu-email@ejemplo.com';
   ```
6. En **Project Settings > API** (o **API Keys**) copiá la **Project URL** y la clave **anon / publishable**, y pegalas en `config.js`. Esa clave es pública, se puede subir al repo. Nunca pongas la clave `service_role` / `secret`.
7. Entrá a `admin.html`, iniciá sesión, tocá **Nuevo sorteo**, completá los datos y copiá el link para la gente.

## Cómo funciona

- La gente toca un número libre, pone nombre y WhatsApp, y queda reservado. Si dos eligen el mismo a la vez, la base de datos acepta solo al primero.
- El público ve los números ocupados con el nombre abreviado (ej. "Ana L."). Nunca ve teléfonos, notas ni quién pagó.
- En el panel ves todas las reservas, marcás pagado, escribís por WhatsApp, editás, liberás números, cargás reservas a mano, descargás la lista en CSV y sorteás entre los pagados. Al sortear, las reservas se cierran.
- Podés tener varios sorteos; cada uno tiene su link corto.
- El plan gratis de Supabase pausa el proyecto si pasa 7 días sin uso; se reactiva desde el panel de Supabase.
