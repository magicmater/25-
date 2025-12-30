#  이 코드는 datetime을 이용해 현재 시간을 문자열로 만들어 
#  file_log.txt에 실행 시간을 기록하고, 
#  동시에 logging 모듈을 지정한 설정(파일명·레벨·인코딩·형식)에 맞춰
#  초기화하여 log.txt 파일에 INFO 레벨의 메시지를 자동으로 기록하는,
#  파일 기반 로그 기록 기능을 구현한 예시입니다.


from datetime import datetime
#datetime모듈에서 datetime클래스를 가져와 날짜시간관련 기능을 사용할 준비함
import logging
#로그를 기록하기 위한 logging(기본 로그 기록 시스템) 모듈을 불러온다

# 현재 시간
now = datetime.now()
# date time.now() : 현재 컴퓨터 시스템의 날짜와 시간을 가져오는 함수.
#지금 시각을 now 변수에 저장한다

now = now.strftime('%Y-%m-%d %H:%M:%S')
#strftime(): datetime객체를 사람이 읽을수있는 문자열 형태로 변환하는 기능
#현재 시간을 ‘년도-월-일 시:분:초’ 문자열로 바꾼다

with open('file_log.txt', 'a', encoding='utf-8') as f :
#with open(..., 'a') :
# : 파일을 “추가 모드(a)”로 열어서 기존 내용 뒤에 새로운 내용을 붙이기.
# with는 “파일을 열고, 블록이 끝나면 자동으로 닫아줘” 라는 문법
#'a' → append(추가) 모드 :파일이 없으면 새로 만들고 있으면
#                        기존 내용은 유지하고 맨 아래에 내용만 덧붙인다
#as f는 이 열린 파일 객체를 f라는 변수 이름으로 쓰겠다

#file_log.txt 파일을 추가 모드로 열고 f라는 이름으로 사용한다

    f.write(f'실행시간 : {now}\n')
    #f.write(...) : 방금 만든 시간 문자열을 파일에 한 줄로 기록한다
    #실행시간 : 현재시간 을 파일 끝에 한 줄 추가로 쓴다.
    #👉 "프로그램이 실행된 시각을 log 파일에 한 줄 추가로 남기는 것

# logging을 이용한 기록
logging.basicConfig( filename='log.txt',  level=logging.INFO, encoding='utf-8', format='%(asctime)s : %(levelname)s - %(message)s' )
#logging.basicConfig() :
# : 로그 기록 방식(파일명, 형식, 레벨 등)을 미리 설정하는 함수.
#logging 시스템을 설정하는 부분이다.
#기록할 파일은 log.txt
#기록 레벨은 INFO 이상
#문자 인코딩은 UTF-8
#로그 메시지 출력 형식은 “시간 : 레벨 - 메시지” 구조로 만든다.

#  logging을 log.txt 파일에 INFO 레벨 이상을, UTF-8로,
#  특정한 포맷에 맞춰 기록하도록 설정한다.”

logging.info('이것은 정보 메세지입니다')
#logging.info() :
#  : 설정된 방식대로 “정보(Info) 레벨” 로그 메시지를 파일로 기록하는 함수.
#INFO레벨로그를 기록하라는 명령이며 설정된 대로 log.txt 파일에 실제로 저장됨
#INFO 레벨 로그로 ‘이것은 정보 메시지입니다’를 파일에 기록한다.