class Person:
    idx = 1     # 클래스의 필드 멤버
    def __init__(self):
        self.idx = f"KOR-{Person.idx:04}"  # 인스턴스필드
        Person.idx += 1
    def setName(self,name) :
        if name != None and name.strip() != "" :
            self.name = name
        else :
            self.name = "아무개"
    def getName(self) :
        # 인스턴스에 존재하는 필드 중 이름이 'name'인 필드가 있으면
        if 'name' in dir(self) :
            if self.name != None and self.name.strip() != "" :
                return self.name
            else :
                return "이름 정보가 없습니다"
        else :
            return "해당 필드가 없습니다"

class Student (Person) :
    def __init__(self):
        super().__init__()
        print("Student 클래스의 생성자가 호출되었습니다")
        self.sidx = f"S-2025-{self.idx[-4:]:04}"
    def getSidx(self) :
        return self.sidx

if __name__ == "__main__" :
    hong = Person()
    print(hong.getName())
    hong.setName("홍길동")
    print(hong.name)
    print(hong.idx)
    jeon = Person()
    jeon.setName("전우치")
    print(jeon.idx)
    # Student 클래스의 인스턴스 생성
    sung = Student()
    sung.setName("성춘향")
    print(f"{sung.getName()}({sung.idx})의 학생번호는 {sung.getSidx()}")