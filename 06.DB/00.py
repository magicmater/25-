# 파이썬에서 mysql 연결하기 : 라이브러리 사용
# pip install pymysql
import pymysql
# DBMS 서버의 정보로 DBMS와의 연결을 담당하는 객체 생성 / 연결
con = pymysql.connect(  #pymysql : 파이썬에서 MySQL서버와 통신할수있게해주는 패키지
  #pymysql.connect: pymysql 안에 있는 connect() 함수를 호출해서 DB 연결 객체 생성
    host = 'localhost',         # 서버주소
    user = 'root',              # 접속에 사용할 계정
    password = 'ezen',          # 계정의 비번
    db = 'boardEX',             # 사용할 DB이름
    charset = 'utf8'            # SQL문과 결과를 주고 받을때 사용할 인코딩
)
# DB 연결 객체로부터 커서 객체를 생성
#cursor = con.cursor()
#con(Connection) : pymysql.connect()로 만든 데이터베이스 연결 객체
#.cursor() : SQL문을 실행할 수 있는 커서(Cursor) 객체를 생성하는 메서드
#     =>  MySQL 서버와 연결된 con 객체로부터 커서를 하나 생성하여,
#               그 커서를 cursor 변수에 저장한다

#con(데이터베이스 연결 객체)에서
#SQL문을 실행할 수 있는 “작업 도구(cursor)”를 꺼내는 명령
#  커서 :  데이터베이스와 연결된 상태(con)에서
#          SQL을 실행하고 결과를 주고받는 역할을 하는 객체.
#con = pymysql.connect(...) 로 DB에 연결한 뒤
#cursor = con.cursor() 하면, 이 커서 객체가 만들어집니다.
#커서를 이용하면: execute() 로 SQL문을 보낼 수 있고
#              fetchone() / fetchall() 로 결과를 가져올 수 있습니다.

# 커서 객체는, 결과 테이블을 받아오는 역할 / SQL문을 DBMS에 전달 기능
# sql = 'select * from UserList'
# 커서 객체에게 SQL문을 전달해서 '실행'요청 -> SQL문 실행결과를 result에 담기
# 실행 결과 -> 성공한 레코드 개수 / select, update, insert, delete
# result = cursor.execute(sql)
#   execute() 는 말 그대로 SQL 문장을 MySQL 서버에 실행시키는 함수
#   sql 변수 안에는 "SELECT . .." 또는 "INSERT ..." 같은 SQL 문자열이 들어있음
#       SELECT 문이라면 → 조회된 행(row)의 개수
#       INSERT, UPDATE, DELETE 문이라면 → 영향받은 행(row)의 개수

# 출력
# print(result)
# SQL문 실행 요청의 결과
# 1. 실행 성공
cursor = con.cursor()
sql = 'select * from UserList'
print("SQL :", sql)
result = cursor.execute(sql)
# “cursor가 sql 변수에 저장된 SQL문을 실행하고, 
# 그 실행 결과(영향받은 행의 개수)를 result라는 변수에 저장한다.”
print(result)       # 회원 데이터가 7건 -> 7 출력
sql = 'select * from UserList where uIDX > 100'
print("SQL :", sql)
result = cursor.execute(sql)
print(result)       # 회원번호가 100을 넘어가는 회원 데이터 없음 -> 0
# 2. 실행 오류
try :
    sql = 'select * from User'      # User 이름의 테이블이 없음
    print("SQL :", sql)
    result = cursor.execute(sql)
    print(result)
except Exception as e :
    print(e)
try :
    sql = 'select * fron User'      # 문법오류
    print("SQL :", sql)
    result = cursor.execute(sql)
    print(result)
except Exception as e :
    print(e)
    
    #위의 try 블록에서 코드가 실행되다가 예외(Exception)가 발생하면,
    #  그 예외를 잡아서(catch) 이 블록으로 흐름을 넘깁니다.
# except  :  예외를 처리하라
#Exception: 파이썬의 가장 일반적인 예외 최상위 클래스. 
                # 즉, 대부분의 런타임 에러를 다 잡습니다.
# except exception : 모든 종류의 예외를 다 잡아라
#as e: 발생한 예외 객체(instance) 를 e라는 변수에 바인딩합니다.
   

# 실행한 결과객체 확인하기
sql = 'select * from UserList'
print("SQL :", sql)
result = cursor.execute(sql)
# 조회 결과가 있으면
if result > 0 :
    # 테이블 정보를 출력하고
    print(cursor.description)
    #cursor.description은 SELECT문 실행 후 자동으로 만들어지는 컬럼(열)정보로
    #                     각 열의 이름, 자료형 등의 메타데이터가 들어 있습니다
   
    # ((1번컬럼정보),(2번컬럼정보),...(마지막컬럼정보))
    # ('uIDX', 3, None, 11, 11, 0, False)
    # (컬럼이름, 타입, 크기, 내부크기, 정밀도, 스케일, null허용여부)
    # 조회된 데이터 개수만큼 반복문
    for i in range(result) :
        # 커서 객체에게 데이터를 하나 꺼내달라고 요청
        data = cursor.fetchone()
        # 컬럼 개수 : len(cursor.description) / len(data)
        print('-'*30)
        for j in range(len(data)) :
            # 인덱스j인 컬럼의 이름
            # cursor.description[j][0]
            # 인덱스j인 컬럼의 데이터
            # data[j]
            print(cursor.description[j][0], " : ", data[j])
        #print('인덱스',i,' 데이터 : ',data)
# DBMS와의 연결 종료
con.close()