import os
import sys
import json
import requests
from string import Template
from dotenv import load_dotenv
import google.generativeai as genai

# ==========================================
# 1. 환경 설정 및 초기화
# ==========================================

# .env 파일에서 환경 변수를 불러옵니다. (API 키 보안을 위해 필수입니다)
load_dotenv()

# 환경 변수에서 API 키와 모델 설정을 가져옵니다.
GEMINI_API_KEY = os.getenv("GEMINI_API")
WEATHER_API_KEY = os.getenv("OPEN_WEATHER_API")
LLM_MODEL_NAME = os.getenv("LLM_MODEL")

# API 키가 제대로 로드되었는지 확인합니다. 없다면 프로그램을 종료합니다.
if not GEMINI_API_KEY or not WEATHER_API_KEY:
    print("❌ 오류: .env 파일에서 API 키를 찾을 수 없습니다.")
    sys.exit() # 프로그램 강제 종료

# Gemini 모델을 설정합니다.
try:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(LLM_MODEL_NAME)
except Exception as e:
    print(f"❌ Gemini 모델 설정 중 오류 발생: {e}")
    sys.exit()


# ==========================================
# 2. 핵심 기능 함수 (Functions)
# ==========================================

def get_llm_response(prompt_text):
    """
    단순한 텍스트 답변을 얻기 위해 LLM을 호출하는 함수입니다.
    """
    try:
        response = model.generate_content(prompt_text)
        return response.text.strip()
    except Exception as e:
        print(f"⚠️ LLM 호출 중 오류 발생: {e}")
        return "죄송합니다. 답변을 생성하는 데 문제가 발생했습니다."


def analyze_intent_and_location(user_input):
    """
    사용자의 질문을 분석하여 두 가지 정보를 JSON으로 추출합니다.
    1. is_weather_related: 날씨 관련 질문인지 (True/False)
    2. city_name: 날씨 API 검색에 사용할 영어 도시 이름 (없으면 null)
    """
    
    # LLM에게 역할을 부여하는 프롬프트입니다.
    # 정확한 JSON 출력을 위해 단계별로 지시합니다.
    prompt_template = Template('''
    You are an AI assistant that analyzes user queries for a weather service.
    
    Step 1: Analyze if the user is asking about weather (temperature, rain, forecast, etc.).
            Set "is_weather_related" to true or false.
            
    Step 2: Extract the location.
            - If a specific city is mentioned, translate it to English.
            - If a country or region (e.g., "Korea") is mentioned, infer the capital city (e.g., "Seoul").
            - If no location is found, set "city_name" to null.
            
    Step 3: Output ONLY a valid JSON object.
    
    User Input: "$question"
    
    Expected JSON Format:
    {
      "is_weather_related": boolean,
      "city_name": "string (English City Name) or null"
    }
    ''')
    
    final_prompt = prompt_template.substitute(question=user_input)

    try:
        # Gemini에게 결과를 무조건 JSON 형식으로 달라고 설정합니다.
        # 이렇게 하면 문자열 파싱을 따로 할 필요가 없어 매우 편리합니다.
        config = {"response_mime_type": "application/json"}
        
        response = model.generate_content(final_prompt, generation_config=config)
        
        # 텍스트로 된 JSON을 파이썬의 딕셔너리(dict) 형태로 변환합니다.
        result_dict = json.loads(response.text)
        return result_dict

    except Exception as e:
        print(f"⚠️ 질문 분석 중 오류 발생: {e}")
        return None


def get_weather_data(city_name):
    """
    OpenWeatherMap API를 사용하여 특정 도시의 날씨 정보를 가져옵니다.
    """
    # API 요청 주소 생성 (섭씨 온도: units=metric, 한국어: lang=kr)
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={WEATHER_API_KEY}&units=metric&lang=kr"
    
    try:
        response = requests.get(url)
        
        # 404(도시 없음) 같은 에러가 발생했는지 확인합니다.
        if response.status_code != 200:
            return None
            
        return response.json() # 결과를 딕셔너리로 반환
    except Exception as e:
        print(f"⚠️ 날씨 API 요청 실패: {e}")
        return None


def generate_weather_answer(user_input, weather_data):
    """
    날씨 데이터와 사용자의 원래 질문을 합쳐서, 자연스러운 최종 답변을 만듭니다.
    """
    # 날씨 데이터에서 필요한 정보만 뽑아서 요약 문장을 만듭니다.
    weather_summary = (
        f"도시: {weather_data['name']}, "
        f"날씨: {weather_data['weather'][0]['description']}, "
        f"기온: {weather_data['main']['temp']}°C, "
        f"체감온도: {weather_data['main']['feels_like']}°C"
    )

    prompt = f'''
    [상황]
    사용자가 질문을 했고, 그에 맞는 날씨 정보를 찾았습니다.
    이 정보를 바탕으로 사용자에게 도움이 되는 자연스러운 답변을 한국어로 작성해주세요.
    
    [사용자 질문]
    "{user_input}"
    
    [날씨 정보]
    {weather_summary}
    
    [답변 가이드]
    - 날씨 정보를 그대로 나열하지 말고 대화하듯이 말하세요.
    - 날씨에 맞는 옷차림이나 활동을 추천해주면 더 좋습니다.
    '''
    
    return get_llm_response(prompt)


# ==========================================
# 3. 메인 실행 로직 (Main)
# ==========================================

def main():
    print("\n🌤️ 날씨 챗봇이 실행되었습니다. (종료하려면 'exit' 입력)")
    
    while True:
        # 1. 사용자 입력 받기
        user_input = input("\n무엇이 궁금하신가요? > ")
        
        # 입력값이 없거나 종료 명령이면 루프 탈출
        if not user_input:
            print("입력된 내용이 없습니다.")
            continue
        if user_input.lower() == 'exit':
            print("프로그램을 종료합니다.")
            break

        # 2. 질문 분석 (날씨 질문인지? 지역은 어디인지?)
        print("...질문을 분석하고 있습니다...")
        analysis_result = analyze_intent_and_location(user_input)
        
        if not analysis_result:
            print("죄송합니다. 질문을 이해하지 못했습니다.")
            continue

        is_weather = analysis_result.get("is_weather_related", False)
        city_name = analysis_result.get("city_name")

        # 3. 분석 결과에 따른 분기 처리
        if is_weather:
            print(f"👉 날씨 관련 질문입니다. (감지된 도시: {city_name})")
            
            # 도시 정보가 없다면 사용자에게 다시 물어봅니다.
            if not city_name:
                print("🤔 어느 지역의 날씨가 궁금하신가요? 도시 이름을 영문으로 입력해주세요 (예: Seoul).")
                city_name = input("도시 입력 > ")
            
            # 날씨 API 호출
            weather_data = get_weather_data(city_name)
            
            if weather_data:
                # 날씨 정보를 바탕으로 답변 생성
                final_answer = generate_weather_answer(user_input, weather_data)
                print(f"\n🤖 챗봇: {final_answer}")
            else:
                print(f"❌ '{city_name}'에 대한 날씨 정보를 찾을 수 없습니다.")
        
        else:
            # 날씨와 관련 없는 질문은 바로 LLM에게 전달
            print("👉 일반 질문입니다.")
            answer = get_llm_response(user_input)
            print(f"\n🤖 챗봇: {answer}")

# 이 파일이 직접 실행될 때만 main() 함수를 호출합니다.
if __name__ == '__main__':
    main()