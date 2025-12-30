# 04.weather.py

# LLM은 학습된 정보를 바탕으로 토큰을 생성
# -> 학습된 정보의 한계 -> 양, 시기
# -> 최대한 답변을 생성하도록 훈련
# 모르는 정보에 대해서 답변을 생성
# 환각 
# 토큰을 생성할때에, 가장 확률이 높은 토큰을 선택
# 대부분의 토큰의 확률이 낮을때에, 그중에 가장 높은 토큰을 선택
# '학습된 내용이나, 주어진 자료에서 찾을 수 없을때에는 자료를 찾을수 없습니다. 혹은 모르는 내용입니다 라고 답변해야 해' -> 지시
# '추가 자료가 필요합니다'

# 일자에 관련된 내용은 알지 못합니다
# 오늘 날짜
# 오늘의 날씨
# 오늘 주가

# LLM에 도구를 제공
# 도구를 사용해야 하는 상황인가요? 
# LLM이 도구 사용 방법을 알고 있다면??

# '이번 주말에 캠핑을 가려고 해,비가림천막을 챙겨야 할까?'
# 오늘은 언제고
# 이번 주말은 언제고
# 이번 주말의 날씨는 뭐고

# 질문 문장에서, 날씨에 대한 내용이 있다면 주어진 형식으로 답변해줘
# 형식 
# { key : True }

# 날씨를 받아올 수 있는 API
# https://openweathermap.org/
# 기상청 API는 경도위도/도시이름 사용 못함

# .env key OPEN_WEATHER_API

import os
from dotenv import load_dotenv
load_dotenv()
WEATHER_API_KEY = os.getenv("OPEN_WEATHER_API")

if not WEATHER_API_KEY :
    print('API 키가 없습니다')
    exit()
else :
    print('API 키가 설정되었습니다')

# 파이썬으로 API 호출 어떻게 할까요???

# url -> web server -> 요청
# requests

# https://openweathermap.org/current

import requests

#api 주소?키=값
# url =f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_KEY}&units={units}

city_name = 'Jeonju'
units='metric'

url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={WEATHER_API_KEY}&units={units}'

response = requests.get(url)
# 응답 : json
# 응답코드 확인
if response.status_code == 200 :
    print('정상응답')
    # 응답 내용을 json으로 받아옴
    data = response.json()
    #print(data)
    # 요약정보
    print(data["weather"][0]['description'])
    # 기온
    print(data['main']['temp'])
    # 습도
    print(data['main']['humidity'])

else :
    print("api 요청에 정상 응답을 받지 못했습니다")