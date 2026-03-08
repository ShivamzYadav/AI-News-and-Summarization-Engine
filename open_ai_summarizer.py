from openai import OpenAI
from config import OPENAI_API_KEY
from typing import List, Dict
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

client = OpenAI(api_key=OPENAI_API_KEY)

class NewsSummarizer:

    def summarize(self, text: str) -> str:
        if not text:
            return text

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Summarize news clearly and concisely."},
                    {"role": "user", "content": text}
                ],
                max_tokens=150
            )
            return response.choices[0].message.content.strip()

        except Exception as e:
            logger.error(str(e))
            return text[:300] + "..."

    def summarize_articles(self, articles: List[Dict]) -> List[Dict]:
        for article in articles:
            full_text = f"{article['title']}. {article.get('description', '')}"
            article["summary"] = self.summarize(full_text)
        return articles


def get_summarizer():
    return NewsSummarizer()
