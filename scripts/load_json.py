import asyncio
import json
import asyncpg
from datetime import datetime

DB_CONFIG = {
    "user": "postgres",
    "password": "postgres",
    "database": "video_analytics",
    "host": "localhost",
    "port": 5432,
}


async def load():
    conn = await asyncpg.connect(**DB_CONFIG)

    with open("data/videos.json", "r", encoding="utf-8") as f:
        videos = json.load(f)

    for video in videos:

        video_id = await conn.fetchval(
            """
            INSERT INTO videos (
                id, creator_id, video_created_at,
                views_count, likes_count,
                comments_count, reports_count,
                created_at, updated_at
            )
            VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9)
            ON CONFLICT (id) DO NOTHING
            RETURNING id
            """,
            video["id"],
            video["creator_id"],
            datetime.fromisoformat(video["video_created_at"]),
            video["views_count"],
            video["likes_count"],
            video["comments_count"],
            video["reports_count"],
            datetime.now(),
            datetime.now(),
        )

        for snap in video["snapshots"]:
            await conn.execute(
                """
                INSERT INTO video_snapshots (
                    id, video_id,
                    views_count, likes_count,
                    comments_count, reports_count,
                    delta_views_count,
                    delta_likes_count,
                    delta_comments_count,
                    delta_reports_count,
                    created_at, updated_at
                )
                VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11,$12)
                ON CONFLICT (id) DO NOTHING
                """,
                snap["id"],
                video["id"],
                snap["views_count"],
                snap["likes_count"],
                snap["comments_count"],
                snap["reports_count"],
                snap["delta_views_count"],
                snap["delta_likes_count"],
                snap["delta_comments_count"],
                snap["delta_reports_count"],
                datetime.fromisoformat(snap["created_at"]),
                datetime.now(),
            )

    await conn.close()
    print("JSON загружен!")


asyncio.run(load())
