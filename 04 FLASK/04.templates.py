from flask import Flask
from flask import render_template
#Flask가 HTML 파일을 불러와서 문자열로 변환한 뒤 브라우저로 반환하는 기능
#Flask에서 HTML 템플릿 파일을 불러올 때 사용하는 코드
#렌더링 : (화면에 보여줌)
#HTML 파일은 반드시 templates 라는 폴더 안에 있어야 합니다
app = Flask(__name__) 
#__name__은 현재 실행되는 파일의 이름을 Flask에게 알려주는 역할을 합니다.

@app.route('/')
def hello_flask():
    html = render_template('index.html')
    # templates폴더의 index.html파일을 렌더링해줘
    #HTML 파일을 찾아서 읽고, 웹 브라우저가 이해할 수 있도록 가공
    #render_templat가 렌더링한 내용을 서비스
    return html

@app.route('/view')
def viewItem():
    html = render_template('itemInfo.html')
    return html


if __name__ == "__main__" :
    app.run(debug=True)

#렌더링 : 컴퓨터 프로그램을 사용하여
#         정밀한 설명으로부터 이미지나 비디오를 생성하는 것
#       컴퓨터가 가지고 있는 데이터나 코드를 
#       화면에 보이는 형태로 변환해서 보여주는 과정
#
#주소랑 파일이랑 별개
#Flask에서 @app.route('/') 의 '/' 주소와
#render_template('index.html') 의 'index.html' 파일 이름은
#직접적인 연결이 아니라 Flask가 중간에서 매핑(mapping) 해줍니다.
#즉,
#'/' 주소 요청이 오면 → Flask가 자동으로 'index.html' 파일을 찾아서 응답.
#'index.html' 파일 이름이 주소와 같을 필요는 없습니다.

#예시:

#@app.route('/home')
#def test():
#    return render_template('index.html')
#위처럼 주소가 /home 이어도, 파일은 index.html을 불러올 수 있습니다.
#주소 이름과 HTML 파일 이름은 완전히 독립적입니다.


#흐 름
#[브라우저 요청] → http://127.0.0.1:5000/view
#        │
#        ▼
#[Flask 서버 app.py]
#- @app.route('/view') 확인
#- viewItem() 실행
#- render_template('itemInfo.html') 호출
#        │
#        ▼
#[templates 폴더]
#- itemInfo.html 파일 불러오기
#- HTML 내용을 문자열로 변환
#        │
#        ▼
#[Flask]
#- 변환된 HTML을 브라우저에 응답
#        │
#        ▼
#[브라우저]
#- HTML 해석 → 화면 표시
