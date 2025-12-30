import os
from dotenv import load_dotenv
from gmail_mail_sender import GMailSender
load_dotenv()

if __name__=="__main__":
    sender_email = os.getenv("GMAIL_SMTP_ID")
    sender_passwd = os.getenv("GMAIL_APP_PW")
    if not sender_email or not sender_passwd :
        print("오류")
        exit()
    sender = GMailSender(sender_email,sender_passwd)        
    reciver_email= ""
    email_subject = ""
    email_body= """<html>
    <head></head>
    <body> 내용 </body>
    </html>
    """
    sender.send_mail(reciver_email,email_subject,email_body)