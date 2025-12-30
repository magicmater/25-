# 각도 기준점 : x축 0°
# 반시계 방향으로 양의 값
# 시계 방향으로 음의 값
# 원 그래프의 기준점은 0°를 시작점으로
# 반시계 방향으로 데이터를 나열합니다 (기본값)
import matplotlib.pyplot as plt
plt.rc('font', family="Malgun Gothic")
plt.rcParams['axes.unicode_minus'] = False
labels = ['자바','C계열','파이썬','기타']
size = [42.5, 24.5, 21.7, 11.3] # 100분율 %로
colors = ['#ff9999',
          '#66b3ff',
          '#99ff99',
          '#ffcc99']
offset = [ 0.1, 0.02, 0.02, 0.02 ]
plt.figure(figsize=(8,8))
plt.pie( x = size,           # 각 항목 비율
         labels=labels,      # 각 항목 이름
         startangle=90,      # 시작 각도
         counterclock=False, # 시계방향 O
         autopct='%1.1f%%',  # 각 조각의 size 값
         colors=colors,      # 각 조각의 색상
         shadow=True,        # 그림자 효과 추가
         wedgeprops={        # 각 조각의 외각선
             'linewidth' : 1,           # 각 조각의 외각선    
             'edgecolor' : 'gray',      #외각선 색
             'width' : 0.7              # 각 조각의 길이
         },
         # 각 조각의 강조를 위한 오프셋
         explode= offset # [ 0.1, 0.02, 0.02, 0.02 ]
)
'''
가운데 빈 공간을 원으로 채우기
center_circle = plt.Circle((0,0), 0.3, fc='white')
fig = plt.gcf()
fig.gca().add_artist(center_circle)
'''
plt.title('언어 점유율 원 그래프')
plt.tight_layout()
plt.savefig('pie.png')
plt.show()