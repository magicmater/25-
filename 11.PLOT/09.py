# 정규 분포 그래프
import matplotlib.pyplot as plt
import numpy as np
# 표준 정규 분포를 따르는 난수 생성
# 평균이 0이고 표준편차가 1인 가우시안 분포
x = np.random.randn(10000) * 20
plt.rc('font', family="Malgun Gothic")
plt.rcParams['axes.unicode_minus'] = False
plt.figure(figsize=(4,3), dpi=300)
# 정규분포 그래프 생성
plt.hist( x,        # 데이터
    100,            # 막대 하나에 넣을 데이터 개수
    range=(-60,60), # 그릴 범위 : 넘어가는 값은 무시
    histtype='stepfilled', # 계단, 색채움
    align='mid',    # 각 막대 정렬 위치
    color='orange',
    label='테스트 데이터'
)
plt.title('정규분포 그래프 실습')
plt.tight_layout()
plt.savefig('정규분포.png')
plt.show()

# 누적 히스토그램
plt.figure(figsize=(4,3), dpi=300)
plt.hist( x, 100, cumulative=True,
    color='orange',
    label='테스트 데이터'
)
plt.title('누적 히스토그램 그래프 실습')
plt.tight_layout()
plt.savefig('누적히스토그램.png')
plt.show()

# 표준 정규 분포 그래프
# conda install scipy
from scipy.stats import norm
# norm.pdf(x, 0, 1): x의 각 값에 대해 평균(loc)이 0이고 표준편차(scale)가 1인 표준 정규 분포의 확률 밀도 함수(PDF) 값을 계산합니다.
# x축 눈금으로 사용할 데이터 생성
x = np.arange(-3, 3, 0.01) # -3 ~ 3 / 0.01단위
y = norm.pdf(x, 0, 1)
plt.figure(figsize=(4,3), dpi=300)
plt.plot(x,y)
plt.title('표준 정규 분포 그래프 실습')
plt.tight_layout()
plt.savefig('표준정규분포.png')
plt.show()