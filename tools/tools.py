import yfinance as yf
from langchain_community.tools import tool

@tool
def get_stock_data(ticker: str) -> str:
    """Fetches live stock price, PE ratio, 52w high/low for a given ticker"""
    stock = yf.Ticker(ticker)
    info = stock.info
    return f"""
    Company: {info.get('longName')}
    Current Price: ${info.get('currentPrice')}
    PE Ratio: {info.get('trailingPE')}
    52W High: ${info.get('fiftyTwoWeekHigh')}
    52W Low: ${info.get('fiftyTwoWeekLow')}
    Market Cap: ${info.get('marketCap'):,}
    """
    
@tool
def get_stock_news(ticker: str) -> str:
    """Fetches latest 5 news headlines for a stock ticker"""
    stock = yf.Ticker(ticker)
    news = stock.news[:5]
    headlines = [item['content'].get('description') for item in news]
    return "\n".join(headlines)
    