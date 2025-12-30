import smtplib
from email.message import EmailMessage

class NaverMailSender :
    SMTP_SERVER :"smtp.naver.com"
    SMTP_PORT = 587

    def __init__(self, sender_id,sender_pw):
        self.sender_id = sender_id
        self.sender_pw = sender_pw
    def send_mail(self,reciver_email, subject, body):
        msg = EmailMessage()
        msg.set_content(body)
        msg["Subject"] = subject
        msg["From"] = self.sender_id
        msg["To"] = reciver_email
        try : 
            with smtplib.SMTP(self.SMTP_SERVER,self.SMTP_PORT) as server :
                server.starttls
                server.login(self.sender_id,self.sender_pw)
                server.send_message(msg)
            print("메일발송성공")
            return True
        except Exception as e :
            print(e)
            return False
            
