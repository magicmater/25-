# 박스 그래프
# https://ko.wikipedia.org/wiki/%EC%83%81%EC%9E%90_%EC%88%98%EC%97%BC_%EA%B7%B8%EB%A6%BC
import matplotlib.pyplot as plt
plt.rc('font', family="Malgun Gothic")
plt.rcParams['axes.unicode_minus'] = False
# csv에서 df 생성하기
# pip install pandas
import pandas as pd
df = pd.read_csv("./data.csv")
# df에서 바로 figure 생성
df.boxplot(column='value' , by='cat', grid= True)
plt.title('박스 그래프 실습')
plt.tight_layout()
plt.savefig('박스그래프.png')
plt.show()