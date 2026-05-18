
# Diagnóstico Excel + Power BI Intermedio con Supabase

Esta versión está pensada para publicar en GitHub + Streamlit Cloud y guardar resultados en Supabase.

## Arquitectura

- Código: GitHub
- App: Streamlit Cloud
- Base de datos: Supabase PostgreSQL
- Participantes: responden y ven su resultado
- Admin: entra con clave y ve resultados acumulados

## Archivos

- `app.py`: app principal
- `requirements.txt`: dependencias
- `supabase_schema.sql`: tablas y políticas en Supabase
- `.streamlit/secrets.toml.example`: ejemplo de secretos

## Paso 1: Crear tablas en Supabase

1. Entra a Supabase.
2. Abre tu proyecto.
3. Ve a SQL Editor.
4. Copia y ejecuta el contenido de `supabase_schema.sql`.

Esto crea:
- `results`: resumen por persona
- `details`: detalle pregunta por pregunta

## Paso 2: Obtener credenciales Supabase

En Supabase:
- Project Settings > API
- Copia:
  - Project URL
  - anon public key

## Paso 3: Subir a GitHub

Sube estos archivos a un repositorio:

- `app.py`
- `requirements.txt`
- `supabase_schema.sql`

No subas claves reales a GitHub.

## Paso 4: Desplegar en Streamlit Cloud

1. Entra a Streamlit Community Cloud.
2. New app.
3. Conecta tu repositorio GitHub.
4. Main file path: `app.py`.
5. En Settings > Secrets pega:

```toml
SUPABASE_URL = "https://TU-PROYECTO.supabase.co"
SUPABASE_KEY = "TU_ANON_KEY"
ADMIN_PASSWORD = "tu_clave_admin"
```

6. Deploy.

## Paso 5: Uso

- Participantes: comparten el link público de Streamlit.
- Admin: mismo link > Panel admin > clave.

## Seguridad

Esta versión usa la ANON KEY y políticas RLS simples para permitir insert/select.
Para un uso más seguro en producción, se recomienda:
- Crear autenticación real de admin.
- Usar Supabase Auth.
- Restringir SELECT para usuarios no admin mediante Edge Functions o un backend seguro.
- Usar una tabla de respuestas que no sea visible por anon.

La clave admin de Streamlit evita que usuarios normales vean la tabla desde la interfaz, pero no reemplaza una seguridad backend completa si el link y claves son públicas.


## Actualización: campo Matrícula / ID colaborador

Esta versión agrega el campo `matricula` al formulario y al panel admin.

Si ya tenías la app funcionando en Supabase, debes ejecutar una sola vez en **Supabase > SQL Editor**:

```sql
alter table public.results
add column if not exists matricula text;
```

También puedes ejecutar el archivo:

```text
migration_add_matricula.sql
```

Luego reemplaza `app.py` en GitHub y reinicia la app en Streamlit Cloud (**Manage app > Reboot app**).

En el panel admin verás ahora:

- Matrícula
- Nombre
- Correo
- Área
- Puntaje
- Nivel sugerido
- Ruta recomendada
- Recomendaciones de refuerzo
