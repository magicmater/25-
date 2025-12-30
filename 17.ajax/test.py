from DBManager import DBManager
import os
from dotenv import load_dotenv
load_dotenv()
host = os.environ.get('host')
user = os.environ.get('user')
passwd = os.environ.get('passwd')
dbname = os.environ.get('dbname')

dbm = DBManager()
sql = '''select count(*) as count
    from userlist
    where uID = %s'''
dbm.DBOpen(host, user, passwd, dbname)
uid = 'ezent'
if dbm.OpenSQL(sql,(uid,)) :
    result = dbm.getData(0)
    # 0 : 조회결과가 없음 -> 해당 아이디 없음
    # 1 : 조회결과 있음 -> 아이디 중복
    print(result.get('count'))
    if result.get('count') == 0 :
        print('아이디를 사용할 수 있습니다')
    else :
        print('중복된 아이디입니다')
dbm.CloseSQL()
dbm.DBClose()