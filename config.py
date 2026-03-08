"""Configuration file for News Intelligence Engine"""

# News API Configuration
NEWS_API_KEY = "40964e368e9b4022a468f552dd88b48a"  # Get from https://newsapi.org
NEWS_API_URL = "https://newsapi.org/v2/top-headlines"

# Alternative: Using RSS feeds (free, no API key needed)
RSS_FEEDS = {
    "Technology": "https://feeds.arstechnica.com/arstechnica/index",
    "Business": "https://feeds.bloomberg.com/markets/news.rss",
    "Science": "https://www.nasa.gov/rss/dyn/breaking_news.rss",
    "Health": "https://www.healthnewsreview.org/feed/",
    "sports": "https://www.espn.com/espn/rss/news",
    "cricket": "https://www.espncricinfo.com/rss/content/story/feeds/0.xml"
}

# AI Model Configuration
SUMMARIZATION_MODEL = "facebook/bart-large-cnn"
MAX_ARTICLE_LENGTH = 1024
SUMMARY_LENGTH = 150

# App Configuration
APP_TITLE = "📰 AI News Intelligence & Summarization Engine"
REFRESH_INTERVAL = 300  # seconds (5 minutes)
MAX_ARTICLES = 10
