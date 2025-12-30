# flask 
# python의 경량 웹 서비스 프레임워크
# 새로운 콘다 환경을 생성해도 됩니다
# conda create -n flask_env python=3.10     3번
# 새 환경을 생성하면, 해당 환경에서 flask 설치 해야 합니다
# pip install flask            1번
# conda install flask          2번 4번
#우측하단 3.1018(flask_env) 뜨게해야함    5번

# flask 프레임워크 전부를 임포트
#   import flask <- 입력해서 빨간밑줄 안나오게해야함

# flask 프레임워크 중 Flask 라이브러리만 가져옴
from flask import Flask
# flask 객체 생성
app = Flask(__name__) #app:Flask 객체를 담을 변수 이름(관례적으로 app사용)
                      #(__name__) : 현재 실행중인 모듈의 이름을
                      #              Flask 클래스에 전달  
                      #  "지금 실행 중인 이 파일의 경로를 기준으로
                      #  Flask 서버를 설정하겠다" 라는 의미
                      
# 주소와 함수를 연결
@app.route('/')   #이 아래에 오는 함수를 / 경로의 요청과 연결해라" 라는 뜻
                    # 웹서버(flask)에 '/'주소로  요청되면
def hello_flask():  # 이 함수를 실행해주세요
    # 문자열 "Hell..."를 반환
    return """<html>
    <body>
        <p>플라스크 서버에서 반환한 문서입니다</p>
        <p>수정내용입니다</p>
    </body>
</html>"""

if __name__ == "__main__" : #Flask 프로그램에서 서버 실행을 시작하는 구문
    # 이 파일이 직접 실행될때에 디버그모드로 서버를 실행하면
    # 변경 내용을 바로 반영해 줍니다
    app.run(debug=True)   #flask 객체의 run()함수를 실행
    #debug=True를 넣으면 코드 수정 시 서버가 자동으로 재시작됩니다.