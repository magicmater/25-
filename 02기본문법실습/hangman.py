import random

words = [
    "apple", "banana", "orange",
    "computer", "python", "java",
    "music", "book", "game"
]

def draw_hangman(step):
    stages = [
        """
        +---+
        |   |
        |
        |
        |
        |
        =========
        """,
        """
        +---+
        |   |
        |   O
        |
        |
        |
        =========
        """,
        """
        +---+
        |   |
        |   O
        |   |
        |
        |
        =========
        """,
        """
        +---+
        |   |
        |   O
        |   |\\
        |
        |
        =========
        """,
        """
        +---+
        |   |
        |   O
        |  /|\\
        |
        |
        =========
        """,
        """
        +---+
        |   |
        |   O
        |  /|\\
        |    \\
        |
        =========
        """,
        """
        +---+
        |   |
        |   O
        |  /|\\
        |  / \\
        |
        =========
        """,
    ]
    print(stages[step])

def displayWords(word, guessed_letters) :
    # word : 맞춰야 할 단어
    # guessed_letters : 유저가 추측한 알파벳 리스트
    # 화면에 표시할 문자열 초기화
    display = ""
    for letter in word: # 단어의 각 글자를 확인
        # 정답의 글자가, 유저가 추측한 알파벳 목록에 있으면
        if letter in guessed_letters : 
            # 해당 글자를 표시
            display += letter + " "
        else :
            # 없으면, 밑줄만 표시
            display += "_ "
    return display.strip()

def getGuess() :
    # 사용자로부터 알파벳 하나를 입력받습니다
    while True :
        guess = input("알파벳 하나를 입력하세요")
        guess = guess.strip().lower()
        if len(guess) != 1 :
            print("한글자만 입력하세요")
            continue
        if not guess.isalpha() :
            print("알파벳을 입력하세요")
            continue
        return guess

def playGame() :
    # 랜덤하게 단어 선택
    word = random.choice(words)
    # 사용자가 입력한 알파벳을 저장할 리스트 선언
    guessed_letters = []
    # 행맨 스텝 7단계 -> 0~6
    MAX_STEP = 6
    # 틀린 횟수
    wrong_guesses = 0
    print(f"단어 길이 : {len(word)}글자")
    while wrong_guesses < MAX_STEP :
        # 현재 게임 진행 상황 출력
        print("-"*24)
        draw_hangman(wrong_guesses)
        # 글자 추측 내역 출력
        print(displayWords(word,guessed_letters))
        # 남은 기회 표시
        print(f"틀린 횟수 : {wrong_guesses}/{MAX_STEP}")
        # 추측 글자 내역 표시
        print(f"추측한 글자 : {guessed_letters}")
        # 사용자에게 알파벳 입력
        guess = getGuess()
        # 이미 추측에 사용했던 단어라면?
        if guess in guessed_letters :
            print("이미 추측한 글자입니다")
            continue
        # 추측 알파벳 리스트에 글자를 추가
        guessed_letters.append(guess)
        # 정답의 단어에 추측한 알파벳이 있는지 확인
        if guess in word :
            print(f"{guess}는 단어에 있습니다")
            result = checkWord(word,guessed_letters)
            if result :
                print("정답을 맞췄습니다")
                print(f"정답 : {word}")
                return
        else : # 없으면, 행맨 스텝을 진행
            wrong_guesses += 1
            print(f"{guess}는 단어에 없습니다")
    print("모든 기회를 사용했습니다")
    print(f"정답 : {word}")

def checkWord(word,guessed_letters) :
    # word : 맞춰야 할 단어
    # guessed_letters : 유저가 추측한 알파벳 목록
    for w in word : # java -> j,a,v,a
        if w in guessed_letters :
            # j가 목록에 있음
            continue
        else :
            return False
    return True

def main() :
    print("행맨 게임입니다")
    # 행맨 그리기 확인 : 7단계
    #for i in range(7) :
    #    draw_hangman(i)
    playGame()
    print("게임을 종료합니다")

if __name__ == "__main__" :
    main()