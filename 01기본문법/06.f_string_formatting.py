# 03. f_string_formatting.py
#파이썬 3.6버젼이후부터 지원
# f"문자열{변수이름}문자열"
#문자열 앞에 f를 붙이고, {} 안에 변수나 연산식을 넣습니다.
#{변수} 자리에 값이 바로 들어가므로 + 연산자나 % 기호가 필요 없습니다

PI = 3.141592
name = "홍길동" 
age = 30
year = 2025
month = 9
day = 10
strData =f"원주율은 {PI}입니다"
print(strData)
strData =f"{name}의 나이는 {age}입니다"
print(strData)
strData =f"{year}년 {month}월 {day}일"
print(strData)
#{변수이름[:[채울문자][정렬방식]자리수]}
#            채울문자 : 남는 공간을 어떤 문자로 채울지 지정 (기본값: 공백)
#            정렬방식 : < 왼쪽정렬  ^ 가운데정렬  >오른정렬   ( 기본값 : 오른정렬 )
#            자리수 : 출력할 최소 자리수 지정 (기본값 : 필요한 만큼만)
#{변수이름}
#{변수이름:자리수}
#{변수이름:정렬방식자리수}
#{변수이름:채울문자정렬방식자리수}
# < 왼쪽정렬  ^ 가운데정렬  >오른정렬   ( 기본값 : 오른정렬 )
strData =f"{year}년 {month:2}월 {day:4}일"
print(strData)
strData =f"{year}년 {month:<4}월 {day:^4}일"
print(strData)
strData =f"{year}년 {month:0<4}월 {day:0^4}일" #0<4:왼쪽 정렬하고 빈칸을 0으로 채움
print(strData)                              #0^4: 가운데 정렬하고 빈칸을 0으로 채움  
strData =f"{year}년 {month:A<4}월 {day:B^4}일"
print(strData)
#실수의 자리수 표현
strData =f"원주율은 {PI:.2f}입니다"  
print(strData)                     
strData =f"원주율은 {PI:10.4f}입니다"#10.4f → 전체 10자리 확보, 소수점 아래 4자리 출력
print(strData)                      #.2f → 남는 앞자리는 기본적으로 공백으로 채움
strData =f"원주율은 {PI:0>10.4f}입니다"
print(strData)
strData =f"원주율은 {PI:010.4f}입니다"
print(strData)
strData =f"원주율은 {PI:5>10.4f}입니다"
print(strData)