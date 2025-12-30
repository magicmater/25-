import pymysql
con = pymysql.connect(  #pymysql : 파이썬에서 MySQL서버와 통신할수있게해주는 패키지
  #pymysql.connect: pymysql 안에 있는 connect() 함수를 호출해서 DB 연결 객체 생성
    host = 'localhost',         # 서버주소
    user = 'root',              # 접속에 사용할 계정
    password = 'ezen',          # 계정의 비번
    db = 'boardEX',             # 사용할 DB이름
    charset = 'utf8'            # SQL문과 결과를 주고 받을때 사용할 인코딩
)

cursor = con.cursor()

sql = 'select * from UserList'
result = cursor.execute(sql)
if result > 0 :
    print(cursor.description)
    for i in range(result) :
        data = cursor.fetchone()
        print('-'*30)
        for j in range(len(data)) :
            print(cursor.description[j][0], " : ", data[j])
       
con.close()