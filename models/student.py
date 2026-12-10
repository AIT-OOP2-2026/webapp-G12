from peewee import Model, IntegerField, CharField
from .db import db


class Student(Model):
    id = IntegerField(primary_key=True)
    name = CharField()
    grade = IntegerField()

    class Meta:
        database = db
        table_name = 'students'