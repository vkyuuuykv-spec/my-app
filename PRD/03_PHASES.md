# StudyFlow -- Phase 분리 계획

> 한 번에 다 만들면 복잡해져서 품질이 떨어집니다.
> Phase별로 나눠서 각각 "진짜 동작하는 제품"을 만듭니다.

---

## Phase 1: MVP (약 3주)

### 목표
Phase 1이 끝나면 학생이 할 일을 추가하고, 습관을 매일 체크하고, 포모도로 타이머로 공부 시간을 기록할 수 있다. 알림도 울린다.

### 기능
- [ ] 할 일 추가 / 완료 체크 / 삭제
- [ ] 마감일 입력 + D-day 뱃지 표시
- [ ] 습관 등록 + 매일 체크 (체크하면 HabitLog 생성)
- [ ] 연속 스트릭 카운터 (자정 기준)
- [ ] 포모도로 타이머 (25분 집중 + 5분 휴식)
- [ ] 오늘의 집중 시간 합산 (완료된 work 세션 합계)
- [ ] Daily reminder 푸시 알림 (사용자 지정 시간)

### 데이터
- User, Task, Habit, HabitLog, PomodoroSession
- Subject는 스키마에 정의하되 UI에서 사용 안 함

### 인증
- Google 소셜 로그인 (Supabase Auth)
- Apple 로그인 (iOS App Store 정책 필수)

### "진짜 제품" 체크리스트
- [ ] 실제 Supabase DB 연결 (목업 데이터 X)
- [ ] 실제 Supabase Auth 인증 (하드코딩된 계정 X)
- [ ] Expo EAS Build로 TestFlight / Play 내부 테스트 배포
- [ ] 다른 기기에서 같은 계정으로 로그인 시 데이터 동기화 확인

### Phase 1 시작 프롬프트

```
이 PRD를 읽고 Phase 1을 구현해주세요.
@PRD/01_PRD.md
@PRD/02_DATA_MODEL.md
@PRD/04_PROJECT_SPEC.md

Phase 1 범위:
- 할 일 추가 / 완료 체크 / 삭제 (마감일 + D-day)
- 습관 등록 + 매일 체크 + 연속 스트릭
- 포모도로 타이머 (25/5분) + 오늘의 집중 시간 합산
- Daily reminder 푸시 알림 (Expo Notifications)
- Google / Apple 소셜 로그인 (Supabase Auth)

반드시 지켜야 할 것:
- 04_PROJECT_SPEC.md의 "절대 하지 마" 목록 준수
- 실제 Supabase DB 연결 (목업 데이터 X)
- 실제 소셜 로그인 (하드코딩 X)
- Subject 기능은 Phase 1에서 UI 노출 안 함 (DB 스키마에만 포함)
```

---

## Phase 2: 확장 (약 3주)

### 전제 조건
- Phase 1이 TestFlight / Play 내부 테스트에 안정적으로 배포된 상태

### 목표
과목별로 할 일을 분류하고, 주간 리포트와 습관 히트맵으로 자신의 패턴을 볼 수 있다.

### 기능
- [ ] 과목(Subject) 등록 + 색상 선택
- [ ] 할 일 생성/편집 시 과목 연동
- [ ] 홈 화면 과목별 색상 태그 표시
- [ ] 주간 완료률 통계 카드 (할 일 X/Y개 완료)
- [ ] 습관 캘린더 히트맵 (월별 체크 현황)

### 추가 데이터
- Subject 테이블 활성화 (스키마는 Phase 1에서 이미 생성됨)
- Task.subject_id 외래키 연결 UI 추가

### 통합 테스트
- Phase 1 기능(할 일, 습관, 포모도로, 알림)이 과목 추가 후에도 정상 동작하는지 확인
- 기존 Task(subject_id = null)가 "미분류" 과목으로 정상 표시되는지 확인

---

## Phase 3: 고도화 (약 4주)

### 전제 조건
- Phase 1 + 2가 실 사용자에게 안정적으로 운영 중

### 목표
수험생에게 특화된 D-day 시험 일정 관리, 공부 시간 분석 차트, 홈 화면 위젯까지 지원한다.

### 기능
- [ ] D-day 시험 일정 등록 (시험명 + 날짜, 별도 카운트다운 화면)
- [ ] 과목별 누적 공부 시간 차트 (PomodoroSession × Subject)
- [ ] iOS 홈 화면 위젯 (오늘 할 일 수, 스트릭, 집중 시간)
- [ ] 데이터 클라우드 백업 (Supabase → JSON 내보내기/가져오기)

### 주의사항
- iOS 위젯은 Expo의 네이티브 모듈 또는 bare workflow 전환 필요 — 사전 검토 필수
- D-day 시험 일정은 Task와 별도 엔티티(Exam) 추가 필요 (스키마 마이그레이션)

---

## Phase 로드맵 요약

| Phase | 핵심 기능 | 상태 |
|-------|----------|------|
| Phase 1 (MVP) | 할 일 + 습관 스트릭 + 포모도로 + 알림 | 시작 전 |
| Phase 2 | 과목 분류 + 주간 통계 + 히트맵 | Phase 1 완료 후 |
| Phase 3 | D-day 시험 + 차트 + 위젯 + 백업 | Phase 2 완료 후 |
