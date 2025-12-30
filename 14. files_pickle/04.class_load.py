import pickle
class Student :
    # 클래스의 속성
    #name = ''
    def __init__(self, name, age):
        # 인스턴스의 속성
        self.name = name
        self.age  = age
        self.scores = {}
    def setScore(self, subject, score) :
        self.scores[subject] = score
    def getScore(self, subject) :
        if subject in self.scores.keys() :
            return self.scores[subject]
        else :
            return None

with open( 'obj_list.pickle', 'rb') as file :
    result = pickle.load(file)
print(type(result))
for student in result :
    print(f'{student.name}')

print(f'{result[0].name}의 국어점수 : {result[0].getScore("국어")}')
print(f'{result[0].name}의 수학점수 : {result[0].getScore("수학")}')
print(f'{result[1].name}의 영어점수 : {result[1].getScore("영어")}')
print(f'{result[1].name}의 과학점수 : {result[1].getScore("과학")}')