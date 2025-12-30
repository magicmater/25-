from flask import Flask
app = Flask(__name__)

# app.route(URL) : 내가 서비스하고자 하는 주소 지정
@app.route('/')
def index():
    return '''<html>
    <head>
        <meta charset="UTF-8">
        <title>flask앱의 메인페이지 입니다</title>
    </head>
    <body>
        <h2>메인페이지</h2>
        <p>문단영역입니다</p>
    </body>
</html>'''

@app.route('/list')
def list():
    return '게시글 목록이 표시되어야 합니다'

@app.route('/info')
def info():
    return '게시글 세부 항목이 표시되어야 합니다'

if __name__ == '__main__' :
    # 파일 내용 변경을 서버 종료 없이 반영
    # 서버 포트 설정
    app.run(debug=True, port=8080)