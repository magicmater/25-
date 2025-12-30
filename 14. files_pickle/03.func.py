import pickle
# 함수를 선언하고, pickle로 저장 로드
def add(x,y):
    return x + y
# 함수 객체의 이름 add
# 함수 객체의 호출 add()
with open('func.pickle', 'wb') as file :
    pickle.dump(add, file)
with open('func.pickle', 'rb') as file :
    result = pickle.load(file)
    print(type(result))
    print(result(10,5))