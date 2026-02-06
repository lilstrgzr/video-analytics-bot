import os
import json
from openai import AsyncOpenAI
from dotenv import load_dotenv
from app.llm.prompt import SYSTEM_PROMPT
from app.nlp.schema import AnalyticsQuery

load_dotenv()
client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))


async def parse_query(text: str) -> AnalyticsQuery:
    resp = await client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text},
        ],
    )

    raw = resp.choices[0].message.content
    data = json.loads(raw)
    return AnalyticsQuery(**data)
