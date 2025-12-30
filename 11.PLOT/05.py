import matplotlib.pyplot as plt
plt.rc('font', family="Malgun Gothic")
plt.rcParams['axes.unicode_minus'] = False
# 막대 그래프
title = "개발과정 훈련생 현황"
xlabel = "과정명"
ylabel = "학생수"
# x축 눈금에 표시할 문자열 목록
x_labels = [ 'AWS반', '스프링프레임워크', '지능형웹', 'AI서비스', '웹서비스와 안드로이드앱' ]
import numpy as np
# x축 데이터는 기준점 -> 숫자
x = np.arange(len(x_labels))
# 하나의 기준점에 막대 그래프를 2개 표시
# 막대 너비
width = 0.45
# y축 데이터
y_com = [  2,  4,  3,  3,  1 ]
y_non = [ 18, 16, 10, 11, 17 ]
# 색상 데이터
com_colors = [ 'red', 'blue', 'green', 'yellow','purple']
non_colors = [ 'orange', 'skyblue', 'yellowgreen', 'limegreen' ,'violet']
plt.figure(figsize=(8,6))
# 첫번째 막대 그래프 그룹
# 기준점에서 왼쪽에 표시될 막대들
plt.bar( x - width/2,       # 막대순서 + 보정값
         y_com,             # y축 데이터 
         width,             # 막대 너비 값
         label = '전공자',  # 라벨
         color = com_colors # 막대 색상 목록
)
# 기준점에서 오른쪽에 표시될 막대들
plt.bar( x + width/2,
         y_non,
         width,
         label = '비전공자',
         color = non_colors )

plt.title(title, fontsize=24)
plt.xlabel(xlabel)
plt.ylabel(ylabel)
plt.legend()
# x축의 눈금 값 : 순서 -> 숫자
# x축의 눈금에 표시할 문자열 목록
plt.xticks(
    x, x_labels,
    fontsize = 12, rotation = 30 )
plt.grid( color="gray", linestyle=":", axis='both', alpha=0.5 )
plt.tight_layout()
plt.savefig("bars_plot.png")
plt.show()