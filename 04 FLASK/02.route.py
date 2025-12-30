from flask import Flask    # Flask 라이브러리에서 Flask 클래스 가져오기
app = Flask(__name__)      # Flask 객체(app) 생성
                           # app :Flask 객체를 저장할 변수 

                           #Flask는 내부적으로 __name__ 값을 통해
                           #        프로젝트의 위치(경로) 를 파악
                           # ->현재 이 파일을 기준으로 Flask 서버를 설정해라

# 라우트 route :"URL 경로와 파이썬 함수를 연결하는 역할"
#      사용자가 브라우저에서 특정 주소로 접근하면, Flask가 해당 주소를 확인하고 
#      등록된 함수를 실행합니다.
#      그 결과 함수의 return 값이 웹 브라우저에 HTTP 응답으로 전달됩니다.  

# @(데코레이터) 어노테이션으로 라우트 정보를 설정
              #함수를 Flask 라우터와 연결하는 역할
# 요청 주소와 응답 함수를 연결
@app.route('/')
def hello_flask(): #이 함수는 HTML 문서 전체를 문자열 형태로 반환
    return """<html>       
     <body>
        <p>플라스크 서버에서 반환한 문서입니다</p>
        <p>수정내용입니다</p>
    </body>
</html>"""

#""" ... """ 로 HTML 코드를 감싼 이유는 HTML이 여러 줄로 작성되기 때문

                  #이 라우트는 브라우저가http://localhost:5000/item/100로
@app.route('/item/100') # 요청을 보낼 때 실행됩니다.
def show_item():
    return "100번 게시글 조회 요청에 대한 응답"

@app.route('/list') #http://localhost:5000/list 로 요청될 때 동작
def show_list():
    return "리스트 요청에 대한 응답"

if __name__ == "__main__" :
    app.run(debug=True)

    #flask 서버를 실행하는 부분입니다.

#debug=True 옵션으로 실행하면,
#   1.코드 수정 시 자동으로 서버 재시작 (수정 내용 바로 반영)
#   2.에러 발생 시 상세 디버깅 정보 제공


                         #시각적 흐름도
#브라우저 요청
 #  │
 #  ▼
#http://localhost:5000/          → hello_flask() 실행 → HTML 반환
#      "플라스크 서버에서 반환한 문서입니다 / 수정내용입니다" (HTML 문서 표시)
#http://localhost:5000/item/100   → show_item() 실행 → 문자열 반환
#       "100번 게시글 조회 요청에 대한 응답"
#http://localhost:5000/list       → show_list() 실행 → 문자열 반환
#       "리스트 요청에 대한 응답"

#                            정리
#개념	                        설명
#라우트(route) 	    :  브라우저의 요청 주소와 함수를 연결하는 기능
#@app.route('/')   :  '/' 주소로 요청이 들어오면 아래 함수 실행
#return	           :  함수 실행 결과를 브라우저에 반환
#debug=True	       :  코드 변경 시 서버 자동 갱신 + 상세 에러 표시