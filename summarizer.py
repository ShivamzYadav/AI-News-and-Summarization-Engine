"""Module for AI-powered news summarization"""

from transformers import pipeline
import logging
from typing import List, Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NewsSummarizer:
    """Summarize news articles using AI"""
    
    def __init__(self, model_name: str = "facebook/bart-large-cnn"):
        """Initialize summarizer with specified model"""
        try:
            logger.info(f"Loading summarization model: {model_name}")
            self.summarizer = pipeline(
                "summarization",
                model=model_name,
                device=-1  # Use CPU, set to 0 for GPU
            )
            self.model_name = model_name
        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            self.summarizer = None
    
    def summarize(self, text: str, max_length: int = 150, min_length: int = 50) -> str:
        """Summarize a single text"""
        if not text or len(text.split()) < 50:
            return text
        
        try:
            if self.summarizer is None:
                return text
            
            # Limit input length to avoid memory issues
            words = text.split()
            if len(words) > 1024:
                text = " ".join(words[:1024])
            
            summary = self.summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
            return summary[0]["summary_text"]
        except Exception as e:
            logger.error(f"Error during summarization: {str(e)}")
            # Fallback: return first few sentences
            sentences = text.split(".")
            return ".".join(sentences[:2]) + "."
    
    def summarize_articles(self, articles: List[Dict]) -> List[Dict]:
        """Summarize multiple articles"""
        summarized = []
        
        for i, article in enumerate(articles):
            logger.info(f"Summarizing article {i+1}/{len(articles)}: {article['title']}")
            
            # Combine title and description for better context
            full_text = f"{article['title']}. {article.get('description', '')}"
            
            summary = self.summarize(full_text)
            
            article["summary"] = summary
            summarized.append(article)
        
        return summarized
    
    def extract_key_insights(self, articles: List[Dict]) -> Dict:
        """Extract key insights from multiple articles"""
        insights = {
            "total_articles": len(articles),
            "sources": list(set([a.get("source", "Unknown") for a in articles])),
            "categories": list(set([a.get("source", "Unknown") for a in articles])),
            "top_articles": []
        }
        
        # Sort by published date if available
        try:
            sorted_articles = sorted(
                articles,
                key=lambda x: x.get("published", ""),
                reverse=True
            )
            insights["top_articles"] = sorted_articles[:3]
        except:
            insights["top_articles"] = articles[:3]
        
        return insights


def get_summarizer(model_name: str = "facebook/bart-large-cnn") -> NewsSummarizer:
    """Convenience function to get summarizer instance"""
    return NewsSummarizer(model_name)
