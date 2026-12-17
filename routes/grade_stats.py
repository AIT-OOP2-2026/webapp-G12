from flask import Blueprint, jsonify, render_template
from peewee import fn
from models import Student, Lecture, Review

grade_stats_bp = Blueprint('grade_stats', __name__)


def get_grade_stats_data():
    """学年（1〜4年）ごとのレビュー投稿数・平均評価・平均取りやすさとサマリーを返す"""
    stats = {
        1: {'count': 0, 'avg_rating': 0.0, 'avg_difficulty': 0.0},
        2: {'count': 0, 'avg_rating': 0.0, 'avg_difficulty': 0.0},
        3: {'count': 0, 'avg_rating': 0.0, 'avg_difficulty': 0.0},
        4: {'count': 0, 'avg_rating': 0.0, 'avg_difficulty': 0.0},
    }

    query = (
        Review
        .select(
            Student.grade,
            fn.COUNT(Review.id).alias('review_count'),
            fn.AVG(Review.rating).alias('avg_rating'),
            fn.AVG(Review.difficulty).alias('avg_difficulty'),
        )
        .join(Student, on=(Review.student == Student.id))
        .group_by(Student.grade)
        .order_by(Student.grade)
    )

    for row in query:
        g = row.student.grade
        if g in stats:
            stats[g] = {
                'count': row.review_count or 0,
                'avg_rating': round(float(row.avg_rating), 2) if row.avg_rating is not None else 0.0,
                'avg_difficulty': round(float(row.avg_difficulty), 2) if row.avg_difficulty is not None else 0.0,
            }

    total_reviews = sum(s['count'] for s in stats.values())

    # 自動コメントの作成
    comments = []
    if total_reviews == 0:
        comments.append('まだレビューが投稿されていません。')
    else:
        max_count_grade = max(stats, key=lambda g: stats[g]['count'])
        comments.append(
            f"総レビュー数は {total_reviews}件 です。"
            f"最も投稿が多いのは {max_count_grade}年（{stats[max_count_grade]['count']}件）です。"
        )
        active_grades = [g for g in stats if stats[g]['count'] > 0]
        top_rating_grade = max(active_grades, key=lambda g: stats[g]['avg_rating'])
        comments.append(
            f"総合評価の平均が最も高いのは {top_rating_grade}年（平均 {stats[top_rating_grade]['avg_rating']}）です。"
        )

    rows = [
        {
            'grade': g,
            'label': f'{g}年',
            'count': stats[g]['count'],
            'avg_rating': stats[g]['avg_rating'],
            'avg_difficulty': stats[g]['avg_difficulty'],
        }
        for g in [1, 2, 3, 4]
    ]

    return {
        'labels': ['1年', '2年', '3年', '4年'],
        'counts': [stats[g]['count'] for g in [1, 2, 3, 4]],
        'avg_ratings': [stats[g]['avg_rating'] for g in [1, 2, 3, 4]],
        'avg_difficulties': [stats[g]['avg_difficulty'] for g in [1, 2, 3, 4]],
        'rows': rows,
        'total_reviews': total_reviews,
        'comments': comments,
    }


@grade_stats_bp.route('/grade-stats/')
def grade_stats_page():
    """学年別データ分析の専用ページ"""
    return render_template('grade_stats.html')


@grade_stats_bp.route('/api/grade-stats', methods=['GET'])
def api_grade_stats():
    """Chart.js から取得するJSON API"""
    return jsonify(get_grade_stats_data())


@grade_stats_bp.route('/api/grade-stats/<int:grade>/reviews', methods=['GET'])
def api_grade_reviews(grade):
    """指定した学年のレビュー一覧をJSONで返す"""
    if grade not in [1, 2, 3, 4]:
        return jsonify({'grade': grade, 'reviews': []})

    query = (
        Review
        .select(Review, Student, Lecture)
        .join(Student, on=(Review.student == Student.id))
        .switch(Review)
        .join(Lecture, on=(Review.lecture == Lecture.id))
        .where(Student.grade == grade)
        .order_by(Review.review_date.desc())
    )

    reviews = []
    for r in query:
        reviews.append({
            'id': r.id,
            'lecture_title': r.lecture.title,
            'student_name': r.student.name,
            'rating': r.rating,
            'difficulty': r.difficulty,
            'comment': r.comment or '（コメントなし）',
            'review_date': r.review_date.strftime('%Y-%m-%d %H:%M') if r.review_date else '-',
        })

    return jsonify({'grade': grade, 'reviews': reviews})