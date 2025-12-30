from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def hello_flask():
    # index.html 렌더링
    return render_template('index.html')

@app.route('/view')
def view_item():
    # itemInfo.html 렌더링 (오타 수정)
    return render_template('itemInfo.html')

if __name__ == "__main__":
    app.run(debug=True)
    