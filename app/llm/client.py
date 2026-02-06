from openai import AsyncOpenAI
from app.config import settings
from app.llm.prompt import PROMPT

client = AsyncOpenAI(api_key=settings.openai_api_key)

async def parse_query(text: str) -> dict:
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": text},
        ],
        temperature=0,
    )
    return response.choices[0].message.content
