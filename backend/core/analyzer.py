import json
from core.llm import call_llm


def analyze_article(title, summary):

    prompt = f"""
Return JSON only.

{{
  "summary": "...",
  "category": "...",
  "impact": "bullish|bearish|neutral"
}}

Title:
{title}

Content:
{summary}
"""

    result = call_llm(prompt)

    try:
        return json.loads(result)

    except:
        return {
            "summary": result,
            "category": "Markets",
            "impact": "neutral"
        }

