# StudyFlow -- 데이터 모델

> 이 문서는 앱에서 다루는 핵심 데이터의 구조를 정의합니다.
> 개발자가 아니어도 이해할 수 있는 "개념적 ERD"입니다.

---

## 전체 구조

```
[User] --1:N--> [Subject]
   |
   ├--1:N--> [Task] --N:1--> [Subject]
   |
   ├--1:N--> [Habit] --1:N--> [HabitLog]
   |
   └--1:N--> [PomodoroSession] --N:1--> [Task] (optional)
```

---

## 엔티티 상세

### User (사용자)
앱을 사용하는 학생. 소셜 로그인으로 생성됨.

| 필드 | 설명 | 예시 | 필수 |
|------|------|------|------|
| id | 고유 식별자 (자동 생성) | uuid-abc-123 | O |
| email | 이메일 주소 | student@gmail.com | O |
| name | 표시 이름 | 김수험 | X |
| created_at | 가입일 (자동) | 2026-04-09 | O |

### Subject (과목)
수학, 영어, 국어처럼 할 일을 분류하는 카테고리. Phase 1에는 없고 Phase 2에서 추가됨. 데이터 모델에는 미리 정의.

| 필드 | 설명 | 예시 | 필수 |
|------|------|------|------|
| id | 고유 식별자 | uuid-sub-001 | O |
| user_id | 이 과목의 주인 | uuid-abc-123 | O |
| name | 과목명 | 수학 | O |
| color | 색상 코드 | #FF6B6B | O |
| created_at | 생성일 | 2026-04-09 | O |

### Task (할 일)
오늘 또는 특정 날짜까지 완료해야 할 단건 작업.

| 필드 | 설명 | 예시 | 필수 |
|------|------|------|------|
| id | 고유 식별자 | uuid-task-001 | O |
| user_id | 이 할 일의 주인 | uuid-abc-123 | O |
| subject_id | 연결된 과목 (Phase 2) | uuid-sub-001 | X |
| title | 할 일 제목 | 수학 문제집 5p | O |
| due_date | 마감일 | 2026-04-12 | X |
| is_completed | 완료 여부 | true | O |
| completed_at | 완료한 시각 | 2026-04-10 14:30 | X |
| created_at | 생성일 | 2026-04-09 | O |

### Habit (습관)
매일 반복하는 루틴. 연속 유지 일수(스트릭)를 추적함.

| 필드 | 설명 | 예시 | 필수 |
|------|------|------|------|
| id | 고유 식별자 | uuid-hab-001 | O |
| user_id | 이 습관의 주인 | uuid-abc-123 | O |
| name | 습관 이름 | 영단어 50개 복습 | O |
| streak | 현재 연속 일수 | 7 | O |
| created_at | 생성일 | 2026-04-01 | O |

### HabitLog (습관 체크 기록)
하루에 하나씩 쌓이는 습관 완료 기록. 스트릭 계산의 근거.

| 필드 | 설명 | 예시 | 필수 |
|------|------|------|------|
| id | 고유 식별자 | uuid-log-001 | O |
| habit_id | 어떤 습관인지 | uuid-hab-001 | O |
| date | 기록 날짜 (YYYY-MM-DD) | 2026-04-09 | O |
| is_checked | 오늘 완료했는지 | true | O |

### PomodoroSession (집중 세션)
포모도로 타이머 한 사이클 기록. 오늘의 집중 시간 합산에 사용됨.

| 필드 | 설명 | 예시 | 필수 |
|------|------|------|------|
| id | 고유 식별자 | uuid-pom-001 | O |
| user_id | 이 세션의 주인 | uuid-abc-123 | O |
| task_id | 연결된 할 일 (선택) | uuid-task-001 | X |
| start_time | 타이머 시작 시각 | 2026-04-09 14:00 | O |
| end_time | 타이머 종료 시각 | 2026-04-09 14:25 | X |
| duration_min | 집중 시간(분) | 25 | O |
| session_type | 집중(work) or 휴식(break) | work | O |

---

## 관계 요약

- User 1명이 여러 개의 Subject(과목), Task(할 일), Habit(습관), PomodoroSession을 가짐
- Task 1개는 선택적으로 Subject 1개에 속함 (Phase 2에서 활성화)
- Habit 1개에 여러 개의 HabitLog(날짜별 체크 기록)가 쌓임
- PomodoroSession은 선택적으로 Task 1개와 연결됨

---

## 왜 이 구조인가

학생 투두+습관 앱 리서치에 따르면, 핵심은 "할 일의 단발성"과 "습관의 반복성"을 분리하는 것이다. Task는 완료하면 사라지는 단건, Habit은 매일 쌓이는 로그 구조로 나눈 이유가 여기에 있다.

- **확장성**: Subject 필드(subject_id)를 Task에 미리 nullable로 정의해두어 Phase 2에서 DB 스키마 변경 없이 과목 연동 가능
- **단순성**: 공유/팀 기능이 없으므로 user_id 기준 데이터 분리만으로 충분, 별도 workspace 테이블 불필요
- **스트릭 계산**: HabitLog를 날짜별로 쌓아두면 자정 기준 스트릭 재계산이 서버 사이드에서 정확하게 가능

---

## [NEEDS CLARIFICATION]

- [ ] 스트릭(streak) 필드를 Habit에 직접 저장 vs HabitLog에서 매번 계산할지
- [ ] HabitLog의 날짜가 사용자 로컬 타임존 기준인지 UTC 기준인지
- [ ] PomodoroSession의 break(휴식) 세션도 기록할지, work만 기록할지
