import matplotlib.pyplot as plt
plt.rc('font', family="Malgun Gothic")
plt.rcParams['axes.unicode_minus'] = False
title = "누적 막대 그래프 실습"
x   = [  1,  2,  3,  4,  5,  6 ]
x_label = [ '11-01', '11-02', '11-03','11-04', '11-05', '11-06' ]
y_1 = [ 10, 20, 30, 40, 50, 60 ]
y_2 = [ 45, 45, 20, 30, 25, 25, ]
plt.figure(figsize=(8,6))
#plt.bar( x, y_1, tick_label = x_label, label ='부정 뉴스')
plt.bar( x, y_1, label ='부정 뉴스')
plt.bar( x,y_2, bottom=y_1, # 아래에 y_1 표시
    label = '긍정 뉴스')
plt.xticks( x, x_label, fontsize = 12, rotation = 30 )
plt.title(title, fontsize=24)
plt.legend()
plt.grid( color="gray", linestyle=":", axis='both', alpha=0.5 )
plt.tight_layout()
plt.savefig("누적막대.png")
plt.show()