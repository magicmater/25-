# conda create -n flask python=3.9 -y
# conda activate flask
# pip install flask
# pip install python-dotenv
# pip install pymysql

from DBManager import DBManager
import os
from dotenv import load_dotenv
load_dotenv()
host = os.environ.get('host')
user = os.environ.get('user')
passwd = os.environ.get('passwd')
dbname = os.environ.get('dbname')

from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def root():
    return render_template('index.html')

@app.route('/ajax')
def ajax():
    return render_template('ajax.html')

@app.route('/js')
def ajax_js():
    return render_template('js.html')

@app.route('/json')
def ajax_json():
    return render_template('json.html')

import json
from flask import Response
@app.route('/datas/json')
def json_data():
    data = { 'idx' : 1, 'name' : '홍길동', 'age' : 30 }
    json_data = json.dumps(data, ensure_ascii=False)
    return Response(
        # 전송할 문자열
        json_data,
        # 응답할때에 응답 헤더에 포함시킬 정보
        # '문자열이 json 구조이며 utf-8로 인코딩 되어있음'
        content_type='application/json; charset=utf-8'
    )

# api
@app.route('/data')
def api_str():
    param_data = request.args.get("num")
    if param_data :
        print("전달 받은 데이터 : ", param_data)
        return "data : " + param_data 
    else :
        return '올바르지 않은 접근입니다'

# id 중복을 체크하는 api
@app.route('/checkID')
def api_checkid():
    # uID를 파라메타로 전달 받아서
    param_data = request.args.get("uid")
    # 4글자가 안되거나 영문이 아니거나
    # DBMS 연결이 안되거나 등등
    # -> 'ERROR'
    if not param_data :
        return 'ERROR'
    uid = param_data.strip()
    if len(uid) < 4 :
        return 'ERROR'
    # 유효한 정보라면 DBMS에 조회 시도
    dbm = DBManager()
    sql = '''select count(*) as count
        from userlist where uID = %s'''
    dbm.DBOpen(host, user, passwd, dbname)
    if dbm.OpenSQL(sql,(uid,)) :
        result = dbm.getData(0)
        if result.get('count') == 0 : # 0 -> 사용 가능 id
            return_msg = 'OK'
        else :          # 1 -> 중복된 id -> 'duplicate'
            return_msg = 'duplicate'
    else :
        return_msg = 'ERROR'
    dbm.CloseSQL()
    dbm.DBClose()
    return return_msg

@app.route('/join')
def user_join():
    return render_template('join.html')

if __name__ == '__main__':
    app.run(debug=True)