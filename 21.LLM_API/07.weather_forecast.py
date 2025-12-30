# 07.weather_forecast.py

# 이 프로그램은 .env 파일에서 OpenWeather API 키를 불러온 뒤,
# get_forecast() 함수를 통해 도시명을 기반으로 예보 API에 접속하여 
# 5일·3시간 간격으로 제공되는 날씨 데이터를 불러오고, 
# 각 시간대의 날짜·시간·날씨 설명·기온을 차례대로 출력한 후,
# 서울과 전주의 예보를 순서대로 보여주는 구조의 스크립트입니다.


#forecast API (5-day / 3-hour)
#OpenWeather의 5일간의 날씨를 3시간 단위로 총 40개 항목으로 제공한다.

#✔ datas['list']
#각 리스트 항목이 3시간 간격 날씨 하나를 의미한다.
#예: 2025-11-28 12:00, 2025-11-28 15:00 … (이런 식)

#✔ forecast['dt_txt']
#예보가 적용되는 날짜 및 시간 문자열.

#✔ forecast['weather'][0]['description']
#3시간 예보 중 첫 번째 날씨 설명 텍스트.

#✔ forecast['main']['temp']
#해당 시간의 기온.              #units=metric → 섭씨로 출력됨.

#response.status_code
#HTTP 요청 결과 코드.            #  200 = 정상 / 나머지 = 오류.

import os
from dotenv import load_dotenv
load_dotenv()
#운영체제 기능을 쓰기 위한 os 모듈을 불러오고, 
# .env 파일에 저장된 환경변수를 메모리로 로딩한다

WEATHER_API_KEY = os.getenv("OPEN_WEATHER_API")
#.env 파일에 저장된 OPEN_WEATHER_API 값을 읽어서 변수에 넣는다.
import requests
#HTTP 요청을 보내기 위한 requests 모듈을 불러온다

def get_forecast( city_name, units='metric') :
#get_forecast() :
#    함수는 입력받은 도시명이 들어간 5일·3시간 단위 예보 API URL을 생성한다    

    url = f'https://api.openweathermap.org/data/2.5/forecast?q={city_name}&appid={WEATHER_API_KEY}&lang=kr&units={units}'
    response = requests.get(url)
    #requests.get() 으로 해당 URL에 요청을 보낸다.
    if response.status_code != 200 :
        return
    datas = response.json()
    #날씨 데이터를 JSON에서 딕셔너리 형태로 바꿔서 datas에 넣어라.

#서버로부터 받은 response 객체에는 JSON 형식의 데이터가 들어 있다.
#response.json() 은 이 JSON 텍스트를 파이썬 dict(딕셔너리) 로 변환해준다
    #JSON
        #서버 ↔ 클라이언트 통신에서 가장 많이 쓰는 데이터 형식
        #"key": "value" 형태의 구조화된 텍스트


    for forecast in datas['list'] :
        print('-'*30)
        
        print(forecast['dt_txt'])
        #이번 예보가 어떤 날짜/시간인지 출력해라
        print(forecast['weather'][0]['description'])
        #날씨 설명(맑음, 흐림 등)을 출력한다.
        print(forecast['main']['temp'])
        #그 시간의 기온을 출력
    return datas
    #전체 예보 JSON 데이터를 반환

print("서울")
result = get_forecast('Seoul')
print('_'*77)
print("전주")
result= get_forecast("Jeonju")