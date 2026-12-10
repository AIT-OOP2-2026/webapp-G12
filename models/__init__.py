from .db import db
from .student import Student
from .review import Review
from .lecture import Lecture

MODELS = [
    Student,
    Review,
    Lecture,
]

def initialize_database():
    db.connect(reuse_if_open=True)
    db.create_tables(MODELS, safe=True)
    db.close()
