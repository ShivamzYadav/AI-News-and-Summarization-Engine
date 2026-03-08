# GETTING STARTED GUIDE

## ⚡ Quick Start (5 minutes)

### 1️⃣ Windows Users
```bash
cd "c:\Users\yadav\OneDrive\Documents\Blackmagic Design\Desktop\hcl sample project"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

### 2️⃣ macOS/Linux Users
```bash
cd "path/to/project"
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

### 3️⃣ Or Use Setup Script
```bash
# Windows
setup.bat

# macOS/Linux
bash setup.sh

# Python
python setup.py
```

## 📱 Access the App

Once running, open your browser to:
```
http://localhost:8501
```

## 🎯 First Steps in the App

1. **Select Categories** - Choose news categories (Technology, Business, etc.)
2. **Enable Summarization** - Toggle AI summaries in sidebar
3. **Adjust Settings** - Set max articles and other options
4. **View News** - See articles with AI summaries
5. **Auto-Refresh** - Enable for automatic updates

## ⚙️ Configuration

Edit `config.py` to customize:
- RSS feeds and sources
- AI summarization model
- Refresh interval
- Display settings

## 🔧 Troubleshooting

### Issue: Module not found errors
```bash
pip install -r requirements.txt
```

### Issue: Model download is slow
The first run downloads a ~4GB AI model. This is normal and only happens once.

### Issue: Permission denied (macOS/Linux)
```bash
chmod +x setup.sh
bash setup.sh
```

### Issue: Port already in use
```bash
streamlit run app.py --server.port 8502
```

## 📚 Key Files

- **app.py** - Main Streamlit application
- **config.py** - Settings and configuration
- **news_fetcher.py** - News fetching logic
- **summarizer.py** - AI summarization engine
- **requirements.txt** - Python dependencies

## 🚀 Features Enabled

✅ Automatic news fetching
✅ AI-powered summarization
✅ Multi-source aggregation
✅ Category filtering
✅ Auto-refresh capability
✅ Statistics dashboard
✅ RSS feed support
✅ Responsive UI

## 💡 Tips

1. **Better Summaries**: Keep articles without extreme lengths
2. **Faster Loading**: Filter categories to reduce data
3. **GPU Support**: Uncomment device=0 in summarizer.py for faster AI
4. **Offline Mode**: Pre-download model: 
   ```bash
   python -c "from transformers import pipeline; pipeline('summarization')"
   ```

## 📞 Support

For issues:
1. Check README.md for detailed documentation
2. Review config.py for configuration options
3. Check internet connection for RSS feeds
4. Ensure Python 3.8+ is installed

---
Happy news reading! 📰
