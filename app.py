from flask import Flask

# Flaskアプリケーションのインスタンスを作成
app = Flask(__name__)

# URL '/' (ルート) にアクセスがあったときに実行する関数を定義
@app.route('/')
def hello_world():
    # ブラウザに表示する文字列を返す
    return 'Hello, World!'

# このファイルが直接実行されたときにサーバーを起動
if __name__ == '__main__':
    app.run(debug=True)