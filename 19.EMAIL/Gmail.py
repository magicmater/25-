import os
from dotenv import load_dotenv
from gmail_mail_sender import GMailSender
load_dotenv()

if __name__ == "__main__" :
    sender_email = os.getenv("GMAIL_SMTP_ID")
    sender_passwd = os.getenv("GMAIL_APP_PW")
    if not sender_email or not sender_passwd :
        print("오류 : Gmail 계정 혹은 앱 비번 설정이 잘못되었습니다")
        exit()
    sender = GMailSender(sender_email,sender_passwd)
    # 받을 사람의 이메일 주소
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
