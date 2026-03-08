"""Module for fetching news from various sources"""

import requests
import feedparser
from typing import List, Dict
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NewsFetcher:
    """Fetch news from multiple sources"""
    
    def __init__(self):
        self.articles = []
    
    def fetch_from_rss(self, feed_urls: Dict[str, str]) -> List[Dict]:
        """Fetch news from RSS feeds"""
        articles = []
        
        for category, url in feed_urls.items():
            try:
                logger.info(f"Fetching from {category} RSS feed...")
                feed = feedparser.parse(url)
                
                for entry in feed.entries[:6]:  # Limit to 5 per feed
                    article = {
                        "title": entry.get("title", "No Title"),
                        "description": entry.get("summary", "No description available"),
                        "url": entry.get("link", ""),
                        "source": category,
                        "published": entry.get("published", ""),
                        "image": self._extract_image(entry),
                    }
                    articles.append(article)
            except Exception as e:
                logger.error(f"Error fetching from {category}: {str(e)}")
        
        return articles
    
    def fetch_from_newsapi(self, api_key: str, query: str = "latest") -> List[Dict]:
        """Fetch news from NewsAPI"""
        try:
            headers = {"X-Api-Key": api_key}
            params = {
                "q": query,
                "sortBy": "publishedAt",
                "language": "en",
                "pageSize": 10
            }
            
            response = requests.get(
                "https://newsapi.org/v2/everything",
                headers=headers,
                params=params,
                timeout=10
            )
            response.raise_for_status()
            
            articles = []
            for article in response.json().get("articles", []):
                articles.append({
                    "title": article.get("title", "No Title"),
                    "description": article.get("description", article.get("content", "")),
                    "url": article.get("url", ""),
                    "source": article.get("source", {}).get("name", "Unknown"),
                    "published": article.get("publishedAt", ""),
                    "image": article.get("urlToImage", ""),
                })
            
            return articles
        except Exception as e:
            logger.error(f"Error fetching from NewsAPI: {str(e)}")
            return []
    
    def _extract_image(self, entry: Dict) -> str:
        """Extract image URL from RSS entry"""
        try:
            if "media_content" in entry:
                for media in entry.media_content:
                    if media.get("type", "").startswith("image"):
                        return media.get("url", "")
            
            if "links" in entry:
                for link in entry.links:
                    if link.get("rel") == "enclosure" and "image" in link.get("type", ""):
                        return link.get("href", "")
        except:
            pass
        
        return ""
    
    def fetch_all(self, use_rss: bool = True, feed_urls: Dict = None) -> List[Dict]:
        """Fetch from all configured sources"""
        all_articles = []
        
        if use_rss and feed_urls:
            all_articles.extend(self.fetch_from_rss(feed_urls))
        
        # Remove duplicates based on title
        seen_titles = set()
        unique_articles = []
        for article in all_articles:
            if article["title"] not in seen_titles:
                seen_titles.add(article["title"])
                unique_articles.append(article)
        
        return unique_articles


def get_news(feed_urls: Dict = None) -> List[Dict]:
    """Convenience function to fetch news"""
    fetcher = NewsFetcher()
    return fetcher.fetch_all(use_rss=True, feed_urls=feed_urls)
