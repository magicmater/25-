import pandas as pd

dict_datas = {
    '이름' : ['홍길동','임꺽정','전우치','홍길동'],
    '반'   : ['1반','1반','2반','2반'],
    '수학' : [60,70,80,90],
    '영어' : [90,80,70,60],
    '국어' : [88,77,66,55]
}
df = pd.DataFrame(dict_datas)
print(df)
# 복수의 컬럼을 인덱스로 지정하기
#newDF = df.set_index('컬럼이름')
newDF = df.set_index(['이름','반'])
print(newDF)
print(newDF.dtypes)
# 인덱스로 값 조회하기
# df.loc['인덱스']
# 인덱스 -> 튜플 -> ('홍길동','1반')
print(newDF.loc[('홍길동','1반')])
print(newDF.loc[('홍길동','2반')])
# 없는 인덱스
#print(newDF.loc[('홍길동','3반')]) <- 오류
# 1반에 이몽룡 : 11,22,33 
# 2반에 성춘향 : 99,88,77
#df.loc['새로운인덱스','컬럼이름들']= [새로운값들]
newDF.loc[('이몽룡','1반'),['수학','영어','국어']]= [11,22,33]
# 모든 컬럼에 대해서 값을 넣을때
newDF.loc[('성춘향','2반'),:]= [99,88,77]
print(newDF)
print('_'*20)
# 컬럼 지정하여 값 변경
newDF.loc[('이몽룡','1반'),['수학','영어']]= [53,58]
print(newDF)
print('_'*20)

# 오름차순 정렬하기
result = newDF.sort_values(by='수학')
print(result)
print('_'*20)
print(newDF)
print('_'*20)

# 내림차순 정렬하기     <ascending : 오름차순(True) / 내림차순(False)>
result = newDF.sort_values(by='수학',ascending=False)
print(result)
print('_'*20)
print(newDF)
print('_'*20)
# 인덱스 지정하여 정렬하기
result = newDF.sort_index(level='이름')
print(newDF)
print('_'*20)
result = newDF.sort_index(level='이름')
print(newDF)
print('_'*20)
# 복수 인덱스 지정하여 정렬하기
result = newDF.sort_index(level=['이름','반'])
print(newDF)
print('_'*20)
result = newDF.sort_index(level=['반','이름'])
print(newDF)
print('_'*20)
# 정렬에 오름차순, 내림차순 지정하기
result = newDF.sort_index(level=['이름','반'],ascending=[True,False])
print(newDF)
print('_'*20)