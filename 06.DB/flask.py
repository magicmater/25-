from service.user import join

name, uID, pw, email = '이젠2', 'ezen2', '1234', 'ezen2@ezen.com'
result = join(name,uID, pw, email)
if result :
    print('회원가입이 진행되었습니다')
else :
    print('회원가입이 실패했습니다')