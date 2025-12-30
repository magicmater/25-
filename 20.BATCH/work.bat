@echo
REM 콘솔 명령 실행 확인용 배치 파일
echo "work.bat 파일에 작성된 내용을 실행합니다"
REM 경로변경 파일이 c 드라이브에 있으면
c:
REM 경로변경 파일이 d 드라이브에 있으면
d:
cd /d D:\jihoon\02.CODE\python\20.batch
REM 아나콘다 환경 활성화
call conda activate web
REM 파이썬 파일 실행
python.exe app.py
REM 일시정지
pause