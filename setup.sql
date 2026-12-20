create extension if not exists vector with schema extensions;
create table if not exists ferncastle.policy_chunks (
 version text not null, section text not null, body text not null,
 embedding extensions.vector(1536) not null, primary key(version,section));
alter table ferncastle.policy_chunks enable row level security;
revoke all on ferncastle.policy_chunks from anon, authenticated;
