import asyncpg
from app.config import settings


async def get_conn():
    return await asyncpg.connect(settings.database_url)


# ==============================
# MAIN EXECUTOR
# ==============================

async def execute_query(query: dict) -> int:

    intent = query["intent"]

    conn = await get_conn()

    try:

        # -------------------------
        # 1️⃣ сколько всего видео
        # -------------------------
        if intent == "count_all_videos":

            result = await conn.fetchval("""
                SELECT COUNT(*) FROM videos
            """)

            return result

        # -------------------------
        # 2️⃣ видео креатора в диапазоне
        # -------------------------
        if intent == "creator_range_count":

            result = await conn.fetchval("""
                SELECT COUNT(*)
                FROM videos
                WHERE creator_id = $1
                AND video_created_at >= $2
                AND video_created_at < $3
            """,
                query["creator_id"],
                query["date_from"],
                query["date_to"]
            )

            return result

        # -------------------------
        # 3️⃣ просмотры больше N
        # -------------------------
        if intent == "views_threshold":

            result = await conn.fetchval("""
                SELECT COUNT(*)
                FROM videos
                WHERE views_count > $1
            """,
                query["threshold"]
            )

            return result

        # -------------------------
        # 4️⃣ суммарный прирост просмотров за день
        # -------------------------
        if intent == "daily_growth_sum":

            date = query["date"]

            result = await conn.fetchval("""
                SELECT COALESCE(SUM(delta_views_count), 0)
                FROM video_snapshots
                WHERE DATE(created_at) = DATE($1)
            """, date)

            return result

        # -------------------------
        # 5️⃣ сколько видео получали просмотры
        # -------------------------
        if intent == "daily_active_videos":

            date = query["date"]

            result = await conn.fetchval("""
                SELECT COUNT(DISTINCT video_id)
                FROM video_snapshots
                WHERE DATE(created_at) = DATE($1)
                AND delta_views_count > 0
            """, date)

            return result

        raise ValueError("Неизвестный intent")

    finally:
        await conn.close()
