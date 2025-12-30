import pickle
from Student import Student

with open( 'obj_list_b.pickle', 'rb') as file :
    result = pickle.load(file)
print(type(result))
for student in result :
    print(f'{student.name}')

print(f'{result[0].name}의 국어점수 : {result[0].getScore("국어")}')
print(f'{result[0].name}의 수학점수 : {result[0].getScore("수학")}')
print(f'{result[1].name}의 영어점수 : {result[1].getScore("영어")}')
print(f'{result[1].name}의 과학점수 : {result[1].getScore("과학")}')