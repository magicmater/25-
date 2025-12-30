# 파이썬 함수 선언과 실행

def myFun(x, y):
    print('myFun이 호출되었습니다')
    print( "x : ", x )
    print( "y : ", y )
    return x + y

result = myFun( 10, 3 )

print("함수 반환값 확인 : ",result)

# 매개변수 이름과 기본값
def DoWork( title, content, time ) :
    print("작업명 : ", title)
    print("작업내용 : ", content)
    print("작업기한 : ", time)

DoWork('복습', '파이썬 기본 문법', '2025-10-24')
DoWork( time='2025-10-24', title='복습' , content='파이썬 기본 문법')

def DoCal( numA, numB, op='+'):
    result = 0
    if op == '+' :
        result = numA + numB
    elif op == '-' :
        result = numA - numB
    elif op == '*' :
        result = numA * numB
    elif op == '/' :
        result = numA / numB
    else :
        print("지원하지 않는 연산자입니다")
        return
    print( f"{numA} {op} {numB} = {result}")
DoCal(10,3,'-')
DoCal(numA=10, numB=3, op='-')
# 기본값이 지정된 매개변수는 생략할 수 있습니다
DoCal(numA=10, numB=3)