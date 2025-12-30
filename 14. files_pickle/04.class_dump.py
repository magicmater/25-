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

hong = Student('홍길동', 30)
jeun = Student('전우치', 20)
hong.setScore('국어', 90)
hong.setScore('수학', 80)
jeun.setScore('영어', 70)
jeun.setScore('과학', 60)
'''
print(f'{hong.name}의 국어점수 : {hong.getScore("국어")}')
print(f'{hong.name}의 수학점수 : {hong.getScore("수학")}')
print(f'{jeun.name}의 영어점수 : {jeun.getScore("영어")}')
print(f'{jeun.name}의 과학점수 : {jeun.getScore("과학")}')
'''

students = [ hong, jeun ]
with open( 'obj_list.pickle', 'wb') as file :
    pickle.dump(students, file)