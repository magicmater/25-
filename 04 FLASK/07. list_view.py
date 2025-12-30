from flask import Flask, render_template, request
app = Flask(__name__)

contents = [
    {
        'idx' : 1,
        'title' : '자바 학습 공지',
        'author' : '홍길동',
        'content' : '자바는 이클립스를 이용해서 수업합니다',
        'wDate' : '2025-08-14'
    },
    {
        'idx' : 2,
        'title' : '파이썬 학습 공지',
        'author' : '전우치',
        'content' : '미니콘다로 환경 구성 예정입니다',
        'wDate' : '2025-09-01'
    },
    {
        'idx' : 3,
        'title' : 'flask 학습 공지',
        'author' : '임꺽정',
        'content' : '웹서버 개념 설명부터 시작합니다',
        'wDate' : '2025-09-02'
    },
    {
        'idx' : 4,
        'title' : 'java 과제 안내',
        'author' : '홍길동',
        'content' : '자바로 행맨 게임 구현후 코드 제출 해 주세요',
        'wDate' : '2025-09-04'
    },
    {
        'idx' : 6,
        'title' : '파이썬 시험 안내',
        'author' : '전우치',
        'content' : '파이썬 기초 테스트 일정은 추후 공지 하겠습니다',
        'wDate' : '2025-09-06'
    },
    {
        'idx' : 8,
        'title' : 'flask 수업 자료',
        'author' : '임꺽정',
        'content' : '위키독스에 점프 투 플라스크 서적이 있습니다',
        'wDate' : '2025-09-09'
    },
    {
        'idx' : 11,
        'title' : '자바스크립트 수업 안내',
        'author' : '이몽룡',
        'content' : '다음주는 자바스크립트 수업을 진행합니다',
        'wDate' : '2025-09-19'
    },
    {
        'idx' : 12,
        'title' : 'jquery 수업 안내',
        'author' : '이몽룡',
        'content' : 'jquery는 자바스크립트 수업 진행에 따라 조정하겠습니다',
        'wDate' : '2025-09-19'
    },
    {
        'idx' : 15,
        'title' : '15번 게시글',
        'author' : '아무개',
        'content' : '15번 게시글입니다',
        'wDate' : '2025-09-19'
    },
    {
        'idx' : 16,
        'title' : '16번 게시글',
        'author' : '아무개',
        'content' : '16번 게시글입니다',
        'wDate' : '2025-09-19'
    },
    {
        'idx' : 17,
        'title' : '17번 게시글',
        'author' : '아무개',
        'content' : '17번 게시글입니다',
        'wDate' : '2025-09-19'
    },
    {
        'idx' : 19,
        'title' : '19번 게시글',
        'author' : '아무개',
        'content' : '19번 게시글입니다',
        'wDate' : '2025-09-19'
    }

]

@app.route("/")
def index() :   # 목록 페이지
    # 게시글이 100개 -> 페이지당 게시글수 -> 현재 페이지 번호
    # 10개 -> 10개의 게시글 정보를 조회
    result = []
    for index in range(1,11) :  # 1,2,3,4,5,6,7,8,9,10
        result.append(contents[-index]) # -index : -1,-2,-3, ... -10
    return render_template( "list.html", datas = result )
    #return render_template( "list.html", datas = contents )

# /view?idx=1
# -> 브라우저에서 서버로 /view 주소에 1을 idx라는 이름으로 전달
@app.route("/view")
def view() :    # 세부항목 페이지
    # 요청에서, 파라메타로 넘어온 이름과 값 쌍중에
    # 이름이 'idx'인 값을 가져와 주세요
    idx = request.args.get('idx')
    if not idx :    # idx 이름으로 값이 넘어온게 없으면
        idx = 1     # 기본값 설정
    print(f"idx : {idx}")
    # idx의 값의 유효성 검사
    try :
        idx = int(idx)
    except Exception as e :
        print("숫자가 아닙니다", e)
        idx = 1
    if idx < 1 :
        print("게시글 번호가 잘못되었습니다")
        idx = 1
    # 1번 일련번호를 갖는 게시글의 정보를 추출
    target = idx
    result = None
    for item in contents :
        if item['idx'] == target :
            print(f"idx가 {target}인 게시글을 찾음")
            result = item
    print("조회된 게시글 정보\n",result)
    return render_template( "view.html", data = result )

if __name__ == "__main__" :
    app.run(debug=True)