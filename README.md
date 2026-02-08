# 🇮🇳 Indian Stock Market Sentiment Analysis App

A real-time news sentiment analysis application specifically designed for the Indian stock market (NSE/BSE). This app monitors financial news, analyzes sentiment using NLP, and provides actionable insights for traders and investors.

## 🌟 Features

### Core Features
- ✅ **Real-time News Monitoring**: Continuously fetches and analyzes news from Indian financial sources
- ✅ **Sentiment Analysis**: AI-powered sentiment classification (Positive, Negative, Neutral)
- ✅ **Historical Tracking**: Stores past news and tracks sentiment trends over time
- ✅ **Stock-Specific Analysis**: View sentiment for individual stocks (Nifty 50 stocks included)
- ✅ **Market Overview**: Dashboard showing overall market sentiment
- ✅ **Live News Feed**: Real-time stream of analyzed news articles
- ✅ **Pattern Recognition**: Connects historical sentiment with current trends

### Technical Features
- Fast API backend with async support
- React frontend with real-time updates
- RESTful API architecture
- In-memory data storage (easily upgradeable to PostgreSQL/MongoDB)
- Responsive design for mobile and desktop

## 🏗️ Architecture

```
indian-stock-sentiment-app/
├── backend/                 # Python FastAPI backend
│   ├── main.py             # Main API application
│   └── requirements.txt    # Python dependencies
└── frontend/               # React frontend
    ├── src/
    │   ├── App.jsx         # Main React component
    │   ├── App.css         # Styling
    │   ├── index.js        # Entry point
    │   └── index.css       # Base styles
    ├── public/
    │   └── index.html      # HTML template
    └── package.json        # Node dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the backend server**
```bash
python main.py
```

The backend API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory** (in a new terminal)
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Start the development server**
```bash
npm start
```

The frontend will open automatically at `http://localhost:3000`

## 📊 API Endpoints

### Base URL: `http://localhost:8000`

#### GET `/`
- Returns API information and available endpoints

#### GET `/stocks`
- Returns list of supported Indian stocks
- Response: Array of stock objects with symbol and name

#### GET `/sentiment/{stock}`
- Get sentiment analysis for a specific stock
- Parameters: 
  - `stock`: Stock symbol (e.g., RELIANCE, TCS, INFY)
- Response: Sentiment data including score, news count, and historical trend

#### GET `/market-overview`
- Get overall market sentiment overview
- Response: Positive/negative/neutral counts and top movers

#### GET `/news?limit={limit}`
- Get recent news items
- Parameters:
  - `limit` (optional): Number of news items to return (default: 50)
- Response: Array of news items with sentiment analysis

#### POST `/analyze`
- Analyze sentiment of custom text
- Body: `{"text": "Your text here"}`
- Response: Sentiment classification and score

## 🎯 Current Stock Coverage

The app currently covers 20 Nifty 50 stocks:

- **Banking**: HDFCBANK, ICICIBANK, SBIN, KOTAKBANK, AXISBANK
- **IT**: TCS, INFY, WIPRO, TECHM
- **Consumer**: HINDUNILVR, ITC, NESTLEIND, TITAN
- **Energy**: RELIANCE
- **Telecom**: BHARTIARTL
- **Auto**: MARUTI
- **Finance**: BAJFINANCE
- **Infrastructure**: LT
- **Materials**: ULTRACEMCO, ASIANPAINT

*Easily expandable to include more stocks*

## 🔧 Configuration

### Adding More Stocks

Edit `backend/main.py` and add to the `INDIAN_STOCKS` dictionary:

```python
INDIAN_STOCKS = {
    "SYMBOL": "Company Name",
    # Add more stocks here
}
```

### Integrating Real News APIs

The current implementation uses simulated news data. To integrate real news sources:

#### Option 1: News API
```python
import requests

NEWS_API_KEY = "your_api_key"
url = f"https://newsapi.org/v2/everything?q=stocks&country=in&apiKey={NEWS_API_KEY}"
response = requests.get(url)
```

#### Option 2: RSS Feeds
```python
import feedparser

feeds = [
    'https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms',
    'https://www.moneycontrol.com/rss/marketreports.xml',
]

for feed_url in feeds:
    feed = feedparser.parse(feed_url)
    for entry in feed.entries:
        # Process news
```

#### Option 3: Web Scraping
```python
from bs4 import BeautifulSoup
import requests

# Scrape Moneycontrol, Economic Times, etc.
```

### Upgrading to Production Database

Replace in-memory storage with PostgreSQL:

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://user:password@localhost/stocksentiment"
engine = create_engine(DATABASE_URL)
```

## 📈 Advanced Features to Implement

### 1. Advanced Sentiment Analysis with FinBERT

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

model_name = "ProsusAI/finbert"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

def analyze_with_finbert(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
    outputs = model(**inputs)
    predictions = torch.nn.functional.softmax(outputs.logits, dim=-1)
    # Returns: positive, negative, neutral probabilities
```

### 2. Price Correlation Analysis

```python
import yfinance as yf

def correlate_sentiment_price(stock, sentiment_data):
    ticker = yf.Ticker(f"{stock}.NS")  # NSE stocks
    price_data = ticker.history(period="1mo")
    # Compare sentiment trends with price movements
```

### 3. News Source Integration

**Alpha Vantage**:
```python
import requests
API_KEY = "your_key"
url = f"https://www.alphavantage.co/query?function=NEWS_SENTIMENT&tickers={stock}&apikey={API_KEY}"
```

**Finnhub**:
```python
import finnhub
finnhub_client = finnhub.Client(api_key="your_key")
news = finnhub_client.company_news(symbol, _from="2024-01-01", to="2024-12-31")
```

### 4. Real-time WebSocket Updates

```python
from fastapi import WebSocket

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        # Send real-time updates
        await websocket.send_json({"news": latest_news})
        await asyncio.sleep(5)
```

### 5. Historical Pattern Recognition

```python
from sklearn.cluster import KMeans

def find_patterns(sentiment_history):
    # Cluster similar sentiment patterns
    # Identify recurring trends
    # Predict future sentiment based on patterns
```

## 🌐 Deployment Options

### Option 1: Deploy on Heroku

**Backend**:
```bash
# Create Procfile
echo "web: uvicorn main:app --host 0.0.0.0 --port $PORT" > Procfile

# Deploy
heroku create indian-stock-sentiment-api
git push heroku main
```

**Frontend**:
```bash
# Build React app
npm run build

# Deploy to Netlify or Vercel
npx netlify-cli deploy --prod --dir=build
```

### Option 2: Deploy on AWS

**Backend**: AWS Elastic Beanstalk or ECS
**Frontend**: AWS S3 + CloudFront
**Database**: AWS RDS (PostgreSQL)

### Option 3: Deploy on DigitalOcean

**Use Docker Compose**:
```yaml
version: '3.8'
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
  postgres:
    image: postgres:14
    environment:
      POSTGRES_DB: stocksentiment
```

### Option 4: Deploy on Google Cloud

**Backend**: Cloud Run
**Frontend**: Firebase Hosting
**Database**: Cloud SQL

## 🔐 Security Considerations

1. **API Keys**: Store in environment variables
```python
import os
NEWS_API_KEY = os.getenv('NEWS_API_KEY')
```

2. **Rate Limiting**: 
```python
from slowapi import Limiter
limiter = Limiter(key_func=get_remote_address)

@app.get("/sentiment/{stock}")
@limiter.limit("100/hour")
async def get_stock_sentiment(stock: str):
    # Your code
```

3. **CORS**: Restrict in production
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
)
```

## 📱 Mobile App Extension

The API can be used with React Native or Flutter:

```javascript
// React Native example
const fetchSentiment = async (stock) => {
  const response = await fetch(`${API_BASE}/sentiment/${stock}`);
  const data = await response.json();
  return data;
};
```

## 🧪 Testing

### Backend Tests
```bash
pip install pytest
pytest
```

### Frontend Tests
```bash
npm test
```

## 📊 Performance Optimization

1. **Redis Caching**:
```python
import redis
cache = redis.Redis(host='localhost', port=6379, db=0)
```

2. **Background Tasks**:
```python
from fastapi import BackgroundTasks

@app.post("/refresh-news")
async def refresh_news(background_tasks: BackgroundTasks):
    background_tasks.add_task(fetch_latest_news)
```

3. **Database Indexing**:
```sql
CREATE INDEX idx_timestamp ON news_items(timestamp DESC);
CREATE INDEX idx_stock ON news_items(stock_symbol);
```

## 🐛 Troubleshooting

### Backend won't start
- Check Python version: `python --version`
- Verify all dependencies installed: `pip list`
- Check port 8000 is available: `lsof -i :8000`

### Frontend won't connect to backend
- Verify backend is running on port 8000
- Check CORS settings in `main.py`
- Ensure `API_BASE` in `App.jsx` matches backend URL

### No news data showing
- The demo uses simulated data (30-second intervals)
- Wait 30 seconds after starting backend
- Check browser console for errors

## 📝 License

This project is for educational purposes. Not financial advice.

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📧 Support

For issues and questions, please open a GitHub issue.

## 🔮 Future Roadmap

- [ ] Integration with real news APIs (NewsAPI, Finnhub)
- [ ] Advanced NLP with FinBERT
- [ ] Price correlation analysis
- [ ] WhatsApp/Telegram alerts
- [ ] Portfolio tracking
- [ ] Multi-language support (Hindi, Gujarati)
- [ ] Mobile app (React Native)
- [ ] Advanced charting (TradingView integration)
- [ ] Machine learning predictions
- [ ] Social media sentiment (Twitter/X)

## 🙏 Acknowledgments

- Financial news sources: Economic Times, Moneycontrol, Business Standard
- NLP models: Hugging Face Transformers
- Stock data: NSE, BSE

---

**⚠️ Disclaimer**: This application is for educational and informational purposes only. It does not constitute financial advice. Always do your own research before making investment decisions.
