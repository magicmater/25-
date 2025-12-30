import matplotlib.pyplot as plt
plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False
x = [  1, 2, 3, 4, 5, 6, 7,   8, 9, 10 ]
y = [ 10, 9, 5, 6, 7, 6, 3, 3.5, 5,  7 ]
plt.figure(figsize=(8,6), dpi=100)
plt.plot( x,y, label = '덕진구', color = 'orange', linestyle = ":", linewidth = 3, marker = 'D' )
plt.title( '꺾은선 그래프', fontsize = 20, fontweight = 'bold', color = 'darkblue' )
plt.legend(loc='best')
plt.xlabel('기간')
plt.ylabel('인구 증감율')
plt.grid( color = 'gray', linestyle = '-', axis='both', alpha = 0.5 )
plt.savefig('line_plot.png')
plt.show()