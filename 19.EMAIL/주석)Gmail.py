#이 코드는 환경변수에서 Gmail 계정 정보를 안전하게 불러온 뒤,
#  GMailSender 객체를 생성하여 수신자·제목·HTML 본문을 설정하고,
#  send_mail 함수로 실제 Gmail SMTP 서버를 통해 자동 메일을 보내는
#  전체 흐름을 구현한 메인 실행 스크립트입니다.


import os
#운영체제와 관련된 기능을 사용하기 위해 os 모듈을 불러옵니다
from dotenv import load_dotenv
#.env 파일에 있는 내용을 불러오기 위한 load_dotenv를 가져온다
from gmail_mail_sender import GMailSender
#Gmail 메일 전송 기능을 담아둔 형님이 만든 GMailSender 클래스를 가져온다.
load_dotenv()
#load_dotenv() : .env 파일을 읽어서 환경변수로 등록하는 함수

if __name__ == "__main__" :
    #이 파일이 직접 실행될 때만 아래 코드를 실행하겠다는 뜻.
    
    sender_email = os.getenv("GMAIL_SMTP_ID")
    #.env에 저장된 Gmail SMTP 계정 아이디를 가져온다.
    sender_passwd = os.getenv("GMAIL_APP_PW")
    #.env에 저장된 Gmail 앱 비밀번호를 가져온다.
    if not sender_email or not sender_passwd :
        print("오류 : Gmail 계정 혹은 앱 비번 설정이 잘못되었습니다")
        exit()
    sender = GMailSender(sender_email,sender_passwd)
    #Gmail 계정과 앱 비밀번호를 가진 GMailSender 객체를 만든다.
    
    reciver_email = "magicmater3@gmail.com"
    email_subject = "[python 실습] 자동 메일 발송 테스트"
    email_body = """<html>
    <head></head>
    <body>
        <h3>안녕하세요!!</h3>
        <hr>
        <p>
            <b>python</b>으로 작성한 이메일입니다<br>
            <span style="color:green">
                html 태그가 잘 적용되나요?
            </span>
        </p>
    </body>
</html>
"""
    sender.send_mail(reciver_email,email_subject,email_body)
    #앞에서 만든 sender 객체를 사용해 실제 메일을 전송한다.
    #내부적으로 SMTP 서버 연결 → TLS 보안 → 로그인 → 메일 전송을 수행한다.
