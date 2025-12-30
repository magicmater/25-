import numpy as np
import time

size = 100_000_000
py_list = list(range(size))
print(type(py_list))
print(len(py_list))
print(py_list[0:100])

# 리스트의 원소를 꺼내, 곱연산, 결과를 새로운 리스트에 넣기
py_result = []
print("작업을 시작합니다")
start_time = time.time()
for item in py_list :
    py_result.append(item*13)
end_time = time.time()
print("작업을 종료합니다")
py_time = end_time - start_time
print(f"파이썬 리스트 계산 소요시간 : {py_time:.9f}초")

# 넘파이를 이용한 배열의 곱연산
np_array = np.arange(size)
print(np_array.size)
start_time = time.time()
np_result = np_array * 13
end_time = time.time()
np_time = end_time - start_time
print(f"넘파이 배열 계산 소요시간 : {np_time:.9f}초")

# 연산 결과를 출력하여, 연산 내용을 비교
print(py_result[:10])
print(np_result[:10])
print(py_result[-10:])
print(np_result[-10:])

# 리스트에서 원소를 꺼내서 연산한것과, 넘파이를 이용한 행렬 연산의 결과가 같음

# 메모리에서의 객체의 크기 : 저장용량
py_array = []
py_array = [1, 2, '1', "A", "ezen", True]

# 시스템에 접근하는 라이브러리
import sys
sum = sys.getsizeof(py_array)   # list 참조객체의 용량
for item in py_array :
    sum += sys.getsizeof(item)  # 각 원소의 용량
print(f"py_array 크기 : {sum}byte")

# 원소 개수가 1억개인 파이썬 리스트와 넘파이 배열의 비교
sum = sys.getsizeof(py_list)
for item in py_list :
    sum += sys.getsizeof(item)

print(f"py_list 크기 : {sum//(1024*1024)}mb")
print(f"넘파이 배열의 크기 : {np_array.nbytes//(1024*1024)}mb")