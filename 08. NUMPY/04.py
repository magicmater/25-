import numpy as np
# 배열의 연산
'''     A : [  1  2  3  4 ]
        B : [  5  6  7  8 ]
    A + B : [  6  8 10 12 ] '''
array_a = [ 1, 2, 3, 4 ]
array_b = [ 5, 6, 7, 8 ]
print( array_a + array_b)
result = []
if len(array_b) != len(array_a) :
    print("연산할 수 없습니다")
else :
    for index in range(len(array_a)) :
        result.append(array_a[index] + array_b[index])
print(result)

# 넘파이 변환
np_a = np.array(array_a)
np_b = np.array(array_b)

print("합연산",'-'*20)
np_result = np_a + np_b
print(np_result)

print("차연산",'-'*20)
np_result = np_a - np_b
print(np_result)

print("곱연산",'-'*20)
np_result = np_a * np_b
print(np_result)

print("나누기",'-'*20)
np_result = np_a / np_b
print(np_result)

print("나누기",'-'*20)
np_result = np_b / np_a
print(np_result)

print("나눈 몫",'-'*20)
np_result = np_a // np_b
print(np_result)

print("나눈 몫",'-'*20)
np_result = np_b // np_a
print(np_result)

print("나눈 나머지",'-'*20)
np_result = np_a % np_b
print(np_result)

print("나눈 나머지",'-'*20)
np_result = np_b % np_a
print(np_result)

# + - * / // % 에 대한 두 배열간의 연산 결과를 확인하세요

# 행렬(배열)과 숫자의 연산

'''     A : [ 1 2 3 4 ]
        + - * / 숫자
    A + 2 : [ 3 4 5 6 ] '''

print('-'*20,'\n',np_a)
np_result = np_a + 2
print(np_result)

np_result = np_a - 2
print(np_result)

np_result = np_a * 2
print(np_result)

np_result = np_a / 2
print(np_result)

np_result = np_a // 2
print(np_result)

np_result = np_a % 2
print(np_result)

# 행렬의 곱 : 벡터 곱
'''     2x3         3x2       ->      2x2
    [[ 1 2 3 ]  * [[ 1 2 ]          [[ 22 28 ]    
    [ 4 5 6 ]]     [ 3 4 ]           [ 49 64 ]]   
                   [ 5 6 ]]          
'''
# 2x3 3x2 -> 2x2
np_A = np.array([[1,2,3],[4,5,6]])
np_B = np.array([[1,2],[3,4],[5,6]])
np_result = np.dot(np_A,np_B)
print(np_result)

np_result = np.dot(np_B,np_A)
print(np_result)
