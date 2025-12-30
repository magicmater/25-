import matplotlib.pyplot as plt
plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False
'''
꺽은선 그래프 별
색상, 선 종류, 마커
벌례표시
파일 저장 "한국봄날씨.png"
'''

x = [
    "2025-04-20","2025-04-21","2025-04-22",
    "2025-04-23","2025-04-24","2025-04-25",
    "2025-04-26","2025-04-27","2025-04-28",
    "2025-04-29","2025-04-30","2025-05-01",
]
y_평균기온 = [15.1,14.8,18.4,14.7]*3
y_최고기온 = [20.2,21.0,25.8,17.6]*3
y_최저기온 = [10.3,8.2,10.0,11.3]*3
plt.plot( x, y_평균기온, label = '평균기온', color = 'green', linestyle = ":", marker = 'o' )
plt.plot( x, y_최고기온, label = '최고기온', color = 'red', linestyle = ":", marker = 's' )
plt.plot( x, y_최저기온, label = '최저기온', color = 'blue', linestyle = ":", marker = 'D' )

plt.figure(figsize=(4,3), dpi=200)
#두 장이 뜨는 이유는 이거예요:

'''
plt.plot(...)로 먼저 그리면서 첫 번째(기본) Figure가 만들어졌고,
그 다음 줄에서 plt.figure(...)를 호출해 두 번째 빈 Figure를 새로 만들었기 때문입니다.
그래서 라인은 1번 그림에, 제목/축/범례/저장 등은 2번(빈) 그림에 적용돼서 “이상하게” 보이고,
 심지어 savefig도 현재(2번) 그림을 저장하니 빈 파일이 저장됩니다.
추가로 plt.tight_layout에 괄호가 빠져 실제로 실행되지 않았습니다.''''''

-> plt.figure(figsize=(4,3), dpi=200) 을 20번줄 앞에 가야함!
'''
plt.title( '한국봄날씨', fontsize = 10, fontweight = 'bold', color = 'darkblue' )
plt.xticks(rotation=30)
plt.legend(loc='best')
plt.xlabel('날짜')
plt.ylabel('온도(섭씨)')
plt.grid( color = 'gray', linestyle = '-', axis='both', alpha = 0.5 )
# 생성한 틀 레이아웃에 내용을 잘 넣어주세요
plt.tight_layout
plt.savefig('한국봄날씨.png')
plt.show()

