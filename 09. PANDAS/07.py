import pandas as pd

df = pd.read_csv('07.csv', encoding='euc-kr')
print(df)
print(df.dtypes)

# 데이터 프레임의 정보 요약
print(df.info())
print('_'*20)

# 처음부터 5줄 데이터를 출력해 주세요
print(df.head())
print('_'*20)

# 마지막 데이터 5개를 출력해주세요
print(df.tail())
print('_'*20)

# 처음/마지막 데이터n개를 출력해주세요
print(df.head(10))
print('_'*20)
print(df.tail(1))
print('_'*20)

# 데이터의 값이 null입니까?(NaN 포함)
result =df.isnull()
print(result)
print('_'*20)

# null(NaN)이 아닙니까?
result = df.notnull()
print(result)
print('_'*20)

# '읍면' 컬럼에 데이터가 null(NaN)인 데이터의 개수?
count = df['읍면'].isnull().sum()
print('읍면에 데이터가 누락된 개수 : ', count)
count = df['합계'].isnull().sum()
print('읍면에 데이터가 누락된 개수 : ', count)
count = df['남'].isnull().sum()
print('읍면에 데이터가 누락된 개수 : ', count)
count = df['여'].isnull().sum()
print('읍면에 데이터가 누락된 개수 : ', count)

# 복사본 만들기
copy_df = df.copy()
# null(NaN) -> 데이터가 없음     # 데이터를 0을 넣기
if copy_df['합계'].isnull().sum() > 0 :
    #copy_df['합계'].isnull() → 각 행마다 NaN인지 True/False로 반환
        #.sum() → True를 1로 계산해서 NaN 개수 세기
        #즉, “합계” 컬럼에 NaN이 1개 이상 있으면 True
    print("null(NaN)인 데이터가 있습니다")
    # series.where(조건식,거짓일떄에 변경할 데이터 값)
            #Series.where(조건식,대체값)은
        #  조건이 True일때 원래값 유지,False일때 대체값으로 변경.
    copy_df['합계']=copy_df['합계'].where(copy_df['합계'].notnull(),0)
else : 
    print("null(NaN)인 데이터가 없습니다")    
print(copy_df)

# 복사본 만들기
copy_df = df.copy()
# null(NaN)인 데이터를 삭제해도 무방한 경우 ,행 , 열 ,삭제하기
# result = df.dropna()
# subset : 인덱스 라벨 혹은 라벨의 리스트
# how : any : NA값이 하나라도 있으면
#       all : 모든 값이 NA이면
# axis : 가로세로축 지정 가로 0 -> 데이터 / 세로 1 -> 컬럼
df.dropna()
copy_df.dropna(subset=['합계'], how='any', axis=0, inplace=True)
print(copy_df)
print('_'*30)
copy_df.dropna(subset=['남','여'], how='any', axis=0, inplace=True)
print(copy_df)
print('_'*30)

# 중복제거
# 인덱스를 제외한 모든 컬럼의 값이 일치해야 중복으로 판단합니다
# 실제로 제거되는 데이터는 나중에 낮오는 데이터입니다
copy_df.drop_duplicates(inplace=True)
print(copy_df)
print('_'*30)
print(copy_df.info())
print('_'*30)

#읍면으로 정렬하기
copy_df.sort_values(by='읍면',inplace=True)
print(copy_df)
print('_'*30)

# 컬럼의 데이터 개수 확인
count = copy_df['읍면'].count()
print("읍면 컬럼의 데이터 개수 " , count)
print('_'*30)

# 컬럼의 데이터 종류 개수
count = copy_df['읍면'].value_counts()
print("읍면 컬럼의 데이터 종류개수 " , count)
print('_'*30)
print(" 지사면이 몇번 나왔어?", count['지사면'])
for index_num in range(count.size):
    value = count.iloc[index_num]
    if value > 1 :
        index_str= count.index[index_num]
        print("중복해서 등장하는 값 :",index_str )