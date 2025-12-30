import numpy
# 1차원 배열 [ 1, 2, 3 , 4, ... , 8, 9, 10]
arry = [1, 2, 3, 4, 5]
print(arry)
''' 2차원 배열 프로그래밍 자료형 : [ [배열], [배열] ]
               수학의 2차원 배열 : [ [1, 2, 4, 5],
                                     [6, 7, 8, 9] ] '''
arry = [ [1, 2, 4, 5], [6, 7, 8, 9] ]
print(arry) # 1줄로 출력됨 : 1차원 배열을 원소로 갖는 1차원 배열임
# 배열의 연산
print( [1, 2, 3, 4, 5] + [6, 7, 8, 9, 10] ) #  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# 수학에서 두 배열간의 합연산
listA = [1, 2, 3, 4, 5 ]
listB = [6, 7, 8, 9, 10]
result = []
for i in range(5) :
    result.append(listA[i] + listB[i])
print(result)

# numpy를 이용해서, 프로그래밍 언어의 자료형인 배열을 수학의 배열로 변환
# [1, 2, 3, 4, 5 ]
dataA = numpy.array(listA)
print(dataA) # [ 1 2 3 4 5 ]

# [6, 7, 8, 9, 10]
dataB = numpy.array(listB)
print(dataB) # [6 7 8 9 10 ]

'''[ [1, 2, 4, 5],
     [6, 7, 8, 9] ] '''
datas = numpy.array(arry)
print(datas) 

# [1, 2, 3, 4, 5 ] + [6, 7, 8, 9, 10]
result = dataA+dataB
print(result)