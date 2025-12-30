# 06.weather_func_pos.py
#  이 코드는 .env 파일에서 OpenWeather API 키를 불러온 뒤, 
#  위도·경도를 입력받아 OpenWeather 서버에 날씨 정보를 요청하고,
#  도시명·기온·체감온도·습도·날씨 설명 등을 JSON 응답에서 뽑아
#  딕셔너리로 정리해 출력하는 프로그램입니다.
import os
from dotenv import load_dotenv
#dotenv 라이브러리 안에 있는 load_dotenv 함수를 불러온다
load_dotenv()
WEATHER_API_KEY = os.getenv("OPEN_WEATHER_API")
#.env 안에서 OPEN_WEATHER_API 라는 이름으로 저장된 API 키를 꺼낸다.
#환경 변수 (os.getenv()) :
    #운영체제가 관리하는 키-값 저장소에서 값을 가져오는 것.
    #코드 내부에 비밀번호나 API 키를 직접 적지 않기 위해 사용함.

if not WEATHER_API_KEY :
    print('API 키가 없습니다')
    exit()
else :
    print('API 키가 설정되었습니다')

import requests
#HTTP 요청을 보내기 위한 모듈 requests 를 불러온다

def get_current_weather( lat, lon, units='metric' ) :
    # lat : 경도
    # lon : 위도
    # units='metric' :사용자가 units 값을 넘기지 않으면
    #                 자동으로 "metric"(섭씨 기준)으로 설정된다.
                      #즉, 기본값을 지정한 것.

    url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units={units}'
    print(url)
    response = requests.get(url)
    #이 URL 로 실제 HTTP 요청을 보낸다
#requests.get() :URL로 HTTP요청을 보내서 인터넷에서 데이터를 가져오는 함수
    if response.status_code != 200 :
        #status code 200 = 정상 응답
        print("api 요청에 정상 응답을 받지 못했습니다")
        return
    data = response.json()
    #받아온 데이터를 JSON → 파이썬 딕셔너리 형태로 변환한다
    city_name = data.get("name", "알 수 없음")
    #도시 이름을 JSON에서 꺼낸다. 없으면 "알 수 없음"
    weather_description = data['weather'][0]['description']
    #data['weather'] : weather"라는 키에 해당하는 값
    #[0] : 리스트의 첫 번째 요소를 가져온다는 뜻.
    #['description'] :첫 번째 요소(딕셔너리) 안에서 
    #                 "description"이라는 키의 값을 가져온다는 의미.
    #날씨 설명(맑음, 흐림 등)을 꺼낸다
    temperature =  data['main']['temp']
    #main 데이터 안에서 temp 값을 꺼내서 temperature 변수에 넣어라
    temp_feels_like = data["main"]["feels_like"]#체감온도
    #main 안에서 feels_like 값을 가져와 temp_feels_like 변수에 넣어라
    humidity = data['main']['humidity']# 
    #main 안의 humidity 값(습도)을 꺼내 humidity 변수에 저장하라
#data :OpenWeather API가 반환한 JSON전체를 파이썬 딕셔너리로 바꾼 객체
#data['main'] :날씨의 핵심수치(기온/체감/습도/압력 등)가 들어 있는 딕셔너리
#data['main'] : 날씨의 핵심 수치들이 들어 있는 main 섹션을 가져온다
#['temp'] → 그 안에서 현재 기온(temp)을 꺼낸다.
    weather_info = {
        '위치' : city_name,
        '날씨' : weather_description,
        '기온' : temperature,
        '체감온도' : temp_feels_like,
        '단위' : '섭씨' if units == 'metric' else '화씨',
        '습도' : humidity
    }
    return weather_info

print('-'*30)
latitude = 37.5665                  #경도
longitude = 126.9780                #위도
result = get_current_weather(latitude,longitude)
print(result)

result = get_current_weather(35.8312035,127.1345598)
print(result)