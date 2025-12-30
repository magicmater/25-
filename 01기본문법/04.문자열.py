strData = ""                    #빈문자열
print(strData)
#String str = "전우치";
#str = ""                       #공백(화이트 스페이스)문자열
print(strData)
strData = "전우치"
print(strData)
strData = '전우치'
print(strData)

# 작은따옴표(')와 큰따옴표(")는 기본적으로 동일하게 문자열을 표현합니다.
# 상황에 맞춰서 혼용 가능:
# 문자열 안에 '가 포함되면 큰따옴표 사용 → "I'm happy"
# 문자열 안에 "가 포함되면 작은따옴표 사용 → '그는 "천재"라고 말했다'


# 문자열 내부에 줄바꿈을 포함하고 싶을때에는
# 여러줄을 문자열로 작성
strData = '''첫줄
   두번쨰줄
      세번째줄
마지막줄'''
print(strData)
strData = "전우치's 도술"
print(strData)
strData = '전우치\'s 도술'    # ' 를문자로
print(strData)
strData = '전우치\n 도술'     # \n : 줄바꿈 (New Line)  \t : 탭(Tab) 간격 띄움 
print(strData)
strData = '전우치\r 도술'     #/r : 커서 맨 앞으로 이동 ,같은 줄 맨 앞에서 덮어쓰기
print(strData)                   
#문자열의 합연산
strData = "전우치" + " " + "도술"
print(strData)
#문자열의 곱연산(문자열 반복하기)
strData="_+-"*20
print(strData)
strData = "이젠"*10
print(strData)
#문자열과 숫자의 합연산 x    => 숫자를 문자열로 변환
#strData = 30 + "살입니다"  => strData = str(30) + "살입니다"
strData = str(30) + "살입니다"
print(strData)
strData = '가나다라마바사\r123456\rabc'  #6
print(strData)
strData = '가나다라마바사\r1234567\rabc'    # 7
print(strData)

