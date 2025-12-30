import pymysql, pymysql.cursors
con = pymysql.connect( host = 'localhost', user = 'root', password = 'ezen', db = 'boardEX', charset = 'utf8', cursorclass = pymysql.cursors.DictCursor)
cursor = con.cursor()

# 1. 회원 정보 수정
#   -- 요청한 유저가 해당 회원 정보를 수정할 권한이 있는가?
#       1. 해당 유저 : 비번 요구 검증
#       2. 권한이 있는 관리자 : 관리자 인증

# 2. 해당 회원 정보 조회 : 유저에게 전달

# 3. 수정할 내용을 전달 받음

# 4. 전달 받은 데이터 검증 

# 5. SQL 완성 -> 실행

# 6. 실행 결과에 따라
#       -- 실패 : 실패 안내
#       -- 성공 : SQL문 실행의 성공 / 데이터 변경 확인
#           -- 변경되지 않았으면 : 안내
#           -- 변경되었으면 : 회원 정보 조회 페이지로 이동

print('정보를 수정할 회원의 관리번호를 입력하세요 ')
uIDX = input("관리번호 : \n")
if uIDX.strip() == '' :
    print("올바르지 않은 입력입니다")
    exit()
try :
    uIDX = int(uIDX)
except Exception as e:
    print("관리번호는 정수입니다")
    exit()
# 입력한 관리번호를 사용하는 회원이 있는지 확인
sql = ' select * from UserList where uIDX = %s '
result = cursor.execute(sql, (uIDX,))
if result < 1 :
    print('해당 회원이 존재하지 않습니다')
    exit()
else :
    data = cursor.fetchone()

# 해당 회원 정보를 수정할수 있는 권한이 있는지 확인
print('아이디 비번을 입력하세요')
uID = input("아이디 : \n")
if uID.strip() == '' :
    print("올바르지 않은 입력입니다")
    exit()
uPW = input("비번 : \n")
if uPW.strip() == '' :
    print("올바르지 않은 입력입니다")
    exit()
# 해당 계정 사용자인가 확인
sql = ' select * from UserList where uIDX = %s and uID = %s and uPW = %s '
result = cursor.execute(sql, (uIDX, uID, uPW))
if result < 1 :

    # 해당 계정 사용자가 아님
    #print ('아이디 혹은 비번이 잘못되었습니다')
    # 그럼 관리장인가?
    sql = 'select * from UserList where uID =%s and uPW =%s and level = %s'
    result = cursor.execute(sql, (uID,uPW,'A')) #(uID, uPW, 'A')는 튜플형태로 실제 값을 전달하는 부분
    #execute()의 리턴값 result는조회된 행(row)의 개수를 뜻합니다.
                        #0이면 조건에 맞는 계정이 없음 ,1 이상이면 조건에 맞는 계정이 있음
    if result < 1: 
        #관리자도 아님
        print('해당 계정의 수정 권한이 없습니다')
        exit()
    print("관리자 권한으로 회원 정보를 수정합니다")
else :
    print("해당 계정의 소유자 인증이 완료되었습니다")

# 회원 정보를 표시 -> 수정할 정보 입력
userData = f'''------------------------------
관리번호    : {data['uIDX']}
------------------------------
회원성명    : {data['uName']}
------------------------------
아이디      : {data['uID']}
------------------------------
이메일      : {data['uEmail']}
------------------------------
가입일자    : {data['joinDate']}
------------------------------
계정권한    : {data['level']}
------------------------------
활성상태    : {data['isActivate']}
------------------------------  '''
print(userData)
# 수업 진행을 위해 직접 입력받지 않고 임의의 데이터로 변경
data['uEmail'] = 'ezen@ezen.com'
data['isActivate'] = False
sql = '''update UserList set
    uName = %s, uPW = %s, uEmail = %s, level = %s, isActivate = %s
    where uIDX = %s '''
newDate = ( data['uName'], data['uPW'], data['uEmail'], data['level'], data['isActivate'], uIDX )
try :
    result = cursor.execute(sql, newDate)
    if result < 1 :
        print('회원정보를 수정하지 못했습니다')
        con.rollback()
    else :
        print('회원정보를 수정했습니다')
        con.commit()
        # 변경된 회원정보를 조회하고 출력
        sql = ' select * from UserList where uIDX = %s '
        result = cursor.execute(sql, (uIDX,))
        data = cursor.fetchone()
        print(f'''------------------------------
관리번호    : {data['uIDX']}
------------------------------
회원성명    : {data['uName']}
------------------------------
아이디      : {data['uID']}
------------------------------
이메일      : {data['uEmail']}
------------------------------
가입일자    : {data['joinDate']}
------------------------------
계정권한    : {data['level']}
------------------------------
활성상태    : {data['isActivate']}
------------------------------  ''')

except Exception as e :
    print(e)
    con.rollback()
con.close()