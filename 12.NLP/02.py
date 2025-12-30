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
okt   = Okt()

nouns_list_okt = []
for sentence in all_sentences :
    for noun in okt.nouns(sentence) :
        nouns_list_okt.append(noun)

counting_dict = {}
# 단어 : 키
# 등장횟수 : 값
# 없는 키 -> 추가
# 키에 단어가 있는가? if 키 in dict
# counting_dict[키] = 값

# 명사 리스트에서 명사를 꺼내서
for noun in nouns_list_okt :
    # 1글자 명사 제외
    if len(noun) < 2 :
        continue
    # 명사가 dict의 키중에 있으면
    if noun in counting_dict :
        # 값을 1증가
        counting_dict[noun] += 1
    else :
        # 없으면 키와 값을 추가
        counting_dict[noun] = 1
print('명사의 개수 : ', len(counting_dict.keys()))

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

# 열과 행을 뒤집기
df = df.transpose()
print(df)

# 컬럼 이름 지정하기
df.columns = ['단어','빈도수']
print(df.dtypes)

# 빈도수 컬럼을 정수형으로 변환
df['빈도수'] = df['빈도수'].astype('int64')
print(df.dtypes)

# 빈도수 컬럼이 정수가 되어서 정렬!!
df = df.sort_values(by='빈도수', ascending=False)
print(df.head(10))

# 빈도수가 1인 단어 -> 의미가 있습니까??
nDf = df[ df['빈도수'] > 3 ]
print( nDf.info())

# 빈도수로 꺾은선 그래프 출력
import matplotlib.pyplot as plt
from matplotlib import rc

rc('font', family='Malgun Gothic')

plt.figure(figsize=(8,6), dpi=150)
plt.plot( nDf['단어'], nDf['빈도수'], label='빈도수' )
plt.xticks(rotation=90)
plt.legend()
plt.title('단어별 빈도수')
plt.tight_layout()
plt.savefig('기사의단어빈도수.png')
plt.show()

# 단어의 빈도수 -> 꺾은선 그래프가 좋은 시각화??
# 일반 대중에게 좋은 시각화 방법입니까?
# 워드클라우드
# pip install wordcloud
from wordcloud import WordCloud

wc = WordCloud(
    #폴더와 파일명을 포함한 경로
    font_path='C:\\WINDOWS\\FONTS\\MALGUNSL.TTF',
    background_color='white',
    width=800,
    height=600
)

# 워드 클라우드는 dict로 데이터를 받음
# { '단어' : 빈도수, '단어' : 빈도수 ... }

# 글자수 제한, 빈도수 제한 : 필터링한 데이터
wordlist = {}

for i in range(len(nDf)) :
    wordlist[nDf['단어'].iloc[i]] = nDf['빈도수'].iloc[i]

wc.generate_from_frequencies(wordlist)
plt.figure(figsize=(8,6))
plt.imshow(wc)
plt.axis('off')
plt.tight_layout()
plt.savefig('기사워드클라우드.png')
plt.show()

# 글자수 2자 이상으로만 제한한 dict
# counting_dict
wc.generate_from_frequencies(counting_dict)
plt.figure(figsize=(8,6))
plt.imshow(wc)
plt.axis('off')
plt.tight_layout()
plt.savefig('all_nouns_wc.png')
plt.show()