from flask import Flask
from flask import render_template
app = Flask(__name__)

@app.route("/")
def index() :
    return render_template(
        "index.html",
        title = "jinja2 문법 실습",
        content = r"{{ 변수이름 }}으로 데이터의 자리를 표시합니다"
    )

@app.route("/user/view/1")
def userInfo() : 
    return render_template(
        "userInfo.html",
        idx = "EZEN-001",
        userName = "홍길동",
        #userLevel = "user",
        userLevel = "admin",
        joinDate = "2024-09-15",
        isRetire = "False",
        retireDate = "2025-01-01",
    )         

listData = ["자바" , "자바스트립트", "파이썬", "HTML","CSS" ] 
@app.route("/list/lang")
def showLangList() :
    return render_template(
        "list_lang.html",
        data = listData
    ) 
           
@app.route("/user/view/2")
def userInfo_d() :
    userData ={ 
        'name' : '홍길동',
        'age'  : 30,
        'idx'  : "EZEN-001",
        'userLevel' : "admin",
        'joinDate' : "2024-09-15",
        'isRetire' : True,
        'retireDate' : "2025-01-01" 
    }
    return render_template(
        "userInfo_d.html",
        data= userData   
    )
if __name__ == "__main__" : 
    app.run(debug=True)
