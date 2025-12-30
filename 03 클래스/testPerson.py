import Person as p

# Person.py 라이브러리 내부의 Person class의 생성자 호출
im = p.Person()
im.setName("임꺽정")
print(f"{im.getName()}의 일련번호는 {im.idx}입니다")

# Person.py 라이브러리 내부의 Student class의 생성자 호출
lee = p.Student()
lee.setName("이몽룡")
print(f"{lee.getName()}({lee.idx})의 학생번호는 {lee.getSidx()}")
