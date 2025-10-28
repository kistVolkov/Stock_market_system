import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from nsepython import *
import logging

logger = logging.getLogger(__name__)

class IndianStockData:
    """Fetch Indian stock market data"""
    
    def __init__(self):
        self.nse_suffix = ".NS"  # NSE stocks
        self.bse_suffix = ".BO"  # BSE stocks
    
    def get_nse_stock_list(self):
        """Get list of NSE stocks"""
        try:
            # Get NIFTY 500 stocks (most comprehensive)
            nifty_500 = nse_get_index_list(index="NIFTY 500")
            return [stock['symbol'] for stock in nifty_500]
        except Exception as e:
            logger.error(f"Error fetching NSE stock list: {e}")
            return []
    
    def get_stock_data(self, symbol, exchange='NSE', period='1y', interval='1d'):
        """
        Fetch historical stock data
        
        Args:
            symbol: Stock symbol (e.g., 'RELIANCE')
            exchange: 'NSE' or 'BSE'
            period: '1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max'
            interval: '1m', '2m', '5m', '15m', '30m', '60m', '90m', '1h', '1d', '5d', '1wk', '1mo', '3mo'
        
        Returns:
            pandas DataFrame with OHLCV data
        """
        try:
            # Add exchange suffix
            ticker = f"{symbol}{self.nse_suffix if exchange == 'NSE' else self.bse_suffix}"
            
            # Fetch data
            stock = yf.Ticker(ticker)
            df = stock.history(period=period, interval=interval)
            
            if df.empty:
                logger.warning(f"No data found for {ticker}")
                return None
            
            # Rename columns to match original system
            df = df.rename(columns={
                'Open': 'open',
                'High': 'high',
                'Low': 'low',
                'Close': 'close',
                'Volume': 'volume'
            })
            
            df['symbol'] = symbol
            df['date'] = df.index
            
            return df[['date', 'symbol', 'open', 'high', 'low', 'close', 'volume']]
            
        except Exception as e:
            logger.error(f"Error fetching data for {symbol}: {e}")
            return None
    
    def get_stock_info(self, symbol, exchange='NSE'):
        """Get stock fundamental information"""
        try:
            ticker = f"{symbol}{self.nse_suffix if exchange == 'NSE' else self.bse_suffix}"
            stock = yf.Ticker(ticker)
            info = stock.info
            
            return {
                'symbol': symbol,
                'company_name': info.get('longName', ''),
                'sector': info.get('sector', ''),
                'industry': info.get('industry', ''),
                'market_cap': info.get('marketCap', 0),
                'pe_ratio': info.get('trailingPE', 0),
                'pb_ratio': info.get('priceToBook', 0),
                'dividend_yield': info.get('dividendYield', 0),
                'eps': info.get('trailingEps', 0),
                'book_value': info.get('bookValue', 0),
                '52_week_high': info.get('fiftyTwoWeekHigh', 0),
                '52_week_low': info.get('fiftyTwoWeekLow', 0)
            }
        except Exception as e:
            logger.error(f"Error fetching info for {symbol}: {e}")
            return None
    
    def get_index_data(self, index_name='NIFTY 50', period='1y'):
        """Get index data"""
        index_mapping = {
            'NIFTY 50': '^NSEI',
            'NIFTY BANK': '^NSEBANK',
            'SENSEX': '^BSESN',
            'NIFTY IT': '^CNXIT',
            'NIFTY AUTO': '^CNXAUTO'
        }
        
        try:
            ticker = index_mapping.get(index_name, '^NSEI')
            index = yf.Ticker(ticker)
            df = index.history(period=period)
            
            df = df.rename(columns={
                'Open': 'open',
                'High': 'high',
                'Low': 'low',
                'Close': 'close',
                'Volume': 'volume'
            })
            
            df['index_name'] = index_name
            df['date'] = df.index
            
            return df[['date', 'index_name', 'open', 'high', 'low', 'close', 'volume']]
            
        except Exception as e:
            logger.error(f"Error fetching index data for {index_name}: {e}")
            return None
    
    def get_live_price(self, symbol, exchange='NSE'):
        """Get current live price"""
        try:
            if exchange == 'NSE':
                quote = nsefetch(f"https://www.nseindia.com/api/quote-equity?symbol={symbol}")
                return {
                    'symbol': symbol,
                    'price': quote['priceInfo']['lastPrice'],
                    'change': quote['priceInfo']['change'],
                    'pChange': quote['priceInfo']['pChange'],
                    'volume': quote['preOpenMarket']['totalTradedVolume']
                }
            else:
                ticker = f"{symbol}{self.nse_suffix if exchange == 'NSE' else self.bse_suffix}"
                stock = yf.Ticker(ticker)
                data = stock.info
                return {
                    'symbol': symbol,
                    'price': data.get('currentPrice', 0),
                    'change': data.get('regularMarketChange', 0),
                    'pChange': data.get('regularMarketChangePercent', 0),
                    'volume': data.get('volume', 0)
                }
        except Exception as e:
            logger.error(f"Error fetching live price for {symbol}: {e}")
            return None

# Example usage
if __name__ == "__main__":
    fetcher = IndianStockData()
    
    # Fetch data for Reliance
    df = fetcher.get_stock_data('RELIANCE', exchange='NSE', period='1mo')
    print(df.head())
    
    # Get stock info
    info = fetcher.get_stock_info('TCS')
    print(info)