from peewee import Model, IntegerField, CharField, AutoField
from .db import db


class Student(Model):
    id = AutoField()
    number = CharField(unique=True)
    name = CharField()
    grade = IntegerField()

    class Meta:
        database = db
        table_name = "students"
