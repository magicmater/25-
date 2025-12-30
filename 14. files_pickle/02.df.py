import pickle
import pandas as pd
# 데이터 프레임 생성하기
data = { 'name' : ['자바','파이썬','HTML', "JS"],
    'ver'  : [ 25, 3.14, 5, 2025] }
# dict -> df
df = pd.DataFrame(data)
print(df)
# df -> pickle 저장
with open('df.pickle', 'wb') as file :
    pickle.dump(df, file)
# pickle load -> df
with open('df.pickle', 'rb') as file :
    loaded_data = pickle.load(file)
    print(loaded_data, type(loaded_data))