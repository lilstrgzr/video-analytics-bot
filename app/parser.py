import re
from datetime import datetime, timedelta


MONTHS = {
    "января": 1,
    "февраля": 2,
    "марта": 3,
    "апреля": 4,
    "мая": 5,
    "июня": 6,
    "июля": 7,
    "августа": 8,
    "сентября": 9,
    "октября": 10,
    "ноября": 11,
    "декабря": 12,
}


def parse_date(day, month, year):
    return datetime(year, MONTHS[month], day)


def parse_query(text: str) -> dict:

    t = text.lower()

    # -------------------------
    # всего видео
    # -------------------------
    if "сколько всего видео" in t:
        return {"intent": "count_all_videos"}

    # -------------------------
    # больше N просмотров
    # -------------------------
    m = re.search(r"больше\s+(\d+)", t)
    if m:
        return {
            "intent": "views_threshold",
            "threshold": int(m.group(1)),
        }

    # -------------------------
    # креатор + диапазон
    # -------------------------
    m = re.search(
        r"креатора.*?(\d+).*?с\s+(\d+)\s+(\w+)\s+(\d+).*?по\s+(\d+)\s+(\w+)\s+(\d+)",
        t,
    )

    if m:
        creator = int(m.group(1))

        d1 = parse_date(
            int(m.group(2)),
            m.group(3),
            int(m.group(4)),
        )

        d2 = parse_date(
            int(m.group(5)),
            m.group(6),
            int(m.group(7)),
        ) + timedelta(days=1)

        return {
            "intent": "creator_range_count",
            "creator_id": creator,
            "date_from": d1,
            "date_to": d2,
        }

    # -------------------------
    # прирост просмотров за день
    # -------------------------
    m = re.search(r"выросли.*?(\d+)\s+(\w+)\s+(\d+)", t)

    if m:
        date = parse_date(
            int(m.group(1)),
            m.group(2),
            int(m.group(3)),
        )

        return {"intent": "daily_growth_sum", "date": date}

    # -------------------------
    # активные видео за день
    # -------------------------
    m = re.search(r"получали.*?(\d+)\s+(\w+)\s+(\d+)", t)

    if m:
        date = parse_date(
            int(m.group(1)),
            m.group(2),
            int(m.group(3)),
        )

        return {"intent": "daily_active_videos", "date": date}

    raise ValueError("Не удалось распознать запрос")

