# 형태소분석 -> 문장 단위
# 텍스트 데이터 -> 한덩이 문자열
# 문단으로 쪼개기
# 문단 -> 문장으로 쪼개기

# 기사 본문 분석
# 비문(문법에 맞지 않는 문장) 없음
# 정제되어있음 (비속어등 단어 / 맞춤법 / 띄어쓰기등)
# 문단은 다른 문단과 구분되어있음
# 문장은 다른 문장과 구두점으로 구분되어있음

# 글자들+어미단어+구두점(.?!)+빈칸
# '. ' , '? ' , '! '
# '다. '

import requests
from bs4 import BeautifulSoup
# pip install requests
# conda install bs4
url = 'https://n.news.naver.com/mnews/article/001/0015731504'
agent_head = { 'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36' }
response = requests.get(url=url, headers=agent_head)
html = response.text
soup = BeautifulSoup(html, 'lxml')
# 기사 본문 객체 찾기
article = soup.select_one("#newsct_article")
''' <div id="newsct_article" class="newsct_article _article_body"> '''
print(type(article))
# bs4 객체는 str.split()으로 자를 수 없음
# .get_text()
# separator='문자열'
# 별도의 태그로 분리되어있는 텍스트 사이에 문자열을 추가
# strip=True
# 각 텍스트 조각의 앞뒤 공백 제거 후, 전체 텍스트의 앞뒤 공백도 제거
text_content = article.get_text(separator='\n',strip=True)
print(text_content)
# 줄바꿈을 기준으로 기사 본문을 문단 분할
paragraphs = text_content.split('\n')
print('분할 결과 개수 : ' , len(paragraphs))
for paragraph in paragraphs :
    print(paragraph)
# 분할된 각 원소들에 문자열 정보가 있는지 확인
# 문자열 \n \n 문자열
result_list = []
for paragraph in paragraphs :
    # 공백을 제거한 원소의 내용이 있으면
    if paragraph.strip() :
        result_list.append(paragraph)
print('필터링 결과 개수 : ' , len(result_list))
# result_list 각 원소들이 '한문장'??
# 여러문장이면 문장들로 나누기
all_sentences = []
for paragraph in result_list :
    if '다. ' in paragraph :
        print('result_list의 원소가, 여러문장으로 구성되어있습니다')
        tmp = paragraph.split('다. ')
        result = []
        '''
        '아버지가 방에 들어가신다. 이몽룡이를 춘향이가 사랑한다.'
        '아버지가 방에 들어가신', '이몽룡이를 춘향이가 사랑한다.'
        '''
        for item in tmp[:-1] :
            result.append(item+'다.')
        result.append(tmp[-1])
        print('문단을 문장으로 나눈 결과')
        print(result)
        for item in result :
            all_sentences.append(item)
    else :
        if isinstance(paragraph, list) :
            for item in paragraph :
                all_sentences.append(item)
        else :
            all_sentences.append(paragraph)

print('-'*30)
print('-'*30)
print('기사를 문장단위로 나눈 결과')
for sentence in all_sentences :
    print('-'*30)
    print(sentence)
    print(type(sentence))
