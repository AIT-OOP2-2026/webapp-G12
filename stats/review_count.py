from peewee import fn
from models import Lecture, Review


def get_review_count_ranking(limit=10):
    """講義ごとのレビュー投稿数を数えて、多い順に上位 limit 件を返す。

    レビューが1件もない講義は集計の対象外（0件でもエラーにならない）。
    投稿数が同じ講義は同じ順位にする（例: 1位, 2位, 2位, 4位）。
    """
    review_count = fn.COUNT(Review.id)

    query = (
        Lecture
        .select(
            Lecture.title,
            Lecture.teacher,
            review_count.alias('review_count'),
        )
        .join(Review)  # Review.lecture を使って内部結合する
        .group_by(Lecture.id)
        .order_by(review_count.desc(), Lecture.id)
        .limit(limit)
    )

    ranking = []
    prev_count = None
    rank = 0
    for i, row in enumerate(query, start=1):
        count = int(row.review_count)
        # 前の講義と件数が違うときだけ順位を進める（同数なら同順位）
        if count != prev_count:
            rank = i
            prev_count = count
        ranking.append({
            'rank': rank,
            'title': row.title,
            'teacher': row.teacher,
            'review_count': count,
        })
    return ranking
