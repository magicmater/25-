from datetime import datetime
import logging
now= datetime.now()
now= now.strftime('%Y-%m-%d %H:%M:%S')

with open('file_log.txt', 'a', encoding-'utf-8') as f :
    f.write(f'실행시간: {now}\n')
logging.basicConfig(filename='log.txt', level=logging.INFO,encoding='utf-8', format='%(asctime)s : %(levelname)s - %(message)s' )
logging.info(정보)

