# PRD: 운명상담소 도담 (Dodam) — 제품 요구사항 문서

버전: 0.1.0
최종수정: 2025-12-23

## 한 줄 요약
사주(8글자) 기반의 현대적, 공감형 AI 상담 챗봇을 웹으로 제공하여 사용자가 개인화된 운세 해석과 실용적 조언을 얻도록 한다.

## 배경 및 목적
사주명리학 전문 지식을 LLM과 결합해 접근성을 높이고, 정확한 만세력(간지) 연동으로 잘못된 날짜 계산에 의한 오답을 줄인다. 비용·윤리적 위험을 줄이기 위해 중복질문 캐싱, 일일 요청 제한, 민감 발언 차단을 기본으로 둔다.

## 핵심 목표(측정 기준)
- 핵심 플로우(회원가입 → 사주입력 → 질문 → 응답) 정상 동작.
- 동일 질문 Exact Match 시 90% 이상에서 LLM 호출을 생략.
- 민감(수명/진단) 단정 발언 100% 차단 테스트 통과.

## 대상 사용자 및 시나리오
- 페르소나: 20~50대 웹 사용자, 사주 상담 초심자 및 관심자.
- 시나리오 예:
  1) 사용자는 회원가입 후 생년월일시(양/음력), 성별 입력 → 채팅 시작.
  2) 사용자는 사주 8글자(있으면 입력) 또는 생년월일을 제공 → 시스템은 정확한 간지를 확보하도록 유도하거나 외부 유틸을 통해 변환.

## 범위
- In-scope: 계정, 사주 정보 입력/저장, LLM 연동(GenAI 예제 기반), 캐시/중복검사, 컨텍스트 요약(1:3 분할), 기본 채팅 UI 또는 CLI 시뮬레이터.
- Out-of-scope: 결제/유료구독(초기), 고가용성 생산 배포(초기 PoC 제외), 복잡한 추천 엔진.

## 데이터 모델(요약)
- users: user_id, email, password_hash, birth_date, birth_time, gender, calendar_type
- chat_logs: log_id, user_id, role(user/assistant), message, tokens, is_summary, created_at
- daily_usage: usage_id, user_id, usage_date, query_count

## 시스템 아키텍처(요약)
- 기술스택 권장: Python 3.12, Flask (or FastAPI), MySQL, pytest.
- LLM 연동: `google-genai` 사용 예제가 `API_예제_코드.py`에 있음(스트리밍 패턴, `GEMINI_API_KEY`).
- 모듈 제안: `services/llm_service.py`, `services/prompt_builder.py`, `services/context_manager.py`, `utils/manse_ryeok.py`.

## 핵심 로직
1. 사용자 입력 → 만세력(8글자) 확보(유틸 또는 사용자 제공).
2. Prompt Builder: `사주팔자프롬프트.md`의 System Prompt + 사용자 8글자 결합.
3. 캐시 검사(Exact Match, 최근 24시간) → 캐시 반환 시 API 호출 생략.
4. 컨텍스트 트리거(12시간 경과 OR token>80%) → 대화 분할(과거:최근=3:1) → 과거 요약 → 최종 프롬프트 생성.
5. LLM 호출(스트리밍) → 응답 저장 → 사용자에 반환.

## 보안/윤리
- 민감 발언(수명/의료 단정) 금지 규칙은 프롬프트에 고정.
- API 키는 환경변수(`GEMINI_API_KEY`)로 관리, 리포지토리 미노출.

## 성공 시나리오 및 차기 단계
- PoC 완료 후: 만세력 자동화 유틸(`utils/manse_ryeok.py`) 구현, 단위/통합 테스트 확충, 간단 UI 배포.

## 오픈 이슈
- 만세력(양/음력/윤달) 정확한 변환 방법(외부 라이브러리 선택 또는 자체 구현).
- GenAI 툴(예: GoogleSearch) 권한/비용 검증.

---
참고: 이 문서는 `.github/3fs/create-prd.md` 템플릿과 `요구분석서_초안.md`, `사주팔자프롬프트.md`, `API_예제_코드.py`의 내용을 반영해 작성되었습니다.
