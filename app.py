"""Main Streamlit application for AI News Intelligence Engine"""

import streamlit as st
from streamlit_autorefresh import st_autorefresh   
from datetime import datetime
from config import APP_TITLE, REFRESH_INTERVAL, MAX_ARTICLES, RSS_FEEDS, SUMMARIZATION_MODEL
from news_fetcher import get_news
from summarizer import get_summarizer

# Page Configuration
st.set_page_config( 
    page_title=APP_TITLE,
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- AUTO REFRESH ----------------
if "auto_refresh_enabled" not in st.session_state:
    st.session_state.auto_refresh_enabled = False
# ----------------------------------------------

# Custom CSS
st.markdown("""
    <style>
        .article-card {
            border: 1px solid #ddd;
            border-radius: 8px;
            padding: 15px;
            margin: 10px 0;
            background-color: #f9f9f9;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .summary-box {
            background-color: #e8f4f8;
            border-left: 4px solid #0066cc;
            padding: 10px;
            margin: 10px 0;
            border-radius: 4px;
        }
        .source-badge {
            display: inline-block;
            background-color: #007bff;
            color: white;
            padding: 5px 10px;
            border-radius: 20px;
            font-size: 12px;
            margin: 5px 5px 5px 0;
        }
        .stat-box {
            background-color: #f0f2f6;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            margin: 10px;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'last_update' not in st.session_state:
    st.session_state.last_update = None
if 'articles' not in st.session_state:
    st.session_state.articles = None
if 'summarizer_loaded' not in st.session_state:
    st.session_state.summarizer_loaded = False

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")

    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Last Updated", value=st.session_state.last_update or "Never")
    with col2:
        if st.button("🔄 Refresh Now", use_container_width=True):
            st.rerun()

    st.divider()

    st.subheader("📂 News Categories")
    selected_categories = st.multiselect(
        "Select categories to display:",
        options=list(RSS_FEEDS.keys()),
        default=list(RSS_FEEDS.keys())
    )

    st.subheader("🎯 Options")
    show_summaries = st.checkbox("Show AI Summaries", value=True)
    max_articles_display = st.slider("Max articles to display:", 1, 20, MAX_ARTICLES)

    st.divider()

    # ✅ AUTO REFRESH FIXED
    auto_refresh = st.checkbox("Auto-refresh every 5 minutes", value=False)

    if auto_refresh:
        st.info(f"♻️ Auto-refreshing every {REFRESH_INTERVAL} seconds")
        st_autorefresh(interval=REFRESH_INTERVAL * 1000, key="auto_refresh")

# ---------------- MAIN CONTENT ----------------

st.markdown(f"## {APP_TITLE}")
st.markdown("_Powered by AI - Intelligent News Gathering and Summarization_")

col1, col2, col3 = st.columns(3)

with st.spinner("📡 Fetching latest news..."):
    try:
        filtered_feeds = {k: v for k, v in RSS_FEEDS.items() if k in selected_categories}

        if not filtered_feeds:
            st.warning("Please select at least one category.")
            st.stop()

        articles = get_news(feed_urls=filtered_feeds)

        if not articles:
            st.error("Failed to fetch news. Please try again later.")
            st.stop()

        articles = articles[:max_articles_display]

        st.session_state.last_update = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Statistics
        with col1:
            st.markdown(f"""
                <div class="stat-box">
                    <h4>📊 Total Articles</h4>
                    <h2>{len(articles)}</h2>
                </div>
            """, unsafe_allow_html=True)

        with col2:
            unique_sources = len(set([a.get("source", "Unknown") for a in articles]))
            st.markdown(f"""
                <div class="stat-box">
                    <h4>📰 Sources</h4>
                    <h2>{unique_sources}</h2>
                </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
                <div class="stat-box">
                    <h4>🕐 Updated</h4>
                    <h2>Just Now</h2>
                </div>
            """, unsafe_allow_html=True)

        st.divider()

        # Summarization
        if show_summaries:
            with st.spinner("🤖 Generating AI summaries..."):
                try:
                    summarizer = get_summarizer(model_name=SUMMARIZATION_MODEL)
                    articles = summarizer.summarize_articles(articles)
                except Exception as e:
                    st.warning(f"⚠️ Summarization unavailable: {str(e)[:100]}")

        # Display Articles
        st.subheader("📰 Latest Articles")

        for idx, article in enumerate(articles, 1):
            with st.container():
                st.markdown(f"### {idx}. {article['title']}")
                st.write(article.get("description", "")[:300] + "...")

                if show_summaries and "summary" in article:
                    st.info(f"🤖 {article['summary']}")

                if article.get("url"):
                    st.markdown(f"[🔗 Read Full Article]({article['url']})")

                st.divider()

    except Exception as e:
        st.error(f"❌ Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown(
    f"""
    <div style='text-align: center; color: #888; font-size: 12px;'>
        <p>📰 AI News Intelligence Engine</p>
        <p>Last refresh: {st.session_state.last_update or "Never"}</p>
    </div>
    """,
    unsafe_allow_html=True
)
