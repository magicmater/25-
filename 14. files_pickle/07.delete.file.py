# 파일 삭제하기
# 07.delete_file.py

#파일을 삭제할때는 항상 주의해야합니다
# 작업을 되돌릴수 없습니다

import os

target_name = 'target.txt'

# 파일이 존재하는지 확인하기
print(os.path.exists(target_name))
print(os.path.exists('./file.txt'))
print(os.path.exists('./data/file.txt'))

if os.path.exists(target_name):
    try :
        os.remove(target_name)
        print(f'{target_name} 파일을 삭제했습니다')
    except Exception as e :
        print(f'파일 삭제 중 오류가 발생했습니다')
        print(e)
else : 
    print(f'{target_name} 파일이 존재하지 않습니다')    