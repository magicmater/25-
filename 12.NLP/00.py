# koNLPy
# 한국어 형태소 분석기 라이브러리
# https://konlpy.org/ko/latest/

# 한글 형태소 분석기
# Hannanum  : KAIST
# Kkma      : SNU
# Komoran   : SHINEWARE
# Mecab     : 은전한닢 프로젝트
# Okt       : 오픈소스 한국어 처리기 (트위터 한국어 처리기 Fork)

# JAVA와 python을 연결하는 라이브러리
# conda install -c conda-forge jpype1
# pip install konlpy

# 형태소
# 의미를 지니는 말의 최소 단위

# 형태소 분석
# 문장을 구성하는 형태소를 식별하고, 그 기능을 파악하는 자연어 처리의 핵심 기초 기술
# '나는 밥을 먹었다.'
# 나/대명사 + 는/조사 + 밥/명사 + 을/조사 + 먹/동사어근 + 었/선어말어미 + 다/어말어미 + ./마침표
# 각 어절을 형태소 단위로 나누고 품사를 분석

# 형태소 분석은 다양한 자연어 처리 응용 분야에서 핵심적인 '전처리 과정'으로 활용됩니다

# 키워드 검색
# '달리다' -> '달리고', '달리니'
# 동일 어근 단어, 단순 문자열 비교로는 검색되지 못함
# 텍스트 감성 분석, 주제 분류, 챗봇의 의도 파악, 맞춤법 검사기 등 문장의 기본 의미 단위를 파악해야 하는 모든 분야에서 활용

# 이몽룡이 사랑하는 춘향이
# 이몽룡/고유명사
# 이/주격 조사
# 사랑하/동사 어간
# 는/관형사형 전성 어미
# 춘향/고유명사
# 이/주격 조사 | 이/접미사

# 이몽룡을 사랑하는 춘향이
# 이몽룡/고유명사
# 을/목적격 조사
# 사랑하/동사어간
# 는/관형사형 전성 어미
# 춘향/고유명사
# 이/주격 조사 | 이/접미사

# 의미 분석

# https://docs.google.com/spreadsheets/d/1OGAjUvalBuX-oZvZ_-9tEfYD2gQe7hTGsgUpiiBSXI8/edit?gid=0#gid=0

text_list = [ '이몽룡이 사랑하는 춘향이', '이몽룡을 사랑하는 춘향이' ]
from konlpy.tag import Okt
from konlpy.tag import Hannanum
from konlpy.tag import Komoran
from konlpy.tag import Kkma

okt = Okt()
han = Hannanum()
kmrn = Komoran()
kkma = Kkma()

tags = {
    'Okt'      : okt,
    'Hannanum' : han,
    'Komoran'  : kmrn,
    'Kkma'     : kkma
}

for tag in tags :
    print('-'*20)
    for text in text_list :
        print(f'사용 형태소 분석기 : {tag}')
        result = tags[tag].pos(text)
        print(result)

text = '아버지가 방에 들어가신다'
# 명사만 추출
print(okt.nouns(text))
# 모든 품사를 추출
print(okt.morphs(text))
# (단어, 품사정보)
print(okt.pos(text))

# 다른 형태소 분석기의 결과도 출력해보세요

'''
print("Okt -----------------------")
for text in text_list :
    result = okt.pos(text)
    print(result)
print("Hannanum -----------------------")
for text in text_list :
    result = han.pos(text)
    print(result)
print("Komoran -----------------------")
for text in text_list :
    result = kmrn.pos(text)
    print(result)
print("Kkma -----------------------")
for text in text_list :
    result = kkma.pos(text)
    print(result)
'''