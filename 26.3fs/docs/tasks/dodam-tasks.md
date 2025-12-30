# Tasks: Dodam implementation task list

위치: `docs/tasks/dodam-tasks.md`

## 개요
이 문서는 PRD(`docs/prd/dodam-prd.md`)를 기준으로 우선 순위가 높은 원자적 작업들을 나열합니다. 각 작업은 `TASK-` ID, 우선순위, 난이도, 완료 기준을 포함합니다.

## TASK-001: 개발 환경 및 의존성 설정
STATUS: NOT_STARTED

- 유형: Chore
- 관련 PRD 섹션: 시스템 아키텍처
- 우선순위: P0
- 난이도: S
- 목적: 개발자가 로컬에서 동일한 환경으로 작업할 수 있도록 의존성 파일과 기본 실행 스크립트를 마련.
- 상세 작업 내용:
  - [ ] `requirements.txt` 생성 (`google-genai`, `flask` 또는 `fastapi`, `pytest` 등)
  - [ ] 실행 가이드(`README.md` 단락) 추가
- 변경 예상 파일:
  - `requirements.txt`, `README.md`
- 완료 기준:
  - `python -m pip install -r requirements.txt` 성공

## TASK-002: LLM 클라이언트 모듈화 (`llm_client.py`)
STATUS: NOT_STARTED

- 유형: Refactor
- 관련 PRD 섹션: 핵심 로직
- 우선순위: P0
- 난이도: M
- 목적: `API_예제_코드.py`를 재사용 가능한 클라이언트 모듈로 바꿔 스트리밍 및 모킹을 지원.
- 상세 작업 내용:
  - [ ] `services/llm_client.py` 생성 (make_client, generate_stream API 추상화)
  - [ ] 테스트용 모킹 포인트 추가
- 변경 예상 파일:
  - `services/llm_client.py`, `tests/test_llm_client.py`
- 완료 기준:
  - `python -c "from services.llm_client import make_client; print('ok')"` 출력

## TASK-003: 만세력 유틸 (`utils/manse_ryeok.py`)
STATUS: NOT_STARTED

- 유형: Feature
- 관련 PRD 섹션: 핵심 로직, 오픈 이슈
- 우선순위: P1
- 난이도: M
- 목적: 생년월일시(양/음력, 윤달) → 8글자(간지) 변환 유틸 제공.
- 상세 작업 내용:
  - [ ] 외부 라이브러리 조사(`context7` 권장) 및 선택
  - [ ] 변환 함수 `to_ganji()` 구현 및 유닛 테스트 작성
- 완료 기준:
  - 제공된 샘플에 대해 기대한 8글자 출력(테스트 통과)

## TASK-004: Prompt Builder 및 안전 필터 (`services/prompt_builder.py`)
STATUS: NOT_STARTED

- 유형: Feature
- 관련 PRD 섹션: 핵심 로직, 보안/윤리
- 우선순위: P0
- 난이도: M
- 목적: `사주팔자프롬프트.md`를 소스 삼아 시스템 프롬프트를 조립하고, 민감 문구 필터를 적용.
- 상세 작업 내용:
  - [ ] `services/prompt_builder.py` 작성 (load_prompt, build_prompt(user_info, chat_history))
  - [ ] 금지 어구 감지 함수 추가 및 테스트
- 완료 기준:
  - 금지 문구 포함 입력에 대해 빌더가 호출을 거부하거나 안전화된 프롬프트 반환

## TASK-005: 캐시/중복 질문 로직
STATUS: NOT_STARTED

- 유형: Feature
- 관련 PRD 섹션: 핵심 로직
- 우선순위: P0
- 난이도: M
- 목적: 최근 24시간 동일 텍스트 Exact Match 시 DB 응답 재사용으로 비용 절감.
- 상세 작업 내용:
  - [ ] DB 인덱스 설계 및 쿼리 구현
  - [ ] 통합 테스트: 동일 질문에 대해 API 호출 생략 확인
- 완료 기준:
  - 통합 테스트 통과(캐시 반환)

## TASK-006: 컨텍스트 매니저 (`services/context_manager.py`)
STATUS: NOT_STARTED

- 유형: Feature
- 관련 PRD 섹션: 핵심 로직
- 우선순위: P1
- 난이도: L
- 목적: 대화 토큰/시간 기준 트리거(12h/80%) 및 1:3 분할 → 요약 호출 흐름 구현.
- 상세 작업 내용:
  - [ ] `should_summarize()` 구현
  - [ ] `summarize_old()` 호출 경로 및 최종 프롬프트 합성 구현
  - [ ] 관련 테스트 작성
- 완료 기준:
  - 긴 대화 샘플에서 요약 흐름이 실행되는 통합 테스트 통과

## TASK-007: 테스트 및 CI
STATUS: NOT_STARTED

- 유형: Test
- 관련 PRD 섹션: 품질 및 테스트
- 우선순위: P0
- 난이도: M
- 목적: LLM 모킹 포함 유닛 및 통합 테스트 추가, CI 스크립트(간단) 마련.
- 상세 작업 내용:
  - [ ] `pytest` 설정, `tests/` 추가
  - [ ] LLM 모킹으로 스트리밍 시나리오 테스트
- 완료 기준:
  - `pytest` 통과

---

우선순위(권장): TASK-001 → TASK-002 → TASK-004 → TASK-005 → TASK-007 → TASK-003 → TASK-006
