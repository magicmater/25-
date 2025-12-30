from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def index() :
    return render_template( "index.html" )


# x : 정수 / # op : 문자 / # y : 정수
@app.route("/cal")
def cal() :
    x = request.args.get('x')   # 'x'로 넘어온 파라메타값 가져오기
    op = request.args.get('op') # 'op'로 넘어온 파라메타값 가져오기
    y = request.args.get('y')   # 'y'로 넘어온 파라메타값 가져오기
    if x is None :  # x가 없으면
        x = 0       # 0으로 초기화
    if op is None : # op가 없으면
        op = "+"    # '+'으로 초기화
    if y is None :  # y가 없으면
        y = 0       # 0으로 초기화

    try :           # 정수로 변환 시도
        (x, y) = (int(x), int(y))
    except Exception as e :
        print("숫자가 아닙니다")
        x, y = 0, 0 # 0으로 초기화

    if op == "+" :
        result = x + y
    elif op == "-" :
        result = x - y
    elif op == "*" :
        result = x * y
    elif op == "/" :
        if y != 0 :
            result = x / y
        else :
            print("0으로 나눌 수 없습니다")
            result = ""
    else : # op가 +,-,*,/ 중 하나가 아님
        print("op가 올바르지 않습니다")
        result = ""
    data_dict = { 'numA' : x , 'op' : op, 'numB' : y, 'result': result}
    


    return render_template("cal.html", data = data_dict)
                                        
if __name__ == "__main__" :
    app.run(debug=True)