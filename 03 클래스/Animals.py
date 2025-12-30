class Cat :
    def __init__(self):
        print("Cat 클래스의 생성자가 호출되었습니다")
        self.name = ""
        self.birth = "2025"
        self.type = ""
    def printInfo(self) :
        print(f"고양이 이름 : {self.name}")
        print(f"고양이 나이 : {2025 - int(self.birth)}세")
        print(f"고양이 품종 : {self.type}")

class Puppy :
    def __init__(self):
        print("Puppy 클래스의 생성자가 호출되었습니다")
        self.name = ""
        self.birth = "2025"
        self.type = ""
        self.idx = 0
    def printInfo(self) :
        print(f"강아지 이름 : {self.name}")
        print(f"강아지 나이 : {2025 - int(self.birth)}세")
        print(f"강아지 품종 : {self.type}")
        print(f"강아지 등록번호 : {self.idx}")