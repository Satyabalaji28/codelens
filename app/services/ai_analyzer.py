from groq import Groq

from app.config import settings

client = Groq(
    api_key=settings.GROQ_API_KEY
)


def analyze_ai(code: str):

    response = client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=[
            {
                "role": "user",
                "content":
                f"""
Review this code.

Give:
1. Security issues
2. Performance issues
3. Improvements

Code:

{code}
                """
            }
        ]
    )

    return response.choices[0].message.content