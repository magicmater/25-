# NaverMailSender을 이용해서 메일 보내기 실습

# conda create -n email python -y
# conda activate email
# pip install python-dotenv

import os
from dotenv import load_dotenv
# 우리가 작성한 .py 파일에서 class 가져오기
from naver_mail_sender import NaverMailSender
# .env 파일에서 NAVER_SMTP_ID, NAVER_APP_PW 로드
load_dotenv()

if __name__ == "__main__" :
    # 네이버 계정 정보 로드
    sender_email = os.getenv("NAVER_SMTP_ID")
    sender_passwd = os.getenv("NAVER_APP_PW")
    # 환경변수(.env)에 ID/PW 설정이 있는지 확인
    if not sender_email or not sender_passwd :
        print("오류 : naver 계정 혹은 앱 비번 설정이 잘못되었습니다")
        exit()
    sender = NaverMailSender(sender_email,sender_passwd)
    reciver_email = "magicmater@naver.com"
    email_subject = "[python 실습] 자동 메일 발송 테스트"
    email_body = "안녕하세요!!\npython으로 작성한 이메일입니다"
    sender.send_mail(reciver_email,email_subject,email_body)
