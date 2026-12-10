from .student import student_bp
from .user import user_bp
from .product import product_bp
from .review import review_bp
from .order import order_bp
from .lecture import lecture_bp

# Blueprintをリストとしてまとめる
blueprints = [
  student_bp,
  user_bp,
  product_bp,
  order_bp,
  lecture_bp,
  review_bp
]
