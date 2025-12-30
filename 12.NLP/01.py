import requests
from bs4 import BeautifulSoup
url = 'https://n.news.naver.com/mnews/article/001/0015731504'
agent_head = { 'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36' }
response = requests.get(url=url, headers=agent_head)
html = response.text
soup = BeautifulSoup(html, 'lxml')
article = soup.select_one("#newsct_article")
''' <div id="newsct_article" class="newsct_article _article_body"> '''
text_content = article.get_text(separator='\n',strip=True)
paragraphs = text_content.split('\n')
result_list = []
for paragraph in paragraphs :
    if paragraph.strip() :
        result_list.append(paragraph)
all_sentences = []
for paragraph in result_list :
    if '다. ' in paragraph :
        tmp = paragraph.split('다. ')
        result = []
        for item in tmp[:-1] :
            result.append(item+'다.')
        result.append(tmp[-1])
        for item in result :
            all_sentences.append(item)
    else :
        if isinstance(paragraph, list) :
            for item in paragraph :
                all_sentences.append(item)
        else :
            all_sentences.append(paragraph)
print('-'*30)
print('기사를 문장단위로 나눈 결과')
for sentence in all_sentences :
    print('-'*30)
    print(sentence)

# 해당 기사의 핵심 단어가 무엇인가요?
# 가장 많이 언급된 단어
# 형태소 분석기 -> 명사 추출
from konlpy.tag import Okt
from konlpy.tag import Hannanum
from konlpy.tag import Kkma
from konlpy.tag import Komoran
okt   = Okt()
hannm = Hannanum()
kkma  = Kkma()
kmrn  = Komoran()

nouns_list_okt = []
for sentence in all_sentences :
    for noun in okt.nouns(sentence) :
        nouns_list_okt.append(noun)

nouns_list_hannm = []
for sentence in all_sentences :
    for noun in hannm.nouns(sentence) :
        nouns_list_hannm.append(noun)

nouns_list_kkma = []
for sentence in all_sentences :
    for noun in kkma.nouns(sentence) :
        nouns_list_kkma.append(noun)

nouns_list_kmrn = []
for sentence in all_sentences :
    for noun in kmrn.nouns(sentence) :
        nouns_list_kmrn.append(noun)

nouns_list = {
    'okt'   : nouns_list_okt,
    'hannm' : nouns_list_hannm,
    'kkma'  : nouns_list_kkma,
    'kmrn'  : nouns_list_kmrn
}

counting_dict = {}
# 단어 : 키
# 등장횟수 : 값
# 없는 키 -> 추가
# 키에 단어가 있는가? if 키 in dict
# counting_dict[키] = 값

# 명사 리스트에서 명사를 꺼내서
for noun in nouns_list_okt :
    # 명사가 dict의 키중에 있으면
    if noun in counting_dict :
        # 값을 1증가
        counting_dict[noun] += 1
    else :
        # 없으면 키와 값을 추가
        counting_dict[noun] = 1
print('명사의 개수 : ', len(counting_dict.keys()))

for key in nouns_list :
    counting_dict = {}
    for noun in nouns_list[key] :
        if noun in counting_dict :
            counting_dict[noun] += 1
        else :
            counting_dict[noun] = 1
    print('-'*30)
    print(key)
    print('명사의 개수 : ')
    print(len(counting_dict.keys()))

# counting_dict
# 가장 많이 나온 단어들 10위
# dict -> 순서가 없음 -> 정렬 됩니까???

import pandas as pd
words = []
counts = []
for key in counting_dict :
    words.append(key)
    counts.append(counting_dict[key])

df = pd.DataFrame([words, counts])
print(df)