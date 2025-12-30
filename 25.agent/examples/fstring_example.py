"""Simple f-string example from the report.
Demonstrates immediate evaluation behavior of f-strings.

한국어 설명:
- 이 예제는 f-string이 중괄호 안의 표현식을 즉시 평가하여 결과 문자열을 생성하는 동작을 보여줍니다.
"""

def main():
    # 변수 설정: 예제에서는 이름을 하드코딩합니다.
    name = "Alice"
    # f-string은 중괄호 내부의 표현식을 즉시 평가하여 결과 문자열에 삽입합니다.
    # 여기서는 name.upper()가 호출되어 'ALICE'가 됩니다.
    greeting = f"Hello {name.upper()}"
    # 결과 출력
    print(greeting)


if __name__ == "__main__":
    # 스크립트로 직접 실행될 때만 main()을 호출합니다.
    main()
