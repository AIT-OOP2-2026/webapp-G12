from .student import student_bp
from .review import review_bp
from .lecture import lecture_bp
from .grade_stats import grade_stats_bp

# Blueprintをリストとしてまとめる
blueprints = [
  student_bp,
  lecture_bp,
  review_bp,
  grade_stats_bp,
]