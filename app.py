from flask import Flask, render_template
from models import initialize_database
from routes import blueprints
from stats.review_count import get_review_count_ranking

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# ホームページのルート
@app.route('/')
def index():
    return render_template('index.html', review_count_ranking=get_review_count_ranking())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
