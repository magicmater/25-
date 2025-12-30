#이 코드는 Gmail SMTP 서버에 보안 연결을 한 뒤 로그인하고,
#  EmailMessage로 만든 이메일을 전송하며, 
#  성공·실패를 True/False로 알려주는 완전한 메일 발송 클래스입니다.

import smtplib
from email.message import EmailMessage

class GMailSender :
    SMTP_SERVER = "smtp.gmail.com"
    #메일을 보낼 서버 주소는 smtp.gmail.com입니다
    SMTP_PORT   = 587
    #Gmail SMTP에 보안 연결할 때 587 포트를 사용합니다

    def __init__(self, sender_id, sender_pw):
        #객체가 생성될 때 Gmail 아이디와 앱 비밀번호를 입력받는다.
#init(): 클래스의 생성자이며 객체가 만들어질 때 한번 자동 실행되는 초기화 함수
#self :생성된 객체 자기 자신을 가리키는 키워드.
                    #self.sender_id → 객체 내부 변수
                    #sender_id → 외부에서 전달받는 값      

#클래스 객체가 생성될 때 자동으로 실행되는 생성자 함수이고,
#이 생성자는 메일 발송에 필요한 아이디와 비밀번호(앱 비밀번호)를 입력받는다.

        self.sender_id = sender_id#넘겨받은 Gmail주소를 객체내부변수에 저장
        self.sender_pw = sender_pw#넘겨받은 앱 비밀번호를 객체 내부에 저장
    
    # 이메일 받을 사람·제목·내용을 입력받아 메일을 실제로 보내는 함수
    def send_mail (self, reciver_email, subject, body ) :
        # 이메일 발송시 내용 -> EmailMessage 객체
        msg = EmailMessage()#메일 본문과 제목을 담을 틀을 하나 준비합니다
        msg.set_content(body, subtype="html")#메일 본문을 HTML으로 설정
        msg["Subject"] = subject #메일 제목을 설정
        msg["From"] = self.sender_id
        #보내는 사람 주소를 내가 가진 Gmail 계정으로 설정
        msg["To"] = reciver_email
        try :
            with smtplib.SMTP(self.SMTP_SERVER, self.SMTP_PORT) as server :
                # TLS 보안연결 (Gmail SMTP 서버에 연결합니다)
                server.starttls() #TLS 보안 연결로 전환
                server.login(self.sender_id, self.sender_pw)#Gmail 로그인
                server.send_message(msg)#준비한 메일을 서버를 통해 전송
            print("메일 발송 성공")
            return True
        except Exception as e :
            print(e)
            return False
