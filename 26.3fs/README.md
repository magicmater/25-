# 운명상담소 도담 (Dodam) — 개발 README

빠른 시작

1. 의존성 설치

```bash
python -m pip install -r requirements.txt
```

2. 환경 변수 설정 (Windows 예)

CMD:

```bat
set GEMINI_API_KEY=your_key_here
python API_예제_코드.py
```

PowerShell:

```powershell
$env:GEMINI_API_KEY='your_key_here'
python API_예제_코드.py
```

3. 주요 파일

- `API_예제_코드.py`: Google GenAI 클라이언트 사용 예제(스트리밍 출력).
- `사주팔자프롬프트.md`: 시스템 프롬프트 원문(한국어).
- `docs/prd/dodam-prd.md`, `docs/tasks/dodam-tasks.md`: 생성된 PRD와 Task 목록.

추가 작업

- `services/llm_client.py` 및 `utils/manse_ryeok.py` 등 모듈화를 진행하세요.
