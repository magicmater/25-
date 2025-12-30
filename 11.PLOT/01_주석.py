# conda create -n plot python=3.10 -y
# conda install -c conda-forge matplotlib
# vs code에서 python 인터프리터로 plot 환경 선택

import matplotlib.pyplot as plt
# 파이썬에서 수학 그래프를 쉽게 그리는 라이브러리

# 설정 : 폰트
# 한글을 사용하려면 폰트 설정을 해야 합니다
# 기본 설정 : 영문 폰트
plt.rc('font', family='Malgun Gothic')
# 맑은 고딕 : 윈도우 기본 한글 폰트
# macOS, linux에서는 설치된 한글 폰트 이름으로 설정
# *** 주의 ***
# 한글 폰트로 변경시, 음수 표시 기호에 문제 발생
# 한글 폰트로 음수 표시 기호 표시 설정
plt.rcParams['axes.unicode_minus'] = False

# 꺾은선 그래프
# 각 점의 좌표 (x,y)
# x 좌표 값의 리스트
x = [  1, 2, 3, 4, 5, 6, 7,   8, 9, 10 ]
# y 좌표 값의 리스트
y = [ 10, 9, 5, 6, 7, 6, 3, 3.5, 5,  7 ]

# 그래프 틀 생성
# 가로 세로 폭 지정
# figsize의 단위는 인치, dpi 
plt.figure(figsize=(8,6), dpi=300)

# 그래프 틀에 그래프 종류를 명시해서 생성
# plot : 꺾은선 그래프
plt.plot(
    x,      # x축 데이터
    y,      # y축 데이터
    label = '덕진구',   # 범례에 표시할 이름표
    color = 'orange'    # 선색상
)
# 색상 종류
# https://matplotlib.org/stable/gallery/color/named_colors.html
# 선, 마커 등 
# https://matplotlib.org/stable/gallery/lines_bars_and_markers/linestyles.html

# 그래프 틀에 제목 넣기
plt.title(
    '꺾은선 그래프',        # 표시할 문자열
    fontsize = 20,          # 폰트 크기
    fontweight = 'bold',    # 폰트 굵기
    color = 'darkblue'      # 폰트 색상
)
# 범례 표시
plt.legend(loc='best')
#plt.legend(loc='center right')
# loc='상하위치 좌우위치 | best'
# upper center lower
# left center right

# 라벨 
plt.xlabel('기간')          # x축에 표시할 라벨
plt.ylabel('인구 증감율')   # y축에 표시할 라벨

# 격자선 추가
plt.grid(
    color = 'gray',     # 선 색상
    linestyle = '-',    # 선 종류
    axis='both',        # 표시할 축
    alpha = 0.5         # 불투명도
)

# supported formats: eps, jpeg, jpg, pdf, pgf, png, ps, raw, rgba, svg, svgz, tif, tiff, webp
# 파일로 저장하기
plt.savefig('line_plot.png')

# 출력
plt.show()
# show()는 틀에 있는 내용을 '비우면서' 출력
# .show() 이후에 .savefig()는 '빈'내용을 저장