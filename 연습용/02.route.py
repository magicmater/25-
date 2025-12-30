from flask import Flask
app = Flask(__name__)
@app.route('/')
def hello_flask():
    return """<html>
    <body>
        <p>플라스크 서버에서 반환한 문서입니다</p>
        <p>수정 내용입니다 </p>
    </body>
</html>"""        
@app.route('/item/100')
def show_item():
    return "100번 게시글 조회 요청에 대한 응답"
@app.route('/list')
def show_list():
    return "리스트 요청에 대한 응답"

if __name__ == "__main__" :
    app.run(debug=True)