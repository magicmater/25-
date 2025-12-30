from flask import Flask
# html 문서를 바탕으로 응답에 활용 모듈
from flask import render_template
app = Flask(__name__)

@app.route('/')
def index():
    # templates 폴더의 html문서를 가져옴
    return render_template('index.html')

if __name__ == '__main__' :
    app.run(debug=True, port=8080)