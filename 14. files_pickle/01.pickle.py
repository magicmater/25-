# pickle 
# https://docs.python.org/3/library/pickle.html

'''
이 pickle모듈은 Python 객체 구조를 직렬화하고 역직렬화하기 위한 바이너리 프로토콜을 구현합니다.
"피클링" 은 Python 객체 계층 구조를 바이트 스트림으로 변환하는 프로세스이고, "언피클링" 은 그 반대 작업으로, 바이너리 파일 이나 바이트 유사 객체 의 바이트 스트림을 객체 계층 구조로 다시 변환하는 작업입니다.
피클링(및 언피클링)은 "직렬화", "마샬링", 또는 "플래터닝" 이라고도 합니다.
그러나 혼동을 피하기 위해 여기서는 "피클링"과 "언피클링"이라는 용어를 사용합니다.
'''

# 파이썬의 객체를 저장하는 데이터 구조 및 라이브러리
import pickle
# pickle.dump(객체명,파일객체)
# pickle.load(파일객체)

str_data = '홍길동'
# pickle로 저장하기
with open('str.pickle', 'wb') as file :
    pickle.dump(str_data, file)
# text 문서로 저장하기
with open('str.txt', 'w') as file :
    file.write(str_data)

# 불러오기
with open('str.txt', 'r') as file :
    result = file.read()
    print(result)
with open('str.pickle', 'rb') as file :
    loaded_data = pickle.load(file)
    print(loaded_data, type(loaded_data))

# 리스트를 저장, 불러오기
data_list = [ '홍길동', 30, True, { '주소' : '경기도'} ]
with open('data_list.txt', 'w') as file :
    file.write(str(data_list))
with open('data_list.txt', 'r') as file :
    result = file.read()
    print(result, type(result))
# pickle로 저장 로드하기
with open('data_list.pickle', 'wb') as file :
    pickle.dump(data_list, file)
with open('data_list.pickle', 'rb') as file :
    loaded_data = pickle.load(file)
    print(loaded_data, type(loaded_data))
    print(loaded_data[3], type(loaded_data[3]))