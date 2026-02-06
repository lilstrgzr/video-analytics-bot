from pydantic import BaseModel
from typing import Optional, Literal


class Filters(BaseModel):
    creator_id: Optional[int] = None
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    min_value: Optional[int] = None


class QuerySchema(BaseModel):
    table: Literal["videos", "video_snapshots"]
    metric: Literal[
        "count",
        "sum_views",
        "sum_likes",
        "sum_comments",
        "sum_reports",
        "sum_delta_views",
        "sum_delta_likes",
        "sum_delta_comments",
        "sum_delta_reports",
    ]
    distinct: bool = False
    filters: Filters