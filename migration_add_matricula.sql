-- Ejecutar en Supabase > SQL Editor si ya tenías creada la tabla results.
-- Agrega la columna matrícula sin borrar resultados anteriores.

alter table public.results
add column if not exists matricula text;
