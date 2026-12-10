from .user import user_bp
from .product import product_bp
from .review import review_bp

# Blueprintをリストとしてまとめる
blueprints = [user_bp, product_bp, review_bp]
