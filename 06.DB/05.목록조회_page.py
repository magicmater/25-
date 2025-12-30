import pymysql, pymysql.cursors
con = pymysql.connect( host = 'localhost', user = 'root', password = 'ezen', db = 'boardEX', charset = 'utf8', cursorclass = pymysql.cursors.DictCursor)
cursor = con.cursor()
# 게시글 목록 조회 / 조건 : 페이지당 10개 게시글 조회, 1페이지
perPage = 10
pageNum = 1
# limit 오프셋, 개수   
##오프셋 : SQL의 LIMIT 절에서 “어디서부터 데이터를 가져올지”를 정하는 시작 위치(시점)를 의미
#        한마디로건너뛰는 행(row) 개수
# 1페이지 조회 / # limit 0 ,10     -> (1-1)*10, 10
# 2페이지 조회 / # limit 10 ,10    -> (2-1)*10, 10
# 3페이지 조회 / # limit 20 ,10    -> (3-1)*10, 10
# n페이지 조회 / # limit (n-1)*10 , 10
# 수식과 변수 활용 -> limit ((pageNum - 1) * perPage), perPage
sql = '''
select bIDX, bTitle, bType, wDate, hits,
    ( select uName
         from UserList where uIDX = board.uIDX ) as uName,
    ( select count(*)
         from Replys where bIDX = board.bIDX ) as reply_count
from board 
order by bIDX desc 
limit '''
offset = ((pageNum - 1) * perPage)
sql += str(offset) + ', ' + str(perPage) + ' '
print("SQL :", sql)

# 게시글 총 개수를 요청
sql = 'select count(*) as count from board'
# result에 담기는 숫자 1
result = cursor.execute(sql)
data = cursor.fetchone()        # cursor에서 데이터 가져옴
print('게시글 총 개수 : ', data['count'])

# 자유게시판의 글 개수
# sql ='select * from board where bType ='fb'
# sql ='select * from board where bType ='fb' and flag = true
sql = 'select * from board'
# result에 담기는 숫자 -> 게시글 수
result = cursor.execute(sql)
print('게시글 총 개수 : ', result)

# 총 페이지 번호 계산하기
MAXPAGENUM = (result-1)//perPage + 1
print(f"게시글 수는 {result}개 / 총 페이지수 {MAXPAGENUM}")
pageNum = input('페이지번호를 입력하세요')
pageNum = int(pageNum)
if ( 0 < pageNum <= MAXPAGENUM) :
    print(f"선택한 페이지 번호는 {pageNum}입니다")
else :
    print("페이지 번호가 올바르지 않습니다")
    exit()

# 선택된 페이지의 게시글 목록을 조회하는 SQL문 완성하기
offset = ((pageNum - 1) * perPage)
sql = f'''
select bIDX, bTitle, bType, wDate, hits,
    ( select uName
         from UserList where uIDX = board.uIDX ) as uName,
    ( select count(*)
         from Replys where bIDX = board.bIDX ) as reply_count
from board 
order by bIDX desc 
limit {offset}, {perPage}'''
print("SQL :", sql)
# exit()
result = cursor.execute(sql)
if result > 0 :
    datas = cursor.fetchall()
con.close()

if datas :
    for data in datas :
        print("="*30)
        print("관리 번호 : ",data['bIDX'])
        print("제목 : ",data['bTitle'])
        print("게시판 종류 : ",data['bType'])
        print("작성 일자 : ",data['wDate'])
        print("작성자 이름 : ",data['uName'])
        print("조회수 : ",data['hits'])
        print("댓글 개수 : ",data['reply_count'])