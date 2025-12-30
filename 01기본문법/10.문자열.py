#문자열 : 문자들이 순서대로 연결된 원소가 여러개인 객체
#      :  문자들이 순서대로 연결된 데이터 구조

#인덱스 : 순서가 있는 데이터에서 위치를 가리키는 번호   ex)책의 페이지 번호나 좌석 번호
#ex) abcd
# 문자	       a	b	c	d
#인덱스 번호	0	 1	 2	 3
#                                즉, "a"는 0번 인덱스, "d"는 3번 인덱스입니다.
#사용 예시      string[0], list[-1], tuple[2]

#        01234567890123456789012345 : 26개문자 
string = "abcdefgkijklmnopqrstuvwxyz" #25개
print(string[0])               #a
print(string[16])              #q
print(string[25])              #z
# 원소의 개수 : len(객체이름)
print(len(string))
# 0 1 2 3 4 5 ... 23 24 25       :  인덱스 번호
#25 24 23 22 24 . . . -3 -2 -1   :  음수 인덱스
print(string[-1])
#인덱스 범위 사용하기 : 슬라이싱 : 문자열의 일부분을 잘라내는 것입니다.
#      ex)string[start:end]
#           start부터 end 바로 직전까지 잘라냅니다. 0~n-1
#[시작인덱스 : 잘라낼 시작인덱스]
print(string[0:4])    #abcd
print(string[:4])     #abcd(처음부터)
print(string[0:15])   #abcdefgkijklmno
print(string[18:26])  #stuvwxyz(끝까지)
print(string[18:])    #끝까지
print(string[:])      #처음부터 끝까지
#슬라이싱: 원본은 유지하면서 새로운 객체생성 :
#        문자열은 불변객체이기 때문에, 슬라이싱을 해도 원본이 변경되지 않고
#        새로운 문자열이 생성
#[:] 전체 : 객체를 생성하지않음 / 문자열은 불변객체
newString = string[:]
print(newString == string)
print(newString is string)
# string을 슬라이싱해서 xyz를 출력하세요
print(string[-3:])
#2025-09-10(10)(11)17:23:12(18)
#           0123456789013245678
timeData = "2025-09-10 17:23:12"
date = timeData[:10]
time = timeData[-8:]
print(f"오늘 날짜는 {date}입니다")
print(f"현재 시간은 {time}입니다")
string="    hello,ezen!!!    "
# 앞 뒤, 공백 제거하기 : strip()
print(string.strip())           #공백제거 ,앞뒤공백만 제거 , 중간공백은 제거x
print(string)                   # 원본은 유지됨 


#                               핵심 요약

#기능	문법	설명
#길이 확인	len(string)	문자열의 총 길이
#인덱스 접근	string[0]	특정 위치의 문자
#음수 인덱스	string[-1]	뒤에서부터 접근
#슬라이싱	string[start:end]	부분 문자열 추출
#불변성 확인	is(주소), ==(값) 비교	같은 객체인지 확인
#공백 제거	string.strip()	앞뒤 공백만 제거