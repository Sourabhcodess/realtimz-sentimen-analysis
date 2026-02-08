from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
import asyncio
from collections import defaultdict
import json

app = FastAPI(title="Indian Stock Sentiment Analysis API")

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage (replace with PostgreSQL in production)
news_database = []
sentiment_history = defaultdict(list)

# Indian stock symbols (Nifty 50 sample)
INDIAN_STOCKS = {
    "RELIANCE": "Reliance Industries",
    "TCS": "Tata Consultancy Services",
    "HDFCBANK": "HDFC Bank",
    "INFY": "Infosys",
    "ICICIBANK": "ICICI Bank",
    "HINDUNILVR": "Hindustan Unilever",
    "ITC": "ITC Limited",
    "SBIN": "State Bank of India",
    "BHARTIARTL": "Bharti Airtel",
    "KOTAKBANK": "Kotak Mahindra Bank",
    "LT": "Larsen & Toubro",
    "AXISBANK": "Axis Bank",
    "BAJFINANCE": "Bajaj Finance",
    "ASIANPAINT": "Asian Paints",
    "MARUTI": "Maruti Suzuki",
    "TITAN": "Titan Company",
    "WIPRO": "Wipro",
    "ULTRACEMCO": "UltraTech Cement",
    "NESTLEIND": "Nestle India",
    "TECHM": "Tech Mahindra"
}

class NewsItem(BaseModel):
    id: str
    title: str
    content: str
    source: str
    timestamp: datetime
    stocks_mentioned: List[str]
    sentiment: str  # positive, negative, neutral
    sentiment_score: float
    url: Optional[str] = None

class SentimentResponse(BaseModel):
    stock: str
    overall_sentiment: str
    sentiment_score: float
    news_count: int
    recent_news: List[NewsItem]
    historical_trend: List[dict]

class MarketOverview(BaseModel):
    timestamp: datetime
    positive_count: int
    negative_count: int
    neutral_count: int
    top_positive_stocks: List[dict]
    top_negative_stocks: List[dict]

# Simple sentiment analysis (replace with FinBERT in production)
def analyze_sentiment(text: str) -> tuple[str, float]:
    """
    Basic sentiment analysis. In production, use FinBERT or similar models.
    """
    text_lower = text.lower()
    
    positive_words = [
        'surge', 'profit', 'growth', 'gain', 'rise', 'up', 'high', 'bullish',
        'strong', 'positive', 'beat', 'exceeded', 'milestone', 'record',
        'upgrade', 'buy', 'outperform', 'rally', 'jump', 'soar', 'boost'
    ]
    
    negative_words = [
        'loss', 'fall', 'drop', 'decline', 'down', 'low', 'bearish', 'weak',
        'negative', 'miss', 'concern', 'risk', 'sell', 'downgrade', 'crash',
        'slump', 'plunge', 'worry', 'underperform', 'cut', 'slash'
    ]
    
    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)
    
    total = positive_count + negative_count
    if total == 0:
        return "neutral", 0.0
    
    score = (positive_count - negative_count) / total
    
    if score > 0.2:
        return "positive", score
    elif score < -0.2:
        return "negative", score
    else:
        return "neutral", score

def extract_stock_mentions(text: str) -> List[str]:
    """
    Extract mentioned Indian stock symbols from text
    """
    mentioned = []
    text_upper = text.upper()
    
    for symbol, name in INDIAN_STOCKS.items():
        if symbol in text_upper or name.upper() in text_upper:
            mentioned.append(symbol)
    
    return mentioned

# Sample news data generator (simulates real-time news)
async def generate_sample_news():
    """
    Generate sample news items. In production, replace with actual news API
    """
    sample_headlines = [
        ("RELIANCE reports strong Q4 earnings, profit up 15%", "Economic Times", "RELIANCE"),
        ("TCS wins major banking contract worth $500M", "Business Standard", "TCS"),
        ("HDFCBANK faces regulatory scrutiny over lending practices", "Moneycontrol", "HDFCBANK"),
        ("INFY announces dividend of Rs 32 per share", "Mint", "INFY"),
        ("ICICIBANK Q3 results beat estimates, NPA reduces", "LiveMint", "ICICIBANK"),
        ("ITC's FMCG segment shows robust growth", "ET Now", "ITC"),
        ("SBIN plans to raise Rs 10,000 crore via bonds", "Financial Express", "SBIN"),
        ("BHARTIARTL 5G rollout ahead of schedule", "PTI", "BHARTIARTL"),
        ("MARUTI faces production delays due to chip shortage", "Reuters India", "MARUTI"),
        ("TITAN launches new luxury watch collection", "Business Today", "TITAN"),
    ]
    
    import random
    from uuid import uuid4
    
    while True:
        await asyncio.sleep(30)  # Generate news every 30 seconds
        
        headline, source, stock = random.choice(sample_headlines)
        
        sentiment, score = analyze_sentiment(headline)
        
        news_item = NewsItem(
            id=str(uuid4()),
            title=headline,
            content=headline + " " + "This is sample content for demonstration purposes.",
            source=source,
            timestamp=datetime.now(),
            stocks_mentioned=[stock],
            sentiment=sentiment,
            sentiment_score=score,
            url=f"https://example.com/news/{uuid4()}"
        )
        
        news_database.append(news_item)
        
        # Keep only last 1000 news items
        if len(news_database) > 1000:
            news_database.pop(0)
        
        # Update sentiment history
        for stock in news_item.stocks_mentioned:
            sentiment_history[stock].append({
                "timestamp": news_item.timestamp.isoformat(),
                "sentiment": sentiment,
                "score": score
            })
            
            # Keep only last 100 entries per stock
            if len(sentiment_history[stock]) > 100:
                sentiment_history[stock].pop(0)

@app.on_event("startup")
async def startup_event():
    """
    Start background task for news generation
    """
    asyncio.create_task(generate_sample_news())

@app.get("/")
async def root():
    return {
        "message": "Indian Stock Sentiment Analysis API",
        "version": "1.0",
        "endpoints": ["/stocks", "/sentiment/{stock}", "/market-overview", "/news"]
    }

@app.get("/stocks")
async def get_stocks():
    """
    Get list of supported Indian stocks
    """
    return {
        "stocks": [
            {"symbol": symbol, "name": name}
            for symbol, name in INDIAN_STOCKS.items()
        ]
    }

@app.get("/sentiment/{stock}", response_model=SentimentResponse)
async def get_stock_sentiment(stock: str):
    """
    Get sentiment analysis for a specific stock
    """
    stock = stock.upper()
    
    if stock not in INDIAN_STOCKS:
        raise HTTPException(status_code=404, detail="Stock not found")
    
    # Filter news for this stock
    stock_news = [
        news for news in news_database
        if stock in news.stocks_mentioned
    ]
    
    if not stock_news:
        return SentimentResponse(
            stock=stock,
            overall_sentiment="neutral",
            sentiment_score=0.0,
            news_count=0,
            recent_news=[],
            historical_trend=[]
        )
    
    # Calculate overall sentiment
    sentiment_scores = [news.sentiment_score for news in stock_news]
    avg_score = sum(sentiment_scores) / len(sentiment_scores)
    
    if avg_score > 0.2:
        overall = "positive"
    elif avg_score < -0.2:
        overall = "negative"
    else:
        overall = "neutral"
    
    # Get recent news (last 10)
    recent = sorted(stock_news, key=lambda x: x.timestamp, reverse=True)[:10]
    
    return SentimentResponse(
        stock=stock,
        overall_sentiment=overall,
        sentiment_score=avg_score,
        news_count=len(stock_news),
        recent_news=recent,
        historical_trend=sentiment_history.get(stock, [])[-20:]  # Last 20 data points
    )

@app.get("/market-overview", response_model=MarketOverview)
async def get_market_overview():
    """
    Get overall market sentiment overview
    """
    if not news_database:
        return MarketOverview(
            timestamp=datetime.now(),
            positive_count=0,
            negative_count=0,
            neutral_count=0,
            top_positive_stocks=[],
            top_negative_stocks=[]
        )
    
    # Count sentiments
    positive = [n for n in news_database if n.sentiment == "positive"]
    negative = [n for n in news_database if n.sentiment == "negative"]
    neutral = [n for n in news_database if n.sentiment == "neutral"]
    
    # Calculate stock-wise sentiment
    stock_sentiments = defaultdict(list)
    for news in news_database:
        for stock in news.stocks_mentioned:
            stock_sentiments[stock].append(news.sentiment_score)
    
    stock_avg = {
        stock: sum(scores) / len(scores)
        for stock, scores in stock_sentiments.items()
    }
    
    sorted_stocks = sorted(stock_avg.items(), key=lambda x: x[1], reverse=True)
    
    top_positive = [
        {"stock": stock, "score": score, "name": INDIAN_STOCKS[stock]}
        for stock, score in sorted_stocks[:5] if score > 0
    ]
    
    top_negative = [
        {"stock": stock, "score": score, "name": INDIAN_STOCKS[stock]}
        for stock, score in sorted_stocks[-5:] if score < 0
    ]
    
    return MarketOverview(
        timestamp=datetime.now(),
        positive_count=len(positive),
        negative_count=len(negative),
        neutral_count=len(neutral),
        top_positive_stocks=top_positive,
        top_negative_stocks=top_negative
    )

@app.get("/news")
async def get_all_news(limit: int = 50):
    """
    Get all recent news items
    """
    sorted_news = sorted(news_database, key=lambda x: x.timestamp, reverse=True)
    return {
        "news": sorted_news[:limit],
        "total": len(news_database)
    }

@app.post("/analyze")
async def analyze_custom_text(text: str):
    """
    Analyze sentiment of custom text
    """
    sentiment, score = analyze_sentiment(text)
    stocks = extract_stock_mentions(text)
    
    return {
        "text": text,
        "sentiment": sentiment,
        "score": score,
        "stocks_mentioned": stocks
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
