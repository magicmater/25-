import matplotlib.pyplot as plt
plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False
x = [ '2025-11-03', '2025-11-04','2025-11-05','2025-11-06','2025-11-07' ]
y_java   = [ 0.5,   2,   1, 0.5,   1 ]
y_HTMl   = [   2,   1, 0.5, 0.5,   1 ]
y_JS     = [   1,   2,   3,   2,   3 ]
y_python = [   3, 0.5,   1,   2, 0.5 ]
plt.figure(figsize=(8,6), dpi=100)
plt.plot( x, y_java, label = '자바', color = 'orange', linestyle = ":", marker = 'D' )
plt.plot( x, y_HTMl, label = 'HTML', color = 'blue', linestyle = "-", marker = 's' )
plt.plot( x, y_JS, label = '자바스크립트', color = 'yellow', linestyle = "-.", marker = 'P' )
plt.plot( x, y_python, label = '파이썬', color = 'purple', linestyle = "--", marker = 'X' )
plt.title( '언어별 학습시간', fontsize = 20, fontweight = 'bold', color = 'darkblue' )
plt.xticks(rotation=30)
plt.legend(loc='best')
plt.xlabel('일자(일)')
plt.ylabel('학습시간(시)')
plt.grid( color = 'gray', linestyle = '-', axis='both', alpha = 0.5 )
plt.savefig('lines_plot.png')
plt.show()