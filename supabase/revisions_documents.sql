-- Cap Révisions : un document par matière, plus le journal des réponses.
create table public.revisions_documents (
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  doc_id text not null check (char_length(doc_id) between 1 and 40),
  data jsonb not null check (pg_column_size(data) <= 1000000),
  primary key (user_id, doc_id)
);

-- Chaque personne ne voit et ne modifie que ses propres fiches.
alter table public.revisions_documents enable row level security;
revoke all on public.revisions_documents from anon, authenticated;
grant select, insert, update, delete on public.revisions_documents to authenticated;

create policy "Lire ses fiches" on public.revisions_documents
  for select to authenticated using ((select auth.uid()) = user_id);
create policy "Ajouter ses fiches" on public.revisions_documents
  for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "Modifier ses fiches" on public.revisions_documents
  for update to authenticated
  using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "Supprimer ses fiches" on public.revisions_documents
  for delete to authenticated using ((select auth.uid()) = user_id);
