from peewee import fn
from models import Lecture, Review


def get_lecture_ranking(limit=5):
    """講義ごとの平均評価・平均の単位の取りやすさ・レビュー数を集計して、
    平均評価の高い順に上位 limit 件を返す。

    レビューが1件もない講義は集計の対象外（0件でもエラーにならない）。
    """
    avg_rating = fn.AVG(Review.rating)
    avg_difficulty = fn.AVG(Review.difficulty)
    review_count = fn.COUNT(Review.id)

    query = (
        Lecture
        .select(
            Lecture.title,
            Lecture.teacher,
            avg_rating.alias('avg_rating'),
            avg_difficulty.alias('avg_difficulty'),
            review_count.alias('review_count'),
        )
        .join(Review)  # Review.lecture を使って内部結合する
        .group_by(Lecture.id)
        .order_by(avg_rating.desc(), review_count.desc())
        .limit(limit)
    )

    ranking = []
    for rank, row in enumerate(query, start=1):
        ranking.append({
            'rank': rank,
            'title': row.title,
            'teacher': row.teacher,
            'avg_rating': round(float(row.avg_rating), 2),
            'avg_difficulty': round(float(row.avg_difficulty), 2),
            'review_count': int(row.review_count),
        })
    return ranking
