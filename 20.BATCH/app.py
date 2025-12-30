from datetime import datetime
import logging

# 현재 시간
now = datetime.now()
now = now.strftime('%Y-%m-%d %H:%M:%S')
with open('file_log.txt', 'a', encoding='utf-8') as f :
    f.write(f'실행시간 : {now}\n')

# logging을 이용한 기록
logging.basicConfig( filename='log.txt',  level=logging.INFO, encoding='utf-8', format='%(asctime)s : %(levelname)s - %(message)s' )
logging.info('이것은 정보 메세지입니다')
