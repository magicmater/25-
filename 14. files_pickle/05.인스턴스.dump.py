import pickle
from Student import Student

hong = Student('홍길동', 30)
jeun = Student('전우치', 20)
hong.setScore('국어', 90)
hong.setScore('수학', 80)
jeun.setScore('영어', 70)
jeun.setScore('과학', 60)

students = [ hong, jeun ]
with open( 'obj_list_b.pickle', 'wb') as file :
    pickle.dump(students, file)