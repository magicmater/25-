#파이썬은 변수 선언하지 않습니다
name = "홍길동"
age =30
#print(name)
#print(age)
#print(addr): 사용한적 없는 변수는 인식할수 없습니다
#파이선의 모든 변수는 참조변수 입니다
#파이선의 모든 리터럴은 
#id() 객체의 식별자(메모리 주소 유사 값) : 확인객체의 식별자 출력
print(id(name))
print(id("홍길동"))
print(id(30))
print(id(30))
# 기존에 문자열이 들어가 있던 변수에 숫자 넣기
name =   1234
print(name)
#동적 타이밍 지원: 타입변경을 해줌 , type() : 변수의 타입 확인
print(type(1))             #class 'int'
print(type("A"))             #class'str'
print(type(3.14))          #class 'float' 
print(type('A'))           #class 'str'
print(type(name))          #name에 1234 들어있음  -> int 
age = 2000000000
print(age)
name = True                #python의 boolean은 True /False 
print(name)                #소문자 true 또는 false는 인식하지 못합니다
print(type(name))            ##class bool

#파이썬에서는 모든 값이 객체입니다.
#그리고 모든 변수는 그 객체를 가리키는 참조변수입니다.
#변수가 실제 데이터를 직접 담지 않고, 그 데이터가 있는 메모리 위치(주소)를 가리킨다
#즉, 값이 있는 메모리 주소를 저장하는 변수

