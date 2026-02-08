"""
Advanced News Fetcher for Indian Stock Market
Integrates with real news sources and APIs
"""

import asyncio
import aiohttp
from typing import List, Dict
from datetime import datetime
import feedparser
import os
from bs4 import BeautifulSoup

class NewsAPIFetcher:
    """Fetch news from News API"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://newsapi.org/v2/everything"
    
    async def fetch_stock_news(self, stock_symbol: str, company_name: str) -> List[Dict]:
        """Fetch news for a specific stock"""
        params = {
            'q': f'"{company_name}" OR {stock_symbol}',
            'language': 'en',
            'sortBy': 'publishedAt',
            'apiKey': self.api_key,
            'pageSize': 10
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(self.base_url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    return data.get('articles', [])
        return []
    
    async def fetch_market_news(self) -> List[Dict]:
        """Fetch general Indian market news"""
        params = {
            'q': 'India stock market OR NSE OR BSE OR Sensex OR Nifty',
            'language': 'en',
            'sortBy': 'publishedAt',
            'apiKey': self.api_key,
            'pageSize': 20
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(self.base_url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    return data.get('articles', [])
        return []


class RSSFeedFetcher:
    """Fetch news from RSS feeds of Indian financial sources"""
    
    FEEDS = {
        'Economic Times': 'https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms',
        'Moneycontrol': 'https://www.moneycontrol.com/rss/marketreports.xml',
        'Business Standard': 'https://www.business-standard.com/rss/markets-106.rss',
        'Financial Express': 'https://www.financialexpress.com/market/rss',
        'Mint': 'https://www.livemint.com/rss/markets',
    }
    
    def fetch_feed(self, feed_name: str, feed_url: str) -> List[Dict]:
        """Fetch and parse RSS feed"""
        try:
            feed = feedparser.parse(feed_url)
            articles = []
            
            for entry in feed.entries[:10]:  # Limit to 10 most recent
                articles.append({
                    'title': entry.get('title', ''),
                    'description': entry.get('summary', entry.get('description', '')),
                    'url': entry.get('link', ''),
                    'published': entry.get('published', ''),
                    'source': feed_name
                })
            
            return articles
        except Exception as e:
            print(f"Error fetching {feed_name}: {e}")
            return []
    
    async def fetch_all_feeds(self) -> List[Dict]:
        """Fetch all RSS feeds"""
        all_articles = []
        
        for feed_name, feed_url in self.FEEDS.items():
            articles = self.fetch_feed(feed_name, feed_url)
            all_articles.extend(articles)
        
        return all_articles


class FinnhubFetcher:
    """Fetch news from Finnhub API"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://finnhub.io/api/v1"
    
    async def fetch_stock_news(self, symbol: str) -> List[Dict]:
        """Fetch company news from Finnhub"""
        # Note: Finnhub uses different symbol format for Indian stocks
        # Example: RELIANCE.NS for NSE
        nse_symbol = f"{symbol}.NS"
        
        params = {
            'symbol': nse_symbol,
            'token': self.api_key
        }
        
        async with aiohttp.ClientSession() as session:
            url = f"{self.base_url}/company-news"
            async with session.get(url, params=params) as response:
                if response.status == 200:
                    return await response.json()
        return []
    
    async def fetch_market_news(self) -> List[Dict]:
        """Fetch general market news"""
        params = {
            'category': 'general',
            'token': self.api_key
        }
        
        async with aiohttp.ClientSession() as session:
            url = f"{self.base_url}/news"
            async with session.get(url, params=params) as response:
                if response.status == 200:
                    news = await response.json()
                    # Filter for Indian market news
                    return [n for n in news if 'india' in n.get('summary', '').lower()]
        return []


class AlphaVantageFetcher:
    """Fetch news from Alpha Vantage API"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://www.alphavantage.co/query"
    
    async def fetch_stock_news(self, symbol: str) -> List[Dict]:
        """Fetch news sentiment for a stock"""
        params = {
            'function': 'NEWS_SENTIMENT',
            'tickers': symbol,
            'apikey': self.api_key
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(self.base_url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    return data.get('feed', [])
        return []


class MoneycontrolScraper:
    """Scrape news from Moneycontrol (use responsibly with rate limiting)"""
    
    BASE_URL = "https://www.moneycontrol.com"
    
    async def fetch_stock_news(self, stock_name: str) -> List[Dict]:
        """Scrape stock-specific news from Moneycontrol"""
        # This is a simplified example - actual implementation would need
        # proper HTML parsing and error handling
        
        search_url = f"{self.BASE_URL}/stocks/company_info/stock_news.php"
        
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(search_url) as response:
                    if response.status == 200:
                        html = await response.text()
                        soup = BeautifulSoup(html, 'html.parser')
                        
                        # Parse news items (structure varies, adjust as needed)
                        news_items = []
                        # Add parsing logic here
                        
                        return news_items
            except Exception as e:
                print(f"Error scraping Moneycontrol: {e}")
        
        return []


class UnifiedNewsFetcher:
    """Unified interface for all news sources"""
    
    def __init__(self, 
                 news_api_key: str = None,
                 finnhub_api_key: str = None,
                 alpha_vantage_key: str = None):
        
        self.fetchers = []
        
        if news_api_key:
            self.fetchers.append(NewsAPIFetcher(news_api_key))
        
        if finnhub_api_key:
            self.fetchers.append(FinnhubFetcher(finnhub_api_key))
        
        if alpha_vantage_key:
            self.fetchers.append(AlphaVantageFetcher(alpha_vantage_key))
        
        # RSS feeds don't need API keys
        self.rss_fetcher = RSSFeedFetcher()
    
    async def fetch_all_news(self, stock_symbol: str = None, 
                            company_name: str = None) -> List[Dict]:
        """Fetch news from all available sources"""
        all_news = []
        
        # Fetch from RSS feeds
        rss_news = await self.rss_fetcher.fetch_all_feeds()
        all_news.extend(rss_news)
        
        # Fetch from API sources
        tasks = []
        for fetcher in self.fetchers:
            if stock_symbol and hasattr(fetcher, 'fetch_stock_news'):
                tasks.append(fetcher.fetch_stock_news(stock_symbol, company_name))
            elif hasattr(fetcher, 'fetch_market_news'):
                tasks.append(fetcher.fetch_market_news())
        
        if tasks:
            results = await asyncio.gather(*tasks, return_exceptions=True)
            for result in results:
                if isinstance(result, list):
                    all_news.extend(result)
        
        return all_news


# Usage example
async def example_usage():
    """Example of how to use the unified news fetcher"""
    
    # Get API keys from environment variables
    news_api_key = os.getenv('NEWS_API_KEY')
    finnhub_key = os.getenv('FINNHUB_API_KEY')
    alpha_vantage_key = os.getenv('ALPHA_VANTAGE_API_KEY')
    
    # Create unified fetcher
    fetcher = UnifiedNewsFetcher(
        news_api_key=news_api_key,
        finnhub_api_key=finnhub_key,
        alpha_vantage_key=alpha_vantage_key
    )
    
    # Fetch news for a specific stock
    news = await fetcher.fetch_all_news(
        stock_symbol="RELIANCE",
        company_name="Reliance Industries"
    )
    
    print(f"Fetched {len(news)} news articles")
    for article in news[:5]:
        print(f"- {article.get('title', 'No title')}")


if __name__ == "__main__":
    asyncio.run(example_usage())
