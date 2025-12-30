# 09.todolist.py
# dict 형태로 데이터를 관리하고
# .json 파일로 데이터를 저장하는
# 간단한 투두 리스트 프로그램
import os
import json
def load_todos() :          # 할 일 목록 가져오기
    if os.path.exists('todo.json') :
        with open( 'todo.json', 'r', encoding='utf-8') as f :
            return json.load(f)
    return []

def save_todos(todos) :     # 할 일 목록 저장하기
    with open('todo.json','w',encoding='utf-8') as f :
        json.dump(todos, f,
                ensure_ascii=False, indent=2)
    print('할 일 목록이 저장되었습니다')

# 할 일을 입력받아 목록에 추가
from datetime import datetime
def add_todo(todos):
    todo = input('새로운 할 일을 입력하세요 : ')
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    todos.append( { '내용' : todo, '작성일' : now, '완료' : False, '완료일' : None } )
    print('입력하신 할 일이 목록에 추가되었습니다')
    return todos

def show_todos(todos) :
    if not todos :
        print('목록에 할 일이 없습니다')
        return
    print('할 일 목록 ------------------')
    for index, todo in enumerate(todos) :
        if todo.get('완료') is True :
            status = '완료'
        else :
            status = '미완료'
        wDate    = todo.get('작성일','날짜 없음')
        doneDate = todo.get('완료일','날짜 없음')
        content  = todo.get('내용')
        print(f'{index+1}. {content} [{status}]')
        print(f'작성일 : {wDate} \n')
        print(f'완료일 : {doneDate}')
        print('-'*20)

def mark_done(todos) :
    if not todos :
        return todos
    show_todos(todos)
    try :
        num = int(input('완료시킬 할 일 번호를 입력하세요'))
        if num < 1 or num > len(todos) :
            print('번호가 범위를 벗어났습니다')
            return todos
        todo = todos[num-1]
        if todo.get('완료') is True :
            print('이미 완료된 할 일 입니다')
        else :
            todo['완료'] = True
            todo['완료일'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print('선택한 할 일을 완료시켰습니다')
    except Exception as e:
        #print(e)
        print('번호를 입력해 주세요')
    finally :
        return todos

def main() :
    print('todo list 프로그램이 실행되었습니다')
    print('저장된 데이터를 불러옵니다')
    todos = load_todos()
    if not todos or len(todos) < 1 :
        print('기존에 저장된 데이터가 없습니다')
    else :
        print(f'기존에 저장된 할 일 {len(todos)}개를 로드했습니다')
    while True :
        print("\n=== 간단 할 일 목록 ===")
        print('1. 할 일 추가')
        print('2. 할 일 목록 보기')
        print('3. 할 일 완료 하기')
        print('4. 저장하고 종료')
        choice = input('선택하세요 : ')
        if choice == '1' :
            todos = add_todo(todos)
        elif choice == '2' :
            show_todos(todos)
        elif choice == '3' :
            todos = mark_done(todos)
        elif choice == '4' :
            save_todos(todos)
            print('프로그램을 종료합니다')
            break
        else :
            print('잘못된 선택입니다')

if __name__ == "__main__":
    main()