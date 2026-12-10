from .db import db
from .student import Student

MODELS = [
    Student,
]


def initialize_database():
    db.connect(reuse_if_open=True)
    db.create_tables(MODELS, safe=True)
    db.close()