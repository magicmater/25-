#이 코드는 logging 기본 설정을 통해 모든 로그를 log.txt 파일에 상세하게
#  기록하도록 해 두고, 다양한 등급의 메시지를 남긴 뒤, 반복문에서 발생한
#  예외들을 ERROR 레벨로 연속 기록하여 프로그램에서 발생한 모든 상황을
#  추적할 수 있게 만드는 로깅 실습 코드

# 기본 라이브러리 : 설치 필요 없음
import logging
#프로그램이 “지금 무슨 일이 일어났는지” 기록해 둔 흔적

# DEBUG     10  디버깅을 위한 상세한 정보 (개발 중 사용)
# INFO      20  일반적인 정보 메시지 (프로그램 실행 정보)
# WARNING   30  경고 메시지 (심각하지 않지만 주의 필요)
# ERROR     40  오류 메시지 (프로그램 실행에 문제 발생)
# CRITICAL  50  심각한 오류 (즉각적인 조치 필요)
logging.basicConfig(        # 로그 기록 설정하기
    #basicConfig() :로그를 어디에 저장할지, 어떤 형식으로 찍을지, 
    #                어떤 수준부터 기록할지를 정하는 초기설정
    filename='log.txt',     # 파일 이름(로그를 log.txt파일로 저장한다)
    level=logging.DEBUG,    # 모든 정보 기록
                        #DEBUG 이상 모든 로그(10~50)를 기록하겠다는 의미
    encoding='utf-8',       # TXT 파일 인코딩 설정
    format='%(asctime)s : %(levelname)s - %(message)s' )
  # format= 옵션은 로그 한 줄을 어떤 형태로 출력할지 결정하는 템플릿
  #로그 한 줄의 모양을 지정한다. → 시간, 레벨, 메시지를 순서대로 찍는다.
logging.debug('이것은 디버그 메세지입니다')
logging.info('이것은 정보 메세지입니다')
logging.warning('이것은 경고 메세지입니다')
logging.error("이것은 오류 메시지입니다.")
logging.critical("이것은 치명적인 오류 메시지입니다.")

for i in range(10) :
    try :
        z = 10/0
    except Exception as e :
        #print(e)
        logging.error(f'오류가 발생했습니다\n오류내용\n{e}')