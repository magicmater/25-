# flask 모듈 임포트
from flask import Flask
# 플라스크 객체 생성
app = Flask(__name__)
# 요청 주소와 실행함수 연결
@app.route('/')
def index():
    return 'hello'
# 이 파일이 실행되면, flask app 객체를 실행해서
# 서버 시작
if __name__ == '__main__' :
    app.run()