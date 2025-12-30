import numpy as np

# 배열은 같은 타입인 변수들의 집합
''' 
    남학생수,   여학생수
1    100        200
2     11        12.
...
50  1,123       12.0
...
100   123       231         '''

# 남학생 인원수의 배열 -> 문자열 unicode
# 여학생 인원수의 배열 -> 실수  

# numpy 배열의 데이터 타입 지정, 변환

int_array = np.array([1,2,3,4,5], dtype=np.int64)
print(int_array)
print(int_array.dtype)

# 변환-----------------

# 정수에서 실수로
float_array = int_array.astype(np.float64)
print(float_array)
print(float_array.dtype)

# 실수에서 정수로 타입 변환시, 소수점 데이터 유실
np_array = np.array([1.2,2.3,3.4,5.6],dtype=np.float64)
int_array = np_array.astype(np.int64)
print(int_array)                 #[1 2 3 5]
print(int_array.dtype)

# 문자열 배열에서 숫자로 변환
np_array = np.array(['1','2','3','4','5'])
print(np_array)
print(np_array.dtype)
int_array = np_array.astype(np.int64)
print(int_array)    
print(int_array.dtype)

# 바로 정수로변환
np_array = np.array(['1','2','3','4','5'],dtype=np.int64)
print(np_array)
print(np_array.dtype)

# 문자열 배열에서 숫자로 변환
np_array = np.array(['1.2','2.3','3.4','4.5','5.6'])
print(np_array)
print(np_array.dtype)
int_array = np_array.astype(np.float64)
print(int_array)    
print(int_array.dtype)

# 바로 실수로 변환
np_array = np.array(['1.2','2.3','3.4','4.5','5.6'],dtype=np.float64)
print(np_array)
print(np_array.dtype)

# 데이터 중에 특수한 경우 -> 자릿수, 단위, 화폐 등등
# $100, 1,200 

# pandas에서는 자리수 처리 기능이 있습니다
# numpy에는 없습니다
py_list = ['123','345','7,890']
# 모든 원소를 순회하며 자릿수 제거
py_result = []
for item in py_list :
    if ',' in item :
        item = item.replace(',','')
    py_result.append(item)
print(py_result)    
# 자릿수 제거 처리된 리스트를 변환
np_array = np.array(py_result, dtype=np.int64)
print(np_array)
# 파이썬의 컴프리헨션 문법
# Comprehension: 이해, 포용,압축,포함
#[<표현식> for <변수> in <리스트> if <조건식>]

result = [ item.replace(',','') for item in py_list ]
print(result)

datas = [1,2,3,4,5]
# datas의 원소를 꺼내서 3을 곱한 결과들의 리스트
result = [ item*3 for itme in datas]
print(result) # 3,6,9,12,15
# datas에서 원소가 2의 배수이면 꺼내서 새리스트로 만드세요
result = []
for item in datas :
    if item %2 ==0 :
        result.append(item)        
print(py_result)        
# result = [item for item in datas 꺼낼 조건]
result = [item for item in datas if item % 2 ==0]
print(result)
# datas에서 원소를 item 으로 꺼내 새로운 배열의 원소
# item의 값이 짝수면 *3을 해주세요
# result = [item for item in datas]
# 3항 연산자 참일떄 남길값 item if 조건 else 거짓일때 남길 값
# result = [ (item * 3 if item % 2 ==0 else item ) for item in datas]
result = [ item *3 if item %2 ==0 else item for item in datas]
print(result)