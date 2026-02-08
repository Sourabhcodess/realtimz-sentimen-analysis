# 🚀 Quick Start Guide

## Get Started in 5 Minutes!

### Prerequisites
- Python 3.8+ installed
- Node.js 16+ installed

### Option 1: Automated Start (Easiest)

**On Mac/Linux:**
```bash
cd indian-stock-sentiment-app
chmod +x start.sh
./start.sh
```

**On Windows:**
```bash
cd indian-stock-sentiment-app
start.bat
```

The script will:
1. Set up Python virtual environment
2. Install all backend dependencies
3. Install all frontend dependencies
4. Start both servers automatically

Access the app at: **http://localhost:3000**

---

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install
npm start
```

Access the app at: **http://localhost:3000**

---

## What You'll See

### 1. Market Overview Tab
- Live sentiment statistics (Positive/Negative/Neutral)
- Top stocks with positive sentiment
- Top stocks with negative sentiment

### 2. Stock Analysis Tab
- Click any stock to see detailed analysis
- View sentiment score and trend
- Read recent news articles
- See historical sentiment patterns

### 3. Live News Feed Tab
- Real-time news stream
- Sentiment indicators for each article
- Source and timestamp information

---

## Features Demo

The app automatically generates sample news every 30 seconds to demonstrate:
- ✅ Real-time news monitoring
- ✅ Sentiment analysis (AI-powered)
- ✅ Historical trend tracking
- ✅ Stock-specific filtering
- ✅ Market overview dashboard

---

## Next Steps

### 1. Add Real News Sources
Edit `backend/main.py` and integrate actual news APIs:
- News API
- Finnhub
- Alpha Vantage
- RSS feeds

See `backend/news_fetcher.py` for implementation examples.

### 2. Upgrade Sentiment Analysis
Replace the basic sentiment function with FinBERT:
```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification
# Load FinBERT model
```

### 3. Add Database
Configure PostgreSQL for persistent storage:
```python
DATABASE_URL = "postgresql://user:pass@localhost/stocksentiment"
```

### 4. Deploy to Production
See `DEPLOYMENT.md` for detailed deployment guides:
- Docker deployment
- Heroku
- AWS
- Google Cloud
- DigitalOcean

---

## Customization

### Add More Stocks
Edit `backend/main.py`:
```python
INDIAN_STOCKS = {
    "YOUR_SYMBOL": "Company Name",
    # Add more...
}
```

### Change Update Frequency
Edit `backend/main.py`:
```python
async def generate_sample_news():
    while True:
        await asyncio.sleep(30)  # Change this value
```

### Modify UI Colors
Edit `frontend/src/App.css` to customize colors, fonts, and styling.

---

## Troubleshooting

**Backend won't start:**
- Check Python version: `python --version` (need 3.8+)
- Check if port 8000 is available

**Frontend won't start:**
- Check Node version: `node --version` (need 16+)
- Delete `node_modules` and run `npm install` again

**No news showing:**
- Wait 30 seconds after starting backend
- Check browser console for errors
- Verify backend is running at http://localhost:8000

---

## Documentation

- **README.md** - Full project documentation
- **DEPLOYMENT.md** - Deployment guides for all platforms
- **backend/news_fetcher.py** - Real news API integration examples

---

## API Endpoints

Test the backend API directly:

- Health check: http://localhost:8000/
- All stocks: http://localhost:8000/stocks
- Market overview: http://localhost:8000/market-overview
- Stock sentiment: http://localhost:8000/sentiment/RELIANCE
- All news: http://localhost:8000/news
- API docs: http://localhost:8000/docs

---

## Support

Questions? Issues?
1. Check the README.md for detailed documentation
2. Review the troubleshooting section
3. Check the console/terminal for error messages

---

**🎉 Enjoy analyzing Indian stock market sentiment in real-time!**
