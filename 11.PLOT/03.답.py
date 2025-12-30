''' 꺽은선 그래프 별
    색상, 선 종류, 마커
    범례 표시
    파일 저장 "한국봄날씨.png" '''
x  = [
    "2025-04-20", "2025-04-21", "2025-04-22",
    "2025-04-23", "2025-04-24", "2025-04-25",
    "2025-04-26", "2025-04-27", "2025-04-28",
    "2025-04-29", "2025-04-30", "2025-05-01"
]
y_평균기온 = [15.1,14.8,18.4,14.7]*3
y_최고기온 = [20.2,21.0,25.8,17.6]*3
y_최저기온 = [10.3,8.2,10.0,11.3]*3

import matplotlib.pyplot as plt

plt.rc('font', family="Malgun Gothic")
plt.rcParams['axes.unicode_minus'] = False

title = "일별 기온 그래프"
xlabel = "일자"
ylabel = "기온(섭씨)"

plt.figure(figsize=(8,6))

plt.plot( x,y_최고기온, color = "red", linestyle="-",
          marker="D", label="최고기온" )
plt.plot( x,y_평균기온, color = "greenyellow", linestyle="-.",
          marker="o", label="평균기온" )
plt.plot( x,y_최저기온, color = "blue", linestyle="--",
          marker=".", label="최저기온" )

plt.title(title)

plt.xlabel(xlabel)
plt.ylabel(ylabel)

plt.legend(loc='best')

plt.xticks(rotation=30)

plt.grid( color="gray", linestyle=":", axis='both', alpha=0.5 )

plt.tight_layout()

plt.savefig("한국봄날씨.png")

plt.show()