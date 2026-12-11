-- 뮤즈 초대코드 나눔판 (1인사장 자료실 /muse-codes/)
-- Supabase SQL Editor에서 한 번 실행: https://supabase.com/dashboard/project/rhsybaerkrcbxlokhtri/sql
-- 누구나 코드 등록·조회 가능, 수정·삭제는 불가(운영자만 대시보드에서). 투표는 함수로만 +1.

create table if not exists muse_codes (
  id uuid primary key default gen_random_uuid(),
  code text not null unique check (code ~ '^[A-Z0-9]{6}$'),
  worked int not null default 0,
  dead int not null default 0,
  pinned boolean not null default false,
  created_at timestamptz not null default now(),
  last_ok timestamptz
);

alter table muse_codes enable row level security;

drop policy if exists "muse_codes_read" on muse_codes;
create policy "muse_codes_read" on muse_codes for select using (true);

drop policy if exists "muse_codes_insert" on muse_codes;
create policy "muse_codes_insert" on muse_codes for insert
  with check (worked = 0 and dead = 0 and pinned = false and last_ok is null);

-- 갱신·삭제 정책 없음 → 방문자는 바꿀 수 없음

create or replace function muse_vote(p_code text, p_ok boolean)
returns void language sql security definer set search_path = public as $$
  update muse_codes
     set worked = worked + case when p_ok then 1 else 0 end,
         dead   = dead   + case when p_ok then 0 else 1 end,
         last_ok = case when p_ok then now() else last_ok end
   where code = upper(p_code);
$$;

revoke all on function muse_vote(text, boolean) from public;
grant execute on function muse_vote(text, boolean) to anon, authenticated;

-- 1인사장 코드 고정 (2026-12-11 기준 28회 남음 = 2회 사용됨)
insert into muse_codes (code, worked, pinned, last_ok) values ('KSMRH4', 2, true, now())
on conflict (code) do update set pinned = true;
