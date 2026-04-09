# StudyFlow -- 디자인 문서

> Show Me The PRD로 생성됨 (2026-04-09)
> 학생·수험생을 위한 습관 + 할 일 + 포모도로 통합 모바일 앱

---

## 문서 구성

| 문서 | 내용 | 언제 읽나 |
|------|------|----------|
| [01_PRD.md](./01_PRD.md) | 뭘 만드는지, 누가 쓰는지, 성공 기준 | 프로젝트 시작 전 / 방향 흔들릴 때 |
| [02_DATA_MODEL.md](./02_DATA_MODEL.md) | DB 테이블 구조와 관계 | Supabase 스키마 만들 때 |
| [03_PHASES.md](./03_PHASES.md) | Phase 1/2/3 기능 분리 계획 | 개발 순서 정할 때, AI에게 범위 줄 때 |
| [04_PROJECT_SPEC.md](./04_PROJECT_SPEC.md) | 기술 스택, DO NOT, 환경변수 | AI에게 코드 시킬 때마다 함께 공유 |

---

## 한눈에 보는 프로젝트

- **앱 이름**: StudyFlow (확정 전)
- **타겟**: 학생·수험생
- **플랫폼**: iOS + Android (React Native + Expo)
- **백엔드**: Supabase (DB + Auth)
- **인증**: Google / Apple 소셜 로그인
- **MVP 기간**: 약 3주

---

## 다음 단계

Phase 1을 시작하려면 [03_PHASES.md](./03_PHASES.md)의 **"Phase 1 시작 프롬프트"** 를 복사해서 Claude Code에 붙여넣으세요.

```
이 PRD를 읽고 Phase 1을 구현해주세요.
@PRD/01_PRD.md
@PRD/02_DATA_MODEL.md
@PRD/04_PROJECT_SPEC.md
...
```

---

## 미결 사항 종합 ([NEEDS CLARIFICATION])

- [ ] 앱 이름 "StudyFlow" 확정 여부
- [ ] 포모도로 시간 커스텀 가능 여부 (25분 고정 vs 조절 가능)
- [ ] 자정 기준 스트릭 초기화 시 타임존 처리 방법
- [ ] App Store / Google Play 정식 출시 계획 (TestFlight 내부 테스트만?)
- [ ] HabitLog 날짜 기준: 로컬 타임존 vs UTC
- [ ] PomodoroSession의 break 세션 기록 여부
- [ ] Expo managed workflow 유지 vs bare workflow 전환 시점
