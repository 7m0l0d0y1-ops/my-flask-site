from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>МОЙ САЙТ РАБОТАЕТ!</h1><p>Ура! Всё получилось!</p>"

if __name__ == "__main__":
    app.run(debug=True)