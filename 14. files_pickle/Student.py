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