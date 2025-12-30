from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_flask():
    return """<html>
    <body>
        <p>플라스크 서버에서 반환한 문서입니다</p>
        <p>8080포트로 서비스 중입니다</p>
    </body>
</html>"""

if __name__ == "__main__" :
    # flask 웹서버가 실행될때 연결할 포트 설정
    app.run(debug=True, port=8080)
    #기본 포트(5000) 대신 8080 포트로 실행하도록 설정한 예제입니다.