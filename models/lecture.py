from peewee import Model, CharField, IntegerField
from .db import db

class Lecture(Model):
    title = CharField()       # 講義名
    teacher = CharField()     # 担当教員名
    credits = IntegerField()  # 単位数

    class Meta:
        database = db
