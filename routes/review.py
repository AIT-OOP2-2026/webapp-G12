from flask import Blueprint, render_template, request, redirect, url_for
from models import Review, Student, Lecture
from datetime import datetime

# Blueprintの作成
review_bp = Blueprint("review", __name__, url_prefix="/reviews")


@review_bp.route("/")
def list():
    reviews = Review.select()
    return render_template("review_list.html", title="レビュー一覧", items=reviews)


@review_bp.route("/add", methods=["GET", "POST"])
def add():
    # POSTならデータ作成
    if request.method == "POST":
        student_id = request.form["student_id"]
        lecture_id = request.form["lecture_id"]
        rating = request.form["rating"]
        difficulty = request.form["difficulty"]
        comment = request.form["comment"]
        # レビューは現在日時
        review_date = datetime.now()

        # エラーハンドリング
        try:
            Review.create(student_id=student_id, lecture_id=lecture_id, rating=rating, difficulty=difficulty, comment=comment, review_date=review_date)
        except Exception as e:
            print(f"Error creating review: {e}")
        return redirect(url_for("review.list"))

    # ページを送りつける
    students = Student.select()
    lectures = Lecture.select()
    return render_template("review_add.html", students=students, lectures=lectures)


@review_bp.route("/edit/<int:review_id>", methods=["GET", "POST"])
def edit(review_id):
    # データがないなら戻る
    review = Review.get_or_none(Review.id == review_id)
    if not review:
        return redirect(url_for("review.list"))

    # POSTならデータ作成
    if request.method == "POST":
        review.student_id = request.form["student_id"]
        review.lecture_id = request.form["lecture_id"]
        review.rating = request.form["rating"]
        review.difficulty = request.form["difficulty"]
        review.comment = request.form["comment"]
        # レビューは現在日時
        review.review_date = datetime.now()

        # エラーハンドリング
        try:
            review.save()
        except Exception as e:
            print(f"Error editing review: {e}")
        return redirect(url_for("review.list"))

    students = Student.select()
    lectures = Lecture.select()
    return render_template("review_edit.html", review=review, students=students, lectures=lectures)
