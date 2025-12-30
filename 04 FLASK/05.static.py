from flask import Flask
from flask import render_template
app = Flask(__name__)

@app.route('/')              #'/' 라우트 – 정적 요소 사용하기
def hello_flask():
    # html 문서에 정적 요소를 넣고 싶을때에
    # 정적 요소(이미지,CSS,JS등등)사용하기
    html = render_template('index_static.html')
    return html

@app.route('/view')          #/view' 라우트 – 동적 데이터 전달
def showItem():
    return render_template(
        "item.html",
        name = "홍길동",
        age = 30,
        addr = "경기도"
    )


if __name__ == "__main__" :
    app.run(debug=True)

#정적 파일은 요청할 때마다 '그대로' 보내는 파일(CSS/이미지/폰트 등)
#(static files)
#    모든 사용자에게 같은 내용(스타일/스크립트/이미지). 빠르고 캐시 유리.
#           =>  그대로 보내는 파일” (CSS/JS/이미지


#동적데이터전달은 요청 시점의 값(DB/사용자/시간 등)을 템플릿이나 API로 넘겨
#(dynamic data)  화면을 ‘그때그때’ 구성하는 것
    #사용자/시간/DB 상태에 따라 달라지는 내용. 
    # 예) 로그인 사용자 이름, 재고 수량, 현재 시각, 검색 결과.
#           =>   요청마다 달라지는 값”을 템플릿(Jinja)로 치환하거나
#                JSON API로 보내서 화면을 갱신