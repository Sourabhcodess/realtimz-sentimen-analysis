import React, { useState, useEffect } from 'react';
import './App.css';

const API_BASE = 'http://localhost:8000';

function App() {
  const [stocks, setStocks] = useState([]);
  const [selectedStock, setSelectedStock] = useState(null);
  const [stockSentiment, setStockSentiment] = useState(null);
  const [marketOverview, setMarketOverview] = useState(null);
  const [allNews, setAllNews] = useState([]);
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState('overview');

  // Fetch available stocks
  useEffect(() => {
    fetch(`${API_BASE}/stocks`)
      .then(res => res.json())
      .then(data => setStocks(data.stocks))
      .catch(err => console.error('Error fetching stocks:', err));
  }, []);

  // Fetch market overview
  useEffect(() => {
    const fetchMarketOverview = () => {
      fetch(`${API_BASE}/market-overview`)
        .then(res => res.json())
        .then(data => setMarketOverview(data))
        .catch(err => console.error('Error fetching market overview:', err));
    };

    fetchMarketOverview();
    const interval = setInterval(fetchMarketOverview, 10000); // Update every 10 seconds
    return () => clearInterval(interval);
  }, []);

  // Fetch all news
  useEffect(() => {
    const fetchNews = () => {
      fetch(`${API_BASE}/news?limit=20`)
        .then(res => res.json())
        .then(data => setAllNews(data.news))
        .catch(err => console.error('Error fetching news:', err));
    };

    fetchNews();
    const interval = setInterval(fetchNews, 15000); // Update every 15 seconds
    return () => clearInterval(interval);
  }, []);

  // Fetch stock sentiment when selected
  useEffect(() => {
    if (selectedStock) {
      setLoading(true);
      fetch(`${API_BASE}/sentiment/${selectedStock}`)
        .then(res => res.json())
        .then(data => {
          setStockSentiment(data);
          setLoading(false);
        })
        .catch(err => {
          console.error('Error fetching stock sentiment:', err);
          setLoading(false);
        });
    }
  }, [selectedStock]);

  const getSentimentColor = (sentiment) => {
    switch(sentiment) {
      case 'positive': return '#10b981';
      case 'negative': return '#ef4444';
      default: return '#6b7280';
    }
  };

  const getSentimentIcon = (sentiment) => {
    switch(sentiment) {
      case 'positive': return '📈';
      case 'negative': return '📉';
      default: return '➡️';
    }
  };

  const formatTime = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleString('en-IN', { 
      timeZone: 'Asia/Kolkata',
      hour: '2-digit',
      minute: '2-digit',
      day: '2-digit',
      month: 'short'
    });
  };

  return (
    <div className="app">
      <header className="header">
        <h1>🇮🇳 Indian Stock Market Sentiment Analysis</h1>
        <p className="subtitle">Real-time news sentiment tracking for NSE/BSE</p>
      </header>

      <div className="tabs">
        <button 
          className={activeTab === 'overview' ? 'tab active' : 'tab'}
          onClick={() => setActiveTab('overview')}
        >
          Market Overview
        </button>
        <button 
          className={activeTab === 'stocks' ? 'tab active' : 'tab'}
          onClick={() => setActiveTab('stocks')}
        >
          Stock Analysis
        </button>
        <button 
          className={activeTab === 'news' ? 'tab active' : 'tab'}
          onClick={() => setActiveTab('news')}
        >
          Live News Feed
        </button>
      </div>

      <div className="content">
        {activeTab === 'overview' && marketOverview && (
          <div className="overview-section">
            <h2>Market Sentiment Overview</h2>
            
            <div className="sentiment-stats">
              <div className="stat-card positive">
                <div className="stat-icon">📈</div>
                <div className="stat-value">{marketOverview.positive_count}</div>
                <div className="stat-label">Positive News</div>
              </div>
              
              <div className="stat-card neutral">
                <div className="stat-icon">➡️</div>
                <div className="stat-value">{marketOverview.neutral_count}</div>
                <div className="stat-label">Neutral News</div>
              </div>
              
              <div className="stat-card negative">
                <div className="stat-icon">📉</div>
                <div className="stat-value">{marketOverview.negative_count}</div>
                <div className="stat-label">Negative News</div>
              </div>
            </div>

            <div className="top-movers">
              <div className="mover-section">
                <h3>📈 Most Positive Sentiment</h3>
                {marketOverview.top_positive_stocks.map((stock, idx) => (
                  <div key={idx} className="mover-item positive-mover">
                    <span className="mover-symbol">{stock.stock}</span>
                    <span className="mover-name">{stock.name}</span>
                    <span className="mover-score">+{(stock.score * 100).toFixed(1)}%</span>
                  </div>
                ))}
              </div>

              <div className="mover-section">
                <h3>📉 Most Negative Sentiment</h3>
                {marketOverview.top_negative_stocks.map((stock, idx) => (
                  <div key={idx} className="mover-item negative-mover">
                    <span className="mover-symbol">{stock.stock}</span>
                    <span className="mover-name">{stock.name}</span>
                    <span className="mover-score">{(stock.score * 100).toFixed(1)}%</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {activeTab === 'stocks' && (
          <div className="stocks-section">
            <div className="stock-selector">
              <h2>Select a Stock</h2>
              <div className="stock-grid">
                {stocks.map(stock => (
                  <button
                    key={stock.symbol}
                    className={selectedStock === stock.symbol ? 'stock-button selected' : 'stock-button'}
                    onClick={() => setSelectedStock(stock.symbol)}
                  >
                    <div className="stock-symbol">{stock.symbol}</div>
                    <div className="stock-name">{stock.name}</div>
                  </button>
                ))}
              </div>
            </div>

            {loading && <div className="loading">Loading sentiment data...</div>}

            {stockSentiment && !loading && (
              <div className="stock-details">
                <div className="sentiment-header">
                  <h2>{selectedStock} - {stocks.find(s => s.symbol === selectedStock)?.name}</h2>
                  <div 
                    className="overall-sentiment"
                    style={{ backgroundColor: getSentimentColor(stockSentiment.overall_sentiment) }}
                  >
                    {getSentimentIcon(stockSentiment.overall_sentiment)} {stockSentiment.overall_sentiment.toUpperCase()}
                    <div className="sentiment-score">
                      Score: {(stockSentiment.sentiment_score * 100).toFixed(1)}%
                    </div>
                  </div>
                </div>

                <div className="news-count">
                  📰 {stockSentiment.news_count} news articles analyzed
                </div>

                {stockSentiment.historical_trend.length > 0 && (
                  <div className="historical-trend">
                    <h3>Sentiment Trend</h3>
                    <div className="trend-chart">
                      {stockSentiment.historical_trend.map((point, idx) => (
                        <div 
                          key={idx} 
                          className="trend-bar"
                          style={{
                            height: `${Math.abs(point.score) * 100}px`,
                            backgroundColor: getSentimentColor(point.sentiment),
                            marginTop: point.score < 0 ? '50px' : 'auto'
                          }}
                          title={`${formatTime(point.timestamp)}: ${point.sentiment}`}
                        />
                      ))}
                    </div>
                  </div>
                )}

                <div className="recent-news">
                  <h3>Recent News</h3>
                  {stockSentiment.recent_news.map(news => (
                    <div key={news.id} className="news-card">
                      <div className="news-header">
                        <span 
                          className="news-sentiment"
                          style={{ color: getSentimentColor(news.sentiment) }}
                        >
                          {getSentimentIcon(news.sentiment)}
                        </span>
                        <span className="news-source">{news.source}</span>
                        <span className="news-time">{formatTime(news.timestamp)}</span>
                      </div>
                      <div className="news-title">{news.title}</div>
                      <div className="news-stocks">
                        {news.stocks_mentioned.map(stock => (
                          <span key={stock} className="stock-tag">{stock}</span>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}

        {activeTab === 'news' && (
          <div className="news-feed">
            <h2>Live News Feed</h2>
            <div className="news-stream">
              {allNews.map(news => (
                <div key={news.id} className="news-card">
                  <div className="news-header">
                    <span 
                      className="news-sentiment"
                      style={{ color: getSentimentColor(news.sentiment) }}
                    >
                      {getSentimentIcon(news.sentiment)} {news.sentiment}
                    </span>
                    <span className="news-source">{news.source}</span>
                    <span className="news-time">{formatTime(news.timestamp)}</span>
                  </div>
                  <div className="news-title">{news.title}</div>
                  <div className="news-content">{news.content}</div>
                  <div className="news-stocks">
                    {news.stocks_mentioned.map(stock => (
                      <span key={stock} className="stock-tag">{stock}</span>
                    ))}
                  </div>
                  <div className="sentiment-bar">
                    <div 
                      className="sentiment-fill"
                      style={{
                        width: `${Math.abs(news.sentiment_score) * 100}%`,
                        backgroundColor: getSentimentColor(news.sentiment)
                      }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      <footer className="footer">
        <p>Data updates in real-time • Built for Indian Stock Market (NSE/BSE)</p>
        <p className="disclaimer">⚠️ This is for educational purposes. Not financial advice.</p>
      </footer>
    </div>
  );
}

export default App;
