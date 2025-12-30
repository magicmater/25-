age = 10
result = ""
if age <20 :
    result = "미성년"
else : 
    result = "성년"
print(result)
result = None
# result = (조건식) ? "참일때" : "거짓일떄"
# result = (age<20) ? "미성년" : "성년"
# result = "참일때" if 조건식 else "거짓일때"
result = "미성년" if age < 20 else "성년"
print(result) 
