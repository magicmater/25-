# 데이터 프레임
import pandas as pd

#데이터 프레임은 판다스의 2차원 자료 구조입니다
# 시리즈의 집합
# 각시리즈는 이름을 갖습니다
# 각시리즈의 이름을 컬럼으로 간주

datas = [
    [15,'남','덕영중'],
    [16,'여','수리중'],
    [17,'여','북산고']
]
index_str = ['준서','예은','민아']
columns = ['나이','성별','학교']

df= pd.DataFrame(data=datas, index=index_str,columns=columns)
print(df)
# dict -> df
# key -> 컬럼이름 / value -> 시리즈 
# 인덱스 ??? -> 인덱스 번호
dict_data={
    '이름' : ['준서','예은','민아'],
    '나이' : [15,16,17],
    '성별' : ['남','여','여'],
    '학교' : ['덕영중','수리중','북산고']
}
df= pd.DataFrame(dict_data)
print(df)

# 시리즈 이름 : 컬럼이름으로 행인덱스 지정하기 :set_index('컬럼명')
newDF = df.set_index('이름') #기존 인덱스(0,1,2)는 사라지고,
print(newDF)                #지정한 컬럼이 인덱스로 이동
print(df)
# 원본에 바로적용
df.set_index('이름',inplace=True)
print(df)

print('-'*20)
# 컬럼 이름으로 시리즈 얻기
series = df['나이']
print(series)
print('-'*20)
series = df['성별']
print(series)
print('-'*20)
series = df['학교']
print(series)
print('-'*20)

# 컬럼 이름 리스트로 새로운 데이터 프레임 만들기
# 컬럼이름 -> 시리즈 / 컬럼이름들 -> 시리즈들 -> 데이터프레임
newDF = df[['나이','학교']]
print(newDF)
print('-'*20)
# 인덱스로 데이터프레임에서 데이터 얻기
result = df.loc['준서']
print(result)

print('-'*20)
# 인덱스 번호로 데이터프레임에서 데이터 얻기
result = df.iloc[1]
print(result)
print('-'*20)

#데이터프레임의 컬럼 이름 목록과, 인덱스 목록 가져오기
print(df.columns)
print('-'*20)
#컬럼 목록 변경하기
df.columns = ['age', 'gender','school']
print(df)
print('-'*20)
# 인덱스 목록 가져오기
print(df.index)
print('-'*20)
# 인덱스 목록 변경하기
# '준서', '예은', '민아'
# '홍길동','전우치','임꺽정'
df.index=['홍길동','전우치','임꺽정']
print(df)
print('_'*20)

# df['gender'] 성별로 df를 자르고/ 인덱스로 데이터 조회
print(df['gender']['전우치'])
print('_'*20)
# 인덱스로 데이터 조회 -> 시리즈
print(df.loc['전우치'])
print('_'*20)
# 시리즈에서 인덱스로 데이터 조회
print(df.loc['전우치']['gender'])
print('_'*20)
# 잘라서 조회한 데이터의 값을 변경 시도
df.loc['전우치']['gender']='남'
print(df)
df['gender']['전우치']='남'
print(df)

# 복사본의 값을 변경하면, 원본의 값은 영향이 없어야하나
# 지금까지 허용하고 있었으므로 앞으로는 pandas에서 허용하지 않겠습니다
# -> 값 변경 허용

#df.loc[인덱스, 컬럼이름]  로 조회/변경
print(df.loc['임꺽정','gender'])
df.loc['임꺽정','gender'] = '남'
print(df.loc['임꺽정','gender'])
print(df)
print('_'*20)
#데이터 프레임에서 데이터 삭제하기
# 1. 열 삭제하기  -> 컬럼 삭제     -> 세로
# 2. 행 삭제하기  -> 데이터 삭제    -> 가로
# drop() 원본 적용여부 inplace + axis
    #drop(삭제대상, axis, inplace)
        #삭제대상: 제거할 행 이름 또는 열 이름
             #axis: 삭제 방향 지정
             #axis=0 → 행(Row) ,axis=1 → 열(Column)
        #inplace: 원본 수정 여부
             #False (기본) → 원본 유지, 새로운 DataFrame 반환
             #True → 원본 자체를 수정
result = df.drop('age', axis=1, inplace= False)
print(result)
print('_'*20)
print(df)
print('_'*20)
#' 전우치' 데이터 삭제하기
result = df.drop('전우치', axis=0, inplace=False)
print(result)
print('_'*20)
print(df)
print('_'*20)

# 원본에서 전우치 데이터 삭제하기
df.drop('전우치', axis=0 , inplace=True)
print(df)
print('_'*20)
# 전우치 16 남 수리중
# 데이터 추가하기
# df.loc['새로운인덱스']= 새로운값들
# 새로운 값들은 컬럼 순서에 맞게 작성
df.loc['전우치'] = [20,'남', '전주중']
print(df)
print('_'*20)

# 열(컬럼) 추가
# df[컬럼이름] = [새로운 값들]
df['addr'] = ['경기도','전라도', '강원도']
print(df)
print('_'*20)
