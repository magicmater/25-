# 09.chatbot_json.py

# 프롬프트에, 출력에 대한 지시를 추가
# json으로 답변 받기

# 날씨정보가 필요한가? / 지역정보가 있는가?
# 동시에 체크하는 함수로 리팩토링

import os
from dotenv import load_dotenv
import google.generativeai as genai
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API")
WEATHER_API_KEY = os.getenv("OPEN_WEATHER_API")
LLM_MODEL = os.getenv("LLM_MODEL")

if not GEMINI_API_KEY or not WEATHER_API_KEY :
    print(".env 파일에서 API키를 로드하지 못했습니다")
    exit()

try :
    genai.configure(api_key=GEMINI_API_KEY)
    gemini_model = genai.GenerativeModel(LLM_MODEL)
except Exception as e:
    print("gemini 모델 생성중 오류 발생\n",e)
    exit()

# LLM에 질문을 보내는 함수
def call_gemini_api( prompt ):
    try :
        response = gemini_model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print("gemini api 호출에 오류 발생\n",e)
        return None

from string import Template
import json

# 날씨 정보가 필요한 질문인가 / 지역 정보가 있는가
def analyze_query_with_llm ( query ) :
    # JSON 출력을 유도하는 프롬프트
    prompt = Template('''
    Analyze the user's input to extract information for a weather service API.
Follow these steps to generate the JSON output:

1. **Analyze Intent (is_weather_related):**
   - Determine if the user's sentence is asking about weather, temperature, forecast, rain, snow, or atmospheric conditions.
   - Set "is_weather_related" to true if relevant, otherwise false.

2. **Extract and Infer Location (city_name):**
   - Identify any geographical information in the sentence.
   - **Crucial:** The OpenWeatherMap API requires a specific city name.
   - If a specific city is mentioned, translate it to English.
   - If a **country, state, province, or broad region** is mentioned (e.g., "Korea", "Texas", "Europe"), **infer the most representative major city or capital** for that region (e.g., "Korea" -> "Seoul", "Texas" -> "Houston", "Japan" -> "Tokyo").
   - If no location is found, set "city_name" to null.

3. **Output Format:**
   - Return only a valid JSON object. Do not include markdown formatting or explanations.

Input Sentence: "$user_question"

Expected JSON Structure:
{
  "is_weather_related": boolean,
  "city_name": "string (English City Name) or null"
}
''')
    # json 응답을 강제하기 위한 설정
    try :
        generation_config = {"response_mime_type": "application/json"}
        response = gemini_model.generate_content(prompt.substitute(user_question=query), generation_config=generation_config)
        response_text = response.text.strip()
        # JSON 파싱
        result_json = json.loads(response_text)
        # 데이터 검증 (필수 키 확인)
        if "is_weather_related" not in result_json or "city_name" not in result_json:
            print("JSON 형식이 올바르지 않습니다: 필수 키 누락")
            return None
            
        return result_json
    except json.JSONDecodeError :
        print("LLM 응답을 JSON으로 변환하는데 실패했습니다.")
        print(f"응답 내용: {response_text}")
        return None
    except Exception as e :
        print("질문 분석 중 오류 발생:", e)
        return None

# 도시 이름으로 날씨 정보 가져오기
import requests
def get_weather_by_city_name( city_name ) :
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={WEATHER_API_KEY}&units=metric&lang=kr"
    try :
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except Exception as e :
        print("날씨 요청에 오류 발생")
        return None

# 날씨 정보와, 원래 질문을 같이 보내서, 최종 답변 생성
def create_final_answer( uer_query, weather_data ) :
    summary = (
        f"도시: {weather_data['name']}, "
        f"날씨: {weather_data['weather'][0]['description']}, "
        f"현재 온도: {weather_data['main']['temp']}°C, "
        f"체감 온도: {weather_data['main']['feels_like']}°C"
    )
    prompt = f'''
    사용자의 질문 : "{uer_query}"
    현재 날씨 정보 : "{summary}"

    날씨 정보를 바탕으로 사용자의 질문에, 자연스럽고 도움이 될만한 답변을 생성하세요
    답변은 한국어로 하세요
'''
    return call_gemini_api(prompt)

'''
query_list = [
    '오늘 점심 메뉴 추천해줘'
]
for query in query_list :
    print(f"질문 : {query}")
    if is_weather_related(query) == 'Yes' :
        print('날씨에 관련된 질문입니다')
        # 날씨 정보 가져오기
        # -> 질문에 위치 정보가 있는가?
        city_name = extract_city_name(query)
        print(city_name)
        if not city_name or city_name is None :
            print('위치 정보가 필요합니다')
            print('도시 이름을 영문으로 입력하세요')
            city_name = input()
            if not city_name or len(city_name) < 0 :
                print('잘못입력하셨습니다')
                exit()
        # city_name으로 날씨 정보 api 호출하기
        weather_data = get_weather_by_city_name(city_name)
        answer = create_final_answer(query,weather_data)
        print(answer)
    else :
        print('날씨에 관련된 질문이 아닙니다')
        # 질문에 대한 LLM의 답변 요청
        answer = call_gemini_api(query)
        print(answer)
    print('-'*30)
'''

def main() :
    user_query = input('안녕하세요, 무엇이 궁금하신가요?\n')
    if not user_query :
        print('잘못 입력하셨습니다')
    else :
        analysis_result = analyze_query_with_llm(user_query)
        is_related = analysis_result.get("is_weather_related", False)
        city_name = analysis_result.get("city_name")

        if is_related :
            print('날씨에 관련된 질문입니다')
            # 날씨 정보 가져오기
            # -> 질문에 위치 정보가 있는가?
            if not city_name :
                print('위치 정보가 필요합니다')
                print('도시 이름을 영문으로 입력하세요')
                city_name = input()
                if not city_name or len(city_name) < 0 :
                    print('잘못입력하셨습니다')
                    exit()
            # city_name으로 날씨 정보 api 호출하기
            weather_data = get_weather_by_city_name(city_name)
            answer = create_final_answer(user_query,weather_data)
            print(answer)
        else :
            print('날씨에 관련된 질문이 아닙니다')
            # 질문에 대한 LLM의 답변 요청
            answer = call_gemini_api(user_query)
            print(answer)
        print('-'*30)

if __name__ == '__main__' :
    main()