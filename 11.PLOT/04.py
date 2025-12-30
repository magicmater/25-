import matplotlib.pyplot as plt
plt.rc('font', family="Malgun Gothic")
plt.rcParams['axes.unicode_minus'] = False
# 막대 그래프
title = "막대 그래프 실습"
xlabel = "프로그래밍 언어"
ylabel = "시장 점유율"
# x축 데이터
x = ['자바', 'C계열', '파이썬', '기타']
# y축 데이터
y = [ 30, 26, 20, 24 ]
# 색상 데이터
colors = [ 'red', 'blue', 'green', 'purple']
plt.figure(figsize=(8,6))
# 막대 그래프는 .bar()
plt.bar( x, y, color = colors)
plt.title(title, fontsize=24)
plt.xlabel(xlabel)
plt.ylabel(ylabel)
plt.grid( color="gray", linestyle=":", axis='both', alpha=0.5 )
plt.tight_layout()
plt.savefig("bar_plot.png")
plt.show()