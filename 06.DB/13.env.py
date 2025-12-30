# 운영체제의 환경변수에 주요정보를 저장하고사용하는 방법

# 운영체제가 제공하는 기능 사용 : 운영체제 라이브러리
import os

# 운영체제의 환경변수 가져오기
# os.environ['변수이름']
print(os.environ['tmp'])
print(os.environ['temp'])
print(type(os.environ))
#딕셔너리와 사용성은 같지만 딕셔너리가 아님
#없는 변수 이름으로 호출하면 오류 발생

# DBUSERID : root
# DBUSERPW : ezen
# DBNAME : boardEX

uID = os.environ['DBUSERID']
uPW = os.environ['DBUSERPW']
dbname = os.environ['DBNAME']
print(f"{dbname}에 {uID} 계정을 사용하고 {uPW} 비번으로 접속")

# os.environ['변수이름']
# 환경변수가 존재하는지확인하기
varName ='PYTHON_HOME'
if varName in os.environ :
    result =os.environ[varName]
    print(f"{varName} : {result}")
else :
    print(f'{varName} 환경변수가 존재하지 않습니다')

result = os.environ.get('PYTHON_HOME')
print(f"PYTHON_HOME : {result}")

result = os.environ.get('PYTHON_HOME','사용할 경로를 넣으세요')
print(f"PYTHON_HOME : {result}")
                
# 사용자 환경변수는 해당 사용자로 로그인시 전역변수처럼 사용가능
result = os.environ.get('AICLASS','기본값 넣으세요')
print(f"JAVA_HOME : {result}")

# 운영체제 환경 변수는 해당 시스템에 로그인하는 모든 계정에 오픈됩니다

# a.py ->id : admin / pw : hong
# b.py ->id : user  / pw : ezen
 
# .env 파일 -> 변수이름 = 값 
'''

    service --- user --- a.py
             |        ㄴ- .env
             ㄴboard  --- b.py
                      ㄴ- .env
''' 

# .env를 사용하기 위한 라이브러리 설치
# pip install python-dotenv  
from dotenv import load_dotenv
#. env의 내용을 환경변수에 추가
load_dotenv()
uName = os.environ.get('uName')
age = os.environ.get('age')
print( uName," ", age)