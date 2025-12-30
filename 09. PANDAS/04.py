import pandas as pd
dict_datas = {
    '이름' : ['홍길동','임꺽정','전우치','홍길동'],
    '반'   : ['1반','1반','2반','2반'],
    '수학' : [60,70,80,90],
    '영어' : [90,80,70,60],
    '국어' : [88,77,66,55]
}
df = pd.DataFrame(dict_datas)
df.set_index(['이름','반'],inplace=True)
print(df)

#데이터 프레임의 산술 연산
result = df +5
print(result)
print(df)
result = result - 10
print(result)
result = result * 1.1
print(result)
result = result / 2
print(result)
# 데이터프레임간 산술연산
result = df - result
print(result)
result = result - result * 0.1
print(result)
result = result * df
print(result)
result = result / df
print(result)

# 원본 확인
print(df)
# 수학 컬럼의 값을 변경하여, 다시 수학 컬럼의 값에 대입
result = df['수학'] + 10  # 복사본 생성
print(result)
print(df)
# 원본에 대입
df['수학'] = df['수학'] + 10
print(df)
# 특정 데이터를 가져와 산술연산 후 대입
df.loc[('홍길동','1반'),'영어']= df.loc[('홍길동','1반'),'영어'] * 1.2
print(df)