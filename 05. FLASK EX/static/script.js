// 필요 객체들 찾기
let myChoice = document.querySelector('#myChoice')
let comChoice = document.querySelector('#comChoice')

// 가위 바위 보 배열
const choices = ['✊','🖐','✌️']

// 시작 버튼을 누르면 게임 시작
startBTN.addEventListener('click', startGame);

let count = 0;
// 10번 랜덤하게 가위, 바위, 보를 뽑아 화면에 출력하는 함수
function changeChoice(){
    myChoice.innerText = choices[Math.floor(Math.random()*3)];
    comChoice.innerText = choices[Math.floor(Math.random()*3)];
    count++
    // 0.1초마다 자기 자신을 다시 호출 // 총 10번
    if(count < 10){
        setTimeout(changeChoice, 200)
    }else{ // 랜덤 게임 결과를 화면에 출력하기
        showResult()
    }
}

function startGame(){
    // 버튼 비활성화 : 게임이 진행되는 동안 재시작을 방지
    startBTN.disabled = true
    startBTN.innerText = "게임중..."
    // 게임 메세지 초기화
    result.innerText = ""
    result.className = ""
    // 랜덤하게 가위바위보 뽑기
    count = 0
    changeChoice()
    // changeChoice()의 실행 완료를 기다리지 않고 
    // showResult()를 호출하기 때문에, 코드를 changeChoice()로 이동
    // 랜덤 게임 결과를 화면에 출력하기
    // showResult() 
}

function showResult(){ // 유저 vs 컴 결과를 출력
    let my = myChoice.innerText
    let com = comChoice.innerText
    // 승패 판정 : // '✊','🖐','✌️'
    if( my == com ){
        result.innerText = "무승부"
        result.className = "draw"
    }else if( my == '✊' && com == '✌️'  ||
              my == '🖐' && com == '✊' ||
              my == '✌️' && com == '🖐'   ){
        result.innerText = "승리!"
        result.className = "win"
    }else{
        result.innerText = "패배!"
        result.className = "lose"
    }
    startBTN.disabled = false
    startBTN.innerText = "새 게임 시작"
}