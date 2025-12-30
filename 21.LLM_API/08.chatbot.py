# 08.chatbot.py

# 질문이 날씨에 관련된 것인가?
# 아니다 -> 질문에 대한 답변
# 맞다 -> 위치 정보가 질문에 있는가?
#         -> 없다 -> 질문에 위치 정보가 없습니다 -> 요청
#         -> 있다 -> 날씨 정보 조회
# 날씨 정보와, 질문을 바탕으로 답변 

# 이 코드는 Gemini LLM과 OpenWeather API를 결합해서, 
# 사용자의 질문이 날씨 관련인지 먼저 LLM에게 분류시키고,
# 날씨 관련이라면 다시 LLM에게 질문 속에서 도시 이름을 영어로 추출하게 한 뒤
# 그 도시명을 이용해 OpenWeather 현재 날씨 API를 호출해 데이터를 가져오고,
# 이후에는 질문 내용과 날씨 데이터를 기반으로 다시 LLM에게
# 자연스러운 최종 답변을 생성하게 하려는 ‘날씨 대화 어시스턴트’의 뼈대를 
# 구성하고 있으며, 현재는 질문 분류·도시 추출·날씨 호출 함수까지 준비했고
# 최종 답변 생성 로직만 남아 있는 상태입니다.


import os                  #os: 환경변수 접근을 위한 표준 모듈
from dotenv import load_dotenv
import google.generativeai as genai
load_dotenv()
#.env 파일에 있는 환경변수를 현재 프로세스 환경에 로딩

GEMINI_API_KEY = os.getenv("GEMINI_API")
WEATHER_API_KEY = os.getenv("OPEN_WEATHER_API")

if not GEMINI_API_KEY or not WEATHER_API_KEY :
    print(".env 파일에서 API키를 로드하지 못했습니다")
    exit()

try :
    genai.configure(api_key=GEMINI_API_KEY)
    #Gemini 라이브러리에 API 키를 설정하고
    gemini_model = genai.GenerativeModel('gemini-2.5-flash')
    #gemini-2.5-flash' 모델 객체를 만든다
except Exception as e:
    print("gemini 모델 생성중 오류 발생\n",e)
    exit()
    #이 키로 Gemini에 접속하겠다고 설정하고,
    #이 키를 사용하는 ‘gemini-2.5-flash’ 모델을 하나 만든다.
    #혹시 중간에 문제 생기면 에러 찍고 프로그램을 종료한다.”

'''
try :
    prompt = '안녕, 오늘도 잘 부탁해'
    response = gemini_model.generate_content(prompt)
    print(response.text.strip())
except Exception as e:
    print("gemini api 호출에 오류 발생\n",e)
'''

# LLM에 질문을 보내는 함수
def call_gemini_api( prompt ):
        #프롬프트를 받아 Gemini API를 호출하는 함수를 정의한다.
    try :
        response = gemini_model.generate_content(prompt)
    #Gemini 모델에게 실제 프롬프트를 전달해 답변을 생성하도록 요청한다.
#gemini_model.generate_content(prompt) :
#실제 Gemini에게 “이 프롬프트 읽고 답변 만들어줘” 라고 요청하는 함수
#반환값은 AI가 생성한 내용이 담긴 응답 객체
        return response.text.strip()
    #응답 객체에서 텍스트만 가져오고, 앞뒤 공백을 제거한 후 반환한다
    #response.text : Gemini가 생성한 텍스트 부분
    #.strip() : 앞뒤 공백 제거하여 깔끔하게 반환
    except Exception as e:
        print("gemini api 호출에 오류 발생\n",e)
        return None
# 질문이 날씨와 관계가 있는가?
from string import Template
#string 모듈 속의 Template 클래스를 현재 파일로 가져온다

#string 모듈 안에는 문자열 템플릿 기능을 제공하는 Template 클래스가 있음
#문자열 템플릿 기능을 사용하기 위해 Template 클래스를 현재 코드로 가져온다
# 
#string.Template:
#문자열 안에 $user_question 같이 변수 자리를 표시해두고,
#.substitute(user_question=query)로 실제 값 넣어서 완성된 문자열 생성.

def is_weather_related( query ) :
#사용자의 질문이 날씨와 관련 있는지 판단하는 함수 정의
#   “query를 받아서 날씨 질문인지 판단해줄게.”
    ''' 제로 샷
    다음 질문이 날씨와 관련되어있어? 

    질문 : $user_question

    Yes, No로 대답해줘
    '''

    ''' 원샷
    Q: "오늘 날씨 어때?"
    A: "Yes"

    Q: $user_question
    A:
    '''
#prompt = Template(''' ... ''')
#설명:
#prompt = Template(''' ... ''') 는 여러 줄짜리 템플릿문자열을 
#Template 객체를 만들고 있는데
#안에 들어가는 문자열이 여러 줄이기 때문에 ''' 로 감싼 것
#컴퓨터가 읽지 않는 주석이 아니라 그대로 문자열로 저장됨
#Gemini에 전달할 프롬프트를 Template 형태로 작성한다.
#Q/A 형식으로 여러 예시를 넣어서 날씨 관련 질문은 Yes,그 외는 No라고 학습
#$user_question 부분에 실제 질문이 들어간다.

    prompt = Template('''
    
Q: "오늘 날씨 어때?"
A: "Yes"

Q: "내일 비가 올까?"
A: "Yes"

Q: "서울 기온이 궁금해"
A: "Yes"

Q: "오늘 뉴욕에서 좋은 레스토랑을 추천해줄 수 있나요?"
A: "No"

Q: "다음주 서울에서 열리는 콘서트 정보를 알고 싶어요"
A: "No"

Q: "파이썬 기본 문법을 정리해줘"
A: "No:

Q: $user_question
A:
''')
    answer = call_gemini_api(prompt.substitute(user_question=query))
    #템플릿 안의 $user_question 자리에 실제 query 내용을 집어넣는다.
    #그렇게 완성된 프롬프트를 call_gemini_api() 함수에 전달
    #Gemini가 생성한 응답 텍스트를 받아서 answer 변수에 저장

#prompt.substitute(...) :
#   Template 객체에서 $user_question 자리에 실제 문자열을 삽입하는 기능
#   "Q: $user_question" → "Q: 오늘 비오나?" 처럼 자동 교체
#call_gemini_api() :
#   Gemini API에 프롬프트를 보내고,Gemini가 만든 텍스트만 반환하는 함수
#answer :
    #Gemini가 Yes / No 로 판단해서 돌려준 값이 들어가는 변수

#prompt.substitute(user_question=query) :
#   Template 문자열 내부의 $user_question 을
#   query 값으로 교체한 새 문자열을 만든다.    
#call_gemini_api( ... ) :
#   완성된 프롬프트를 Gemini API에 보내고, 생성된 답변 텍스트를 받아온다.

    print(answer)
    return answer

# 질문에서 도시이름을 추출하는 함수
# 문자열 정보를 처리하는것이 아닌, LLM에게 물어봅니다
def extract_city_name ( query ) :
    prompt = Template('''
    다음 문장에서 지역 정보가 있으면 해당 지역의 도시 이름을 추출해 주세요
    추출한 도시 이름은 영어로 작성해 주세요
    만약에 문장에 도시 이름이 없다면 'none'이라고 답변하세요

    문장 : $user_question
    도시이름 : 
''')
    city_name = call_gemini_api(prompt.substitute(user_question=query))
#템플릿 안에 query 내용을 삽입해 완성된 프롬프트를 Gemini에게 보내고,
#Gemini가 추출한 도시 이름을 city_name 변수에 저장한다.
    # Template / substitute
            #$user_question 부분을 실제 query로 교체해준다.
            #예: "내일 서울 날씨 알려줘"
            #→ "문장: 내일 서울 날씨 알려줘"
    if city_name.lower() == 'none' :
        #Gemini의 답변이 "none"(대소문자 무관)이면 도시가 없다고 판단한다.
    # .lower()
            #문자열을 모두 소문자로 변환
            #"None", "NONE", "none" 전부 동일하게 처리하기 위해 사용
        print('질문에 도시 이름이 없습니다')
        return None
    else :
        print('추출된 도시 이름 : ', city_name)
        return city_name

# 도시 이름으로 날씨 정보 가져오기
import requests
def get_weather_by_city_name( city_name ) :
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={WEATHER_API_KEY}&units=metric&lang=kr"
    try :
        response = requests.get(url)
        #위에서 만든 URL로 실제 API 요청을 보낸다
        response.raise_for_status()
#response.raise_for_status()
    #상태코드 200이 아닐 경우 자동으로 오류(Exception)를 발생시키는 기능
    #404 / 401 / 500 등의 오류를 바로 잡아냄
    #도시 이름이 잘못됐거나 API 키가 틀린 경우 즉시 except로 이동
    #“응답 상태가 괜찮은지 확인해볼게. 이상하면 바로 오류를 낼게.”
        return response.json()
    #API가 보내준 JSON 문자열을 파이썬 dict 형태로 변환하는 메서드
    except Exception as e :
        print("날씨 요청에 오류 발생")
        return None

# 날씨 정보와, 원래 질문을 같이 보내고, 최종 답변 생성
def create_final_answer( user_query, weather_data ):
    summary = (
        
    )

query_list = [
    '오늘 서울 날씨 어때?',
    '내일 우산 챙겨야 할까?',
    '오늘 저녁에 한강에서 자전거 타기 좋을까?'
]
for query in query_list :
    print(f"질문 : {query}")
    if is_weather_related(query) == 'Yes' :
    #is_weather_related(query)
            #Gemini에게 “이 질문 날씨 관련인가?”를 물어보는 함수
            #Yes / No 로 판단
            #Yes면 날씨 흐름으로 진입.
        print('날씨에 관련된 질문입니다')
        # 날씨 정보 가져오기
        # -> 질문에 위치 정보가 있는가?
        city_name = extract_city_name(query)
        #extract_city_name(query)
            #문장에서 도시 이름을 영어로 뽑아주는 
            #city_name 변수에 저장
            #없으면 None 반환
        if not city_name :
            print('위치 정보가 필요합니다')
            # 사용자에게 위치 정보를 입력 받기
        else :
            # city_name으로 날씨 정보 api 호출하기
            pass
    else :
        print('날씨에 관련된 질문이 아닙니다')
        # 질문에 대한 LLM의 답변 요청
    print('-'*30)