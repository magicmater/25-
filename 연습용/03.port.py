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

if __name__=="__main__" :
    app.run(debug=True,port=8080)

