from peewee import Model, ForeignKeyField, DateTimeField, TextField, IntegerField, Check, AutoField
from .db import db
from .student import Student
from .lecture import Lecture


class Review(Model):
    # idを自動生成
    id = AutoField()
    # 逆参照できるように(student.reviewsでレビュー一覧を表示できるらしいよ)
    student = ForeignKeyField(Student, backref="reviews")
    lecture = ForeignKeyField(Lecture, backref="reviews")
    # 1から5
    rating = IntegerField(constraints=[Check("rating >= 1 AND rating <= 5")])
    difficulty = IntegerField(constraints=[Check("difficulty >= 1 AND difficulty <= 5")])
    # 空レビューを許容
    comment = TextField(default="")
    review_date = DateTimeField()

    class Meta:
        database = db
