import smtplib
from email.message import EmailMessage

class GMailSender :
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT   = 587
    # 메일 발송 권한이 있는 네이버 계정과 앱 비번
    def __init__(self, sender_id, sender_pw):
        self.sender_id = sender_id
        self.sender_pw = sender_pw
    # 이메일 발송 메소드
    def send_mail (self, reciver_email, subject, body ) :
        #self: 지금 만들어진 그 객체 자신,이 메서드를 실행하고 있는 그 객체
        # 이메일 발송시 내용 -> EmailMessage 객체
        msg = EmailMessage()
        # 내용이 html 태그일 경우 명시
        msg.set_content(body, subtype="html")
        msg["Subject"] = subject
        msg["From"] = self.sender_id
        msg["To"] = reciver_email
        try :
            with smtplib.SMTP(self.SMTP_SERVER, self.SMTP_PORT) as server :
                # TLS 보안연결 시작
                server.starttls()
                server.login(self.sender_id, self.sender_pw)
                server.send_message(msg)
            print("메일 발송 성공")
            return True
        except Exception as e :
            print(e)
            return False
