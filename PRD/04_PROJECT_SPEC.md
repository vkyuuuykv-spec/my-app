# StudyFlow -- 프로젝트 스펙

> AI가 코드를 짤 때 지켜야 할 규칙과 절대 하면 안 되는 것.
> 이 문서를 AI에게 항상 함께 공유하세요.

---

## 기술 스택

| 영역 | 선택 | 이유 |
|------|------|------|
| 프레임워크 | React Native + Expo (SDK 52+) | JS/TS 기반, AI 코딩 툴 지원 가장 풍부, Expo EAS로 iOS/Android 동시 배포 |
| 백엔드/DB | Supabase | PostgreSQL 기반 실시간 DB + Auth 통합, 무료 티어로 MVP 운영 가능 |
| 상태관리 | Zustand | 보일러플레이트 최소, 모바일 앱에 가벼움 |
| 인증 | Supabase Auth (Google, Apple OAuth) | App Store 정책상 Apple 로그인 필수 |
| 알림 | Expo Notifications | Expo 생태계 내에서 iOS/Android 푸시 통합 처리 |
| 스타일링 | NativeWind (Tailwind for React Native) | Tailwind 문법 그대로 모바일 적용 |
| 내비게이션 | Expo Router (파일 기반) | Next.js 스타일 라우팅, AI 코딩에 친숙 |

---

## 프로젝트 구조

```
study-flow/
├── app/                    # Expo Router 페이지 (라우팅)
│   ├── (auth)/             # 로그인 화면
│   ├── (tabs)/             # 홈, 할 일, 습관, 타이머 탭
│   └── _layout.tsx         # 루트 레이아웃
├── components/             # 재사용 가능한 UI 조각
│   ├── tasks/              # 할 일 관련 컴포넌트
│   ├── habits/             # 습관 관련 컴포넌트
│   └── pomodoro/           # 타이머 관련 컴포넌트
├── lib/
│   ├── supabase.ts         # Supabase 클라이언트 설정
│   ├── notifications.ts    # Expo Notifications 설정
│   └── utils.ts            # 날짜 계산, 스트릭 계산 등
├── stores/                 # Zustand 상태 저장소
│   ├── taskStore.ts
│   ├── habitStore.ts
│   └── pomodoroStore.ts
├── types/                  # TypeScript 타입 정의
│   └── index.ts            # User, Task, Habit, HabitLog, PomodoroSession
├── .env.local              # 환경변수 (절대 GitHub에 올리지 말 것)
├── app.json                # Expo 앱 설정
└── package.json            # 의존성 목록
```

---

## 절대 하지 마 (DO NOT)

> AI에게 코드를 시킬 때 이 목록을 반드시 함께 공유하세요.

- [ ] API 키나 Supabase URL을 코드에 직접 쓰지 마 (.env.local 사용)
- [ ] 기존 Supabase DB 스키마를 임의로 변경하지 마 (마이그레이션 파일로 관리)
- [ ] mock/하드코딩 데이터로 기능이 완성됐다고 하지 마
- [ ] package.json의 기존 의존성 버전을 임의로 변경하지 마
- [ ] Phase 1 범위를 벗어난 기능(과목 분류, 차트 등)을 구현하지 마
- [ ] 포모도로 타이머가 백그라운드에서 멈추는 setInterval 방식 쓰지 마 (Expo TaskManager 사용)
- [ ] 스트릭 계산을 클라이언트 시간만으로 처리하지 마 (타임존 오류 위험)
- [ ] Apple 로그인 없이 App Store 심사 제출하지 마 (필수 정책)

---

## 항상 해 (ALWAYS DO)

- [ ] 변경하기 전에 어떤 파일을 수정할지 계획을 먼저 보여줘
- [ ] 환경변수는 .env.local에 저장하고 .gitignore에 포함
- [ ] TypeScript strict 모드 유지 (타입 오류 무시 금지)
- [ ] 에러 발생 시 사용자에게 알기 쉬운 한국어 메시지 표시
- [ ] 날짜/시간 처리는 dayjs 또는 date-fns 라이브러리 사용 (직접 계산 금지)
- [ ] 스트릭 계산 로직은 단위 테스트 작성
- [ ] Supabase Row Level Security(RLS) 정책으로 다른 사용자 데이터 접근 차단

---

## 테스트 방법

```bash
# 로컬 실행 (Expo Go 앱)
npx expo start

# TypeScript 타입 체크
npx tsc --noEmit

# 린트 체크
npx eslint .

# EAS 개발 빌드 (실기기 테스트)
eas build --profile development --platform ios
eas build --profile development --platform android
```

---

## 배포 방법

```bash
# TestFlight (iOS 내부 테스트)
eas build --profile preview --platform ios
eas submit --platform ios

# Google Play 내부 테스트
eas build --profile preview --platform android
eas submit --platform android
```

---

## 환경변수

| 변수명 | 설명 | 어디서 발급 |
|--------|------|------------|
| EXPO_PUBLIC_SUPABASE_URL | Supabase 프로젝트 URL | supabase.com → Project Settings → API |
| EXPO_PUBLIC_SUPABASE_ANON_KEY | Supabase 공개 키 | supabase.com → Project Settings → API |
| EXPO_PUBLIC_GOOGLE_CLIENT_ID | Google OAuth 클라이언트 ID | console.cloud.google.com |

> .env.local 파일에 저장. 절대 GitHub에 올리지 마세요.
> Expo 환경변수는 EXPO_PUBLIC_ 접두사가 있어야 앱에서 접근 가능.

---

## Supabase 초기 스키마 (참고용)

```sql
-- Phase 1에서 생성하는 테이블
create table subjects (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users not null,
  name text not null,
  color text not null default '#6B7280',
  created_at timestamptz default now()
);

create table tasks (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users not null,
  subject_id uuid references subjects(id) on delete set null,
  title text not null,
  due_date date,
  is_completed boolean default false,
  completed_at timestamptz,
  created_at timestamptz default now()
);

create table habits (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users not null,
  name text not null,
  streak integer default 0,
  created_at timestamptz default now()
);

create table habit_logs (
  id uuid primary key default gen_random_uuid(),
  habit_id uuid references habits(id) on delete cascade not null,
  date date not null,
  is_checked boolean default false,
  unique(habit_id, date)
);

create table pomodoro_sessions (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users not null,
  task_id uuid references tasks(id) on delete set null,
  start_time timestamptz not null,
  end_time timestamptz,
  duration_min integer not null,
  session_type text check (session_type in ('work', 'break')) default 'work',
  created_at timestamptz default now()
);

-- RLS 활성화
alter table subjects enable row level security;
alter table tasks enable row level security;
alter table habits enable row level security;
alter table habit_logs enable row level security;
alter table pomodoro_sessions enable row level security;

-- 본인 데이터만 접근 허용 (예시: tasks 테이블)
create policy "Users can only access their own tasks"
  on tasks for all using (auth.uid() = user_id);
```

---

## [NEEDS CLARIFICATION]

- [ ] Expo managed workflow 유지 vs bare workflow 전환 결정 (Phase 3 위젯 구현 전에 필요)
- [ ] Supabase 무료 티어 DB 용량 한계 도달 시 플랜 업그레이드 기준
- [ ] EAS Build 크레딧 무료 한도 초과 시 대응 방안
