import pandas as pd

# pandas 의 데이터 자료형 : dataframe
# 2차원 구조를 갖습니다
# 열 : 컬럼 컬러미읆 타입
# 행 : 데이터들 인덱스번호 / 인덱스(이름표)

# 데이터프레임은 1차원 구조인 시리즈의 집합

# Series 
# pandas의 1차원 자료 구조
# 인덱스-값 으로 구성
# 인덱스 != 인덱스번호
# 이름표

# 데이터 타입이 여러 종류인 경우 -> Object
#->데이터 타입이 섞여 있음 (str, int, bool)
# 따라서 pandas는 데이터 손실 방지를 위해 최상위 타입인 object로 통합합니다.
py_list = ['A', 'B',1,2,True]
pd_series = pd.Series(py_list)
print(pd_series)

# 데이터 전체가 같은 타입인 경우 -> 해당 타입
py_list = [1,2,3,4,5]
pd_series = pd.Series(py_list)
print(pd_series)

# 데이터 중 하나라도 다른 타입이 있는 경우 
# -> 데이터 유실이 일어나지 않는 방향으로 타입 변환
py_list = [1,2,3.14,4,5]
pd_series = pd.Series(py_list)
print(pd_series)

# 인덱스 저장하기
index_str = ["이름","나이","학생여부","주소"]
data_list = ['홍길동',30,True,"경기도"]
pd_series = pd.Series(index=index_str, data=data_list)
print(pd_series)
'''
이름     홍길동
나이      30
학생여부  True
주소     경기도
dtype   object
'''
dict_data = {
  '이름'      : '전우치',
  '나이'      : 20,
  '학생여부'   : False,
  '주소'      :'강원도'
}

# 딕셔너리를 시리즈로 변환
# key -> index , value -> value
pd_series = pd.Series(dict_data)
print(pd_series)

# 시리즈에서 인덱스로 데이터 가져오기
print(pd_series.loc['이름'])  #loc는 label-based indexer (라벨 기반 접근자)
print(pd_series.loc['나이'])        #인덱스 번호가 아니라 
print(pd_series.loc['학생여부'])     #인덱스 “이름(label)”으로 접근
print(pd_series.loc['주소'])
# 시리즈의 인덱스 목록
print(pd_series.index)
if '성별' in pd_series.index:
    print(pd_series.loc['성별'])
else : 
    print("성별은 시리즈의 인덱스에 없습니다")

# dict의 사용성을 제공하나요?
print(pd_series['이름'])
print(pd_series['나이'])
print(pd_series['학생여부'])
print(pd_series['주소'])

# 인덱스 번호로 값 가져오기
print('인덱스 번호로 값 가져오기')
print(pd_series.iloc[0])
print(pd_series.iloc[1])
print(pd_series.iloc[2])
print(pd_series.iloc[3])
#print(pd_series.iloc[4])  <-오류

# 시리즈의 데이터 개수
print("시리즈의 데이터 개수 : ", pd_series.size)
print("시리즈의 데이터 개수 : ", len(pd_series))
for i in range(pd_series.size) :
    print(pd_series.iloc[i])

# 시리즈를 for문으로 접근하면 어느게 원소로 나오나요?
# 값 value가 나옵니다
for value in pd_series : 
    print(value)

# 시리즈의 인덱스 목록을 for문으로 접근하면?
for index in pd_series.index:
    print("인덱스 : " , index)
    print("값 : " , pd_series.loc[index])

# 인덱스 번호로 인덱스와 값 찾기
for index_num in range(pd_series.size) :
    print("인덱스 번호 : ", index_num)   
    print('인덱스 : ', pd_series.index[index_num])
    # 인덱스 번호로
    print('값 : ', pd_series.iloc[index_num])
    # 인덱스로
    print('값 : ', pd_series.loc[pd_series.index[index_num]]) 

# 시리즈의 데이터 변경 / 추가 / 삭제는 dict의 사용성 따라갑니다
# 
# 데이터 변경
pd_series['나이'] = 50   # 있는 인덱스에 새 값을 할당
print(pd_series)

# 데이터 추가
pd_series['성별'] = '남성' # 없는 인덱스와 값으로 추가 가능
print(pd_series)

# 데이터 삭제
del(pd_series['주소'])     # 파이썬의 객체 삭제 함수 del()사용
print(pd_series)

# 시리즈의 원소 삭제 메소드
# 지정한 인덱스를 제거한 새로운 시리즈를 반환
result = pd_series.drop('학생여부')
print(pd_series)
print(result)

# 원본에 직접 반영하세요
pd_series.drop('학생여부', inplace=True) #inplace=True → 원본을 직접 수정
print(pd_series)