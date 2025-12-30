# 08.rename_file.py

#파일명 변경하기

# 바꿀 원본 파일명
target_name = 'target.txt'

# 바꿀 파일명
new_name = 'newname.txt'

# 1. 원본 파일이 있는가?
# 2. 바꿀 파일명과 동일한 이름의 파일이 없는가?
import os
if os.path.exists(target_name) and not os.path.exists(new_name):
    try : 
        os.rename(target_name,new_name)
        print(f'{target_name} 파일명을 {new_name}으로 변경했습니다')
    except Exception as e :   
        print(f'파일명 변경중 오류가 발생했습니다')
        print(e)
else : 
    print(f'{target_name} 파일이 존재하지 않거나')   
    print(f'{new_name} 파일이 존재합니다')     
