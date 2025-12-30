#Up Down 게임
#게임진행에 필요한 함수들 선언
import random

def main() : 
    #게임 메인 함수
    print("Up Down 게임을 시작합니다")
    while True :
        userInput = input("게임을 진행하시겟습니까? [y/n]")
        if userInput.strip().lower() == "n" :
            print("게임 종료를 선택하셨습니다")
            return                  # 함수를 종료
                                    #break : 반복문이 이중 이상일 경우에는 해당 반복문만 종료
                                    #exit() : 프로그램을 종료            
        else : 
            print("게임 진행을 선택하셨습니다")
            #1~100 사이의 랜덤한 정수 생성
            answer = random.randint(1,100)
            print("생성된 정답: ",answer)
            print("게임을 진행합니다")
            life = int(5)
            while True:
                print("남은기회 : ",life)
                print("1에서 100사이의 정수를 입력하세요")
                userInput = input()
                if userInput == None or userInput.strip() =="" : 
                    continue
                print("입력값 :", userInput)

                try : 
                    userInput=int(userInput)
                except ValueError as e :
                    print("정수변환이 불가능한 자료가 입력되었습니다")
                    continue
                except InterruptedError as e :
                    if( userInput < 1 or userInput > 100 ) :
                        print("1에서 100까지 숫자를 입력하세요")
                        continue
                except Exception as e :
                    print("예외가 발생했습니다")
                    print(e)
                print("사용자 입력 : ",userInput )
                if(answer == userInput):
                    print("정답입니다")
                    break
                else :
                    life-=1
                    if(life==0) :
                        print("모든기회를 소진하였습니다")
                        break
                    else :
                        if userInput < answer :
                            print("Up!")
                        elif  userInput > answer :
                            print("Down")
                


if __name__=="__main__" :
    main()