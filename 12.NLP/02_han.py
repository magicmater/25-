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

from konlpy.tag import Hannanum
hannm = Hannanum()

nouns_list_okt = []
for sentence in all_sentences :
    for noun in hannm.nouns(sentence) :
        nouns_list_okt.append(noun)

counting_dict = {}

for noun in nouns_list_okt :
    if noun in counting_dict :
        counting_dict[noun] += 1
    else :
        counting_dict[noun] = 1

import pandas as pd
words = []
counts = []
for key in counting_dict :
    words.append(key)
    counts.append(counting_dict[key])

df = pd.DataFrame([words, counts])
df = df.transpose()
df.columns = ['단어','빈도수']
df['빈도수'] = df['빈도수'].astype('int64')
df = df.sort_values(by='빈도수', ascending=False)
nDf = df[ df['빈도수'] > 3 ]

import matplotlib.pyplot as plt
from matplotlib import rc

rc('font', family='Malgun Gothic')

plt.figure(figsize=(8,6), dpi=150)
plt.plot( nDf['단어'], nDf['빈도수'], label='빈도수' )
plt.xticks(rotation=90)
plt.legend()
plt.title('단어별 빈도수')
plt.tight_layout()
plt.savefig('기사의단어빈도수_han.png')
plt.show()