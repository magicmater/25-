import pymysql, pymysql.cursors
con = pymysql.connect( host = 'localhost', user = 'root', password = 'ezen', db = 'boardEX', charset = 'utf8', cursorclass = pymysql.cursors.DictCursor)
cursor = con.cursor()

# prepared Statements
# SQL 주입 공격에 대응하는 안전한 SQL문 작성 방법

# 문자열을 합연산으로 조립하는것은 위험합니다
# 마찬가지로 f 스트링 포멧팅도 SQL 주입 공격에는 대응하지 못합니다

# SQL 틀 / 데이터
# 검증 과정을 거치게 하는 방법 : prepared Statements

# sql문을 작성하는 문자열에 데이터를 넣을 자리를 %로 지정 : 플레이스 홀더
# s = string(문자열) 약어 ,%d : 정수(Integer) 자리,  %f :실수(Float) 자리
#주의:
#MySQL에서 파라미터 바인딩은 "%s"만 사용해야 합니다.
#%d, %f 같은 다른 포맷은 Python 문자열 포맷팅용,SQL 바인딩에서는 지원되지 않아요.
sql = 'select * from UserList where uID = %s and uPW = %s'

#sql = "select * from UserList where uID = 'honggd' and uPW = 'ezen' "

# sql문을 실행할때에, sql문, (데이터[,데이터])
# 데이터를 튜플 형태로 전달
#result = cursor.execute(sql, ('honggd','ezen'))
result = cursor.execute(sql, ('honggd',"1234' or '1' = '1"))
if result < 1 :
    print('아이디 혹은 비번이 올바르지 않습니다')
else :
    uName = cursor.fetchone()['uName']
    print(f"{uName}님 반갑습니다")
con.close()

'''
    sql문 작성시
    1. 문자열 합연산으로 dql문 작성은 금지
    2. f-string :where컬럼 =' {변수명}' 금지
    
    3. where 컬럼 = '%s'   <-- '  '금지
    4. 데이터는 튜플로 전달
        --(1) <- 튜플 아님
        -- 원소가 하나인 튜플 ,를 표시
        --('ezne',)
    5. 보안 관점에서 주의 사항
        -- 모든 사용자 입력은 기본적으로 비신뢰를 바탕으로 작업
        -- SQL 구조와 데이터는 분리
        -- 서버에서 검증 : 클라이언트 검증 우회        

'''

dataList = []
dataList = [1]
dataList = [1,2]
dataList = [1,2,]
dataTuple = (1,2)
#dataTuple = (1)   <-- 튜플 아님 dataTuple = (1,) 이렇게 해야함
 