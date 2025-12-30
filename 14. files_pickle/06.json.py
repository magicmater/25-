# json : JavaScript Object Notation
# https://www.json.org/json-ko.html

'''
<html>
    <head>
    </head>
    <body>
        <p> &lt; &gt; </p>
    </body>
</html>
<datas>
    <item>
        <idx>1</idx>
        <name>홍길동</name>
        <age>30</age>
    </item>
    <item>
        <idx>2</idx>
        <name>전우치</name>
        <age>20</age>
    </item>
</datas>
{
    'datas' : [
        {
            'idx' : 1 ,
            'name' : '홍길동',
            'age' : 30
        },
        {
            'idx' : 2 ,
            'name' : '전우치',
            'age' : 20
        }
    ]
}
'''

# JS의 객체 문법을 차용한 '데이터 구조 정의'로 개방형 표준 포멧
# JS 문법을 사용하지만, 언어 독립형 데이터 형식
# 실질적 저장, 전송 형태는 문자열

# *** JS는 json을 기본 문법에 편입하였음 *** 

# 장점
# HTML, XML 대비 용량이 작음
# CSV, TXT 대비 : 키와 값으로 정보를 구분 (파싱)

# 단점
# HTML, XML 대비 : 구조를 정의하고 검증하는 기능이 없음
# CSV, TXT 대비 : 같은 정보량일때 용량이 큼

import json
# 객체를 문자열로
# json.dumps(객체)
# 문자열을 객체로
# json.loads(문자열)
# 객체를 json 형식의 문자파일로
# json.dump(객체, fp)
# json 형식의 문자파일을 객체로
# json.load(fp)

data = {
    '이름' : '홍길동',
    '나이' : 30,
    '주소' : '경기도',
    '기혼여부' : False
}
print(data, type(data))
print('-'*20)
# dict를 json 문법의 문자열로
str_data = json.dumps(data)
print(str_data, type(str_data))
print('-'*20)
# json 구조의 문자열을 객체로
result = json.loads(str_data)
print(result, type(result))
print('-'*20)

# dict를 json 문법의 문자열로 (ASCII 인코딩 해제)
str_data = json.dumps(data, ensure_ascii=False)
print(str_data, type(str_data))
print('-'*20)
# json 구조의 문자열을 객체로
result = json.loads(str_data)
print(result, type(result))

# dict를 json 문법의 문자열로 (줄바꿈, 들여쓰기)
str_data = json.dumps(
    data,
    ensure_ascii=False,
    indent=4
)
print(str_data, type(str_data))
print('-'*20)
# json 구조의 문자열을 객체로
result = json.loads(str_data)
print(result, type(result))

datas = [
    { "이름" : "홍길동", "나이" : 30, "주소" : "경기도" , "기혼여부 " : True },
    { "이름" : "전우치", "나이" : 20, "주소" : "강원도" , "기혼여부 " : False }
]
# dict의 list를 json 문법의 문자열로
str_datas = json.dumps(
    datas, ensure_ascii=False, indent=4 )
print(str_datas, type(str_datas))
print('-'*20)
# json 구조의 문자열을 객체로
result = json.loads(str_datas)
print(result, type(result))
print(result[0], type(result[0]))

# dict를 파일에 json 문법의 문자열로 저장하기
# .json 확장자 사용
# .json 특별한 파일 포멧 X / text 파일
with open('data_json.json', 'w', encoding='utf-8') as file :
    json.dump(
        data,                   # 저장할 객체
        file,                   # 파일 객체
        ensure_ascii=False,     # ascii 인코딩 안함
        indent=4                # 들여쓰기 꾸밈
    )

# .json 파일에서 데이터 읽어오기
with open('data_json.json', 'r', encoding='utf-8') as file :
    data_from_file = json.load(file)

print('-'*20)
print(type(data_from_file),data_from_file)

# 데이터 확인하기
keys = ['이름','나이','주소']
for key in keys :
    value = data_from_file.get(key)
    print(f'{key} : {value}')

# dict의 list를 .json 파일로 저장하기
with open('datas_json.json', 'w', encoding='utf-8') as file :
    json.dump( datas, file, ensure_ascii=False, indent=4  )

# 파일에서 dict의 list 읽어오기
with open('datas_json.json', 'r', encoding='utf-8') as file :
    datas_from_file = json.load(file)

# 데이터 확인하기
print('-'*20)
for data in datas_from_file :
    for key in data.keys() :
        value = data.get(key)
        print(f'{key} : {value}')