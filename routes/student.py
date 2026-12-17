from flask import Blueprint, render_template, request, redirect, url_for
from peewee import IntegrityError
from models import Student

student_bp = Blueprint("student", __name__, url_prefix="/students")


# 1. 学生一覧表示
@student_bp.route("/")
def list_students():
    students = Student.select().order_by(Student.id)
    return render_template("student_list.html", title="学生一覧", students=students)


# 2. 学生新規登録
@student_bp.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        try:
            number = request.form["number"].strip()
            name = request.form["name"].strip()
            grade = int(request.form["grade"])
        except (ValueError, KeyError):
            return render_template("student_add.html", title="学生新規登録", error="入力形式が正しくありません。")

        if not name or grade not in [1, 2, 3, 4]:
            return render_template("student_add.html", title="学生新規登録", error="氏名と正しい学年（1〜4）を入力してください。")

        if not number:
            return render_template("student_add.html", title="学生新規登録", error="学籍番号を入力してください。")

        try:
            Student.create(number=number, name=name, grade=grade)
            return redirect(url_for("student.list_students"))
        except IntegrityError:
            error_msg = f"学籍番号 {number} は既に登録されています。"
            return render_template("student_add.html", title="学生新規登録", error=error_msg)

    return render_template("student_add.html", title="学生新規登録")


# 3. 学生情報編集
@student_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    student = Student.get_or_none(Student.id == id)
    if not student:
        return redirect(url_for("student.list_students"))

    if request.method == "POST":
        try:
            name = request.form["name"].strip()
            grade = int(request.form["grade"])
        except (ValueError, KeyError):
            return render_template("student_edit.html", title="学生情報編集", student=student, error="学年の指定が正しくありません。")

        if not name or grade not in [1, 2, 3, 4]:
            return render_template("student_edit.html", title="学生情報編集", student=student, error="氏名と正しい学年（1〜4）を入力してください。")

        student.name = name
        student.grade = grade
        student.save()
        return redirect(url_for("student.list_students"))

    return render_template("student_edit.html", title="学生情報編集", student=student)
