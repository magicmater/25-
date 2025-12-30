# numpy 설치확인
import numpy as np
print(np.__version__)
#pip install 라이브러리이름 = 버젼
#cnoda install 라이브러리이름 = 버젼
#라이브러리 삭제하기
# pip uninstall 라이브러리 이름
# conda remove 라이브러리이름

'''
# 기존 설치 라이브러리를 삭제
pip uninstall numpy
# 버젼을 명시해서 특정 버젼의 라이브러리 설치
pip install numpy==1.26.0

# .py파일을 실행하여 설치된 라이브러리 버젼확인

# 라이브러리 삭제
pip uninstall 
# 버전을 명시하지 않으면 패키지저장소(pip나 conda등)에 등록된 최신 버젼으로 설치
pip install numpy
'''

# numpy 배열 생성하기

# 리스트에서 생성
py_list = [1, "1", "A" , "홍길동"]
np_array = np.array(py_list)
print(py_list)           #[1, '1', 'A', '홍길동']
print(np_array)          #['1' '1' 'A' '홍길동']
# 1 차원 배열 생성
# 자료형의 타입 확인
print(type(py_list))        # <class 'list'>
print(type(np_array))       # <class 'numpy.ndarray'>

# 2차원 배열 생성
py_list = [ [1,2,3,4,5], [6,7,8,9,10] ]
np_array = np.array(py_list)
print(py_list)
print(np_array)
print(type(py_list))
print(type(np_array))

# 3차원 배열 생성
#[ [1,2,3,4,5], [6,7,8,9,10]]
#[[11,12,13,14,15], [16,17,18,19,20] ]]
py_list = [ [1,2,3,4,5], [6,7,8,9,10] ,[11,12,13,14,15], [16,17,18,19,20] ]
np_array = np.array(py_list)
print(py_list)
print(np_array)

print('0으로 채워진 배열 생성')
np_array = np.zeros(10) # 0으로 채워진 원소가 10개인 배열
print(np_array)
# 0. <- 실수 타입
# 배열의 원소 타입 ??
print(np_array.dtype)
# numpy 배열은 실수 사용
# 정수 사용 명시 -> 원소의 타입 지정
np_array = np.zeros(10, dtype= np.int64)
print(np_array)  # [0,0....0 0]
print(np_array.dtype)

print('1으로 채워진 배열 생성')
np_array = np.ones(10) # 1으로 채워진 원소가 10개인 배열
print(np_array)
print(np_array.dtype)
np_array = np.ones(10, dtype= np.int64)
print(np_array)  
print(np_array.dtype)

# 2차원 배열을 생성하는 방법 : 차원을 튜플로 입력
'''     1열 2열 3열  4열 
1행    [ 1   2   3   4  ]
2행    [ 5   6   7   8  ]
2행 4열 ->2 x 4 행렬 '''
# ( 2,4)
np_array = np.ones((2,4), dtype= np.int64)
print(np_array)  
print(np_array.dtype)

np_array = np.ones((3,5), dtype= np.int64)
print(np_array)  
print(np_array.dtype)

# 3차 배열 생성하기
# ( 2, 2, 4)
np_array = np.zeros((2,2,4), dtype= np.int64)
print(np_array)  
print(np_array.dtype)

# 특정 값으로 채워진 배열 생성
np_array = np.full((10,),5) # 1행 10열 정수 5
print(np_array)  
print(np_array.dtype)

# 특정 값으로 채워진 배열 생성
np_array = np.full((2,4),5) # 2행 4열에 정수 5
print(np_array)  
print(np_array.dtype)

# 특정 값으로 채워진 배열 생성
np_array = np.full((10,),5.) # 2행 4열에 실수 5를 넣으세요
print(np_array)  
print(np_array.dtype)

# 균등 간격의 값을 채운 배열 생성
#for i in range(10) -> 0부터 10이전까지 1씩 증가
for i in range(1,11,2):
    print(i)

np_array = np.arange(10)
print(np_array)
# (시작값, 잘라낼값, 증감값)
np_array = np.arange(1,11,2)
print(np_array)

np_array = np.arange(10,0,-2)
print(np_array)

np_array = np.arange(-10,11,1)
print(np_array)