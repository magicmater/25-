import numpy as np
# 3x4
py_list = [[1,2,3,4,],[5,6,7,8],[9,10,11,12]]
np_array = np.array(py_list)
print(np_array)

# 차원 
print(f"배열의 차원 수 : {np_array.ndim}")

tmp = np.array([1,2,3])
print(f"배열의 차원 수 : {tmp.ndim}")

#형태 nxm - > (n,m)
print(f"배열의 형태 수 : {np_array.shape}") # (3,4)
print(f"배열의 형태 수 : {tmp.shape}")  #(3,)

# 배열의 크기 -> 원소의 총 개수
print(f"배열의 원소 총 개수 : {np_array.size}")
print(f"배열의 원소 총 개수 : {tmp.size}")

tmp_list = [ 1,3.14,"1","A", True]
np_tmp = np.array(tmp_list) # 배열은 같은 데이터 타입의 집합
print(np_tmp)

# 배열의 데이터 타입 
print(f"배열의 데이터 타입 : {np_array.dtype}")  # 정수
print(f"배열의 데이터 타입 : {np_tmp.dtype}")       #유니코드 <U32

tmp_list = [1,2,3,4]
np_tmp = np.array(tmp_list, dtype=np.int8)

#배열의 데이터 타입의 크기
# int64 -> 8byte
print(f"배열의 데이터 단위크기 : {np_array.itemsize}")
# int8 -> 1byte
print(f"배열의 데이터 단위크기 : {np_tmp.itemsize}")

# 배열의 실제 데이터 크기
# 8byte * 12ro -> 96byte
print(f"배열의 총 데이터 크기 : {np_array.nbytes}")
# 1byte * 4개 -> 4byte
print(f"배열의 총 데이터 크기 : {np_tmp.nbytes}")