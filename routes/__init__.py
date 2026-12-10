from .student import student_bp
from .review import review_bp
from .lecture import lecture_bp

# Blueprintをリストとしてまとめる
blueprints = [
  student_bp,
  lecture_bp,
  review_bp
]
