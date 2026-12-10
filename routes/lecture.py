from flask import Blueprint, render_template, request, redirect, url_for
from models import Lecture

# Blueprintの作成
lecture_bp = Blueprint('lecture', __name__, url_prefix='/lectures')


@lecture_bp.route('/')
def list():
    lectures = Lecture.select()
    return render_template('lecture_list.html', title='講義一覧', items=lectures)


@lecture_bp.route('/add', methods=['GET', 'POST'])
def add():

    # POSTで送られてきたデータは登録
    if request.method == 'POST':
        title = request.form['title']
        teacher = request.form['teacher']
        credits = int(request.form['credits'])
        Lecture.create(title=title, teacher=teacher, credits=credits)
        return redirect(url_for('lecture.list'))

    return render_template('lecture_add.html')


@lecture_bp.route('/edit/<int:lecture_id>', methods=['GET', 'POST'])
def edit(lecture_id):
    lecture = Lecture.get_or_none(Lecture.id == lecture_id)
    if not lecture:
        return redirect(url_for('lecture.list'))

    if request.method == 'POST':
        lecture.title = request.form['title']
        lecture.teacher = request.form['teacher']
        lecture.credits = int(request.form['credits'])
        lecture.save()
        return redirect(url_for('lecture.list'))

    return render_template('lecture_edit.html', lecture=lecture)
