# 05.weather_func.py
import os
from dotenv import load_dotenv
load_dotenv()
WEATHER_API_KEY = os.getenv("OPEN_WEATHER_API")

if not WEATHER_API_KEY :
    print('API 키가 없습니다')
    exit()
else :
    print('API 키가 설정되었습니다')

import requests

def get_current_weather( city_name, units='metric' ) :
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={WEATHER_API_KEY}&units={units}'
    print(url)
    response = requests.get(url)
    if response.status_code != 200 :
        print("api 요청에 정상 응답을 받지 못했습니다")
        return
    data = response.json()
    weather_description = data['weather'][0]['description']         # 날씨 정보
    temperature =  data['main']['temp']     # 기온
    temp_feels_like = data["main"]["feels_like"] # 체감온도
    humidity = data['main']['humidity']     # 습도
    weather_info = {
        '위치' : city_name,
        '날씨' : weather_description,
        '기온' : temperature,
        '체감온도' : temp_feels_like,
        '단위' : '섭씨' if units == 'metric' else '화씨',
        '습도' : humidity
    }
    return weather_info

result = get_current_weather('Seoul')
print(result)
print('_'*30)
result = get_current_weather('Seoul')
print(result)
print('_'*30)
result = get_current_weather('Seoul')
print(result)
print('_'*30)