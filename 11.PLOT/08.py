# 산점도 그래프
# 도표 위에 두 변수 엑스(X)와 와이(Y) 값이 만나는 지점(趾點)을 표시한 그림

import matplotlib.pyplot as plt
plt.rc('font', family="Malgun Gothic")
plt.rcParams['axes.unicode_minus'] = False

x = [ 2, 3, 3, 4, 4, 5, 6, 7 ]
y = [ 2, 3, 6, 3, 7, 4, 3, 5 ]
#import numpy as np
#size = [ 1, 2, 7, 5, 8, 3, 2, 1 ]
#size = np.array(size) * 1000
size = [ 1000, 2000, 7000, 5000,
         8000, 3000, 2000, 1000 ]
colors = [ 'red', 'orange', 'yellow', 'green',
           'blue', 'navy', 'purple', 'black' ]

plt.figure(figsize=(4,3), dpi=300)

plt.scatter(
    x,y,
    s=size,          # 각 점의 크기
    alpha=0.5,      # 각 점의 투명도
    c = colors      # 각 점의 색상      
)
plt.title('산점도 그래프 실습')
plt.tight_layout()
plt.savefig('scatter_plot.png')
plt.show()