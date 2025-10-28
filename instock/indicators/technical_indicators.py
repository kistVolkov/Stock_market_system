import pandas as pd
import talib
import numpy as np

class TechnicalIndicators:
    """Calculate technical indicators using TA-Lib"""
    
    @staticmethod
    def calculate_ma(df, periods=[5, 10, 20, 50, 200]):
        """Calculate Moving Averages"""
        for period in periods:
            df[f'MA{period}'] = talib.SMA(df['close'], timeperiod=period)
        return df
    
    @staticmethod
    def calculate_macd(df, fastperiod=12, slowperiod=26, signalperiod=9):
        """Calculate MACD"""
        df['MACD'], df['MACD_signal'], df['MACD_hist'] = talib.MACD(
            df['close'], 
            fastperiod=fastperiod,
            slowperiod=slowperiod,
            signalperiod=signalperiod
        )
        return df
    
    @staticmethod
    def calculate_rsi(df, period=14):
        """Calculate RSI"""
        df[f'RSI{period}'] = talib.RSI(df['close'], timeperiod=period)
        return df
    
    @staticmethod
    def calculate_bollinger_bands(df, period=20, nbdevup=2, nbdevdn=2):
        """Calculate Bollinger Bands"""
        df['BB_upper'], df['BB_middle'], df['BB_lower'] = talib.BBANDS(
            df['close'],
            timeperiod=period,
            nbdevup=nbdevup,
            nbdevdn=nbdevdn
        )
        return df
    
    @staticmethod
    def calculate_stochastic(df, fastk_period=14, slowk_period=3, slowd_period=3):
        """Calculate Stochastic Oscillator"""
        df['STOCH_K'], df['STOCH_D'] = talib.STOCH(
            df['high'],
            df['low'],
            df['close'],
            fastk_period=fastk_period,
            slowk_period=slowk_period,
            slowd_period=slowd_period
        )
        return df
    
    @staticmethod
    def calculate_atr(df, period=14):
        """Calculate Average True Range"""
        df[f'ATR{period}'] = talib.ATR(df['high'], df['low'], df['close'], timeperiod=period)
        return df
    
    @staticmethod
    def calculate_adx(df, period=14):
        """Calculate ADX"""
        df[f'ADX{period}'] = talib.ADX(df['high'], df['low'], df['close'], timeperiod=period)
        return df
    
    @staticmethod
    def calculate_cci(df, period=14):
        """Calculate Commodity Channel Index"""
        df[f'CCI{period}'] = talib.CCI(df['high'], df['low'], df['close'], timeperiod=period)
        return df
    
    @staticmethod
    def calculate_obv(df):
        """Calculate On-Balance Volume"""
        df['OBV'] = talib.OBV(df['close'], df['volume'])
        return df
    
    @staticmethod
    def calculate_all_indicators(df):
        """Calculate all technical indicators"""
        df = TechnicalIndicators.calculate_ma(df)
        df = TechnicalIndicators.calculate_macd(df)
        df = TechnicalIndicators.calculate_rsi(df)
        df = TechnicalIndicators.calculate_bollinger_bands(df)
        df = TechnicalIndicators.calculate_stochastic(df)
        df = TechnicalIndicators.calculate_atr(df)
        df = TechnicalIndicators.calculate_adx(df)
        df = TechnicalIndicators.calculate_cci(df)
        df = TechnicalIndicators.calculate_obv(df)
        return df
    
    @staticmethod
    def detect_candlestick_patterns(df):
        """Detect candlestick patterns"""
        patterns = {
            'CDL_DOJI': talib.CDLDOJI(df['open'], df['high'], df['low'], df['close']),
            'CDL_HAMMER': talib.CDLHAMMER(df['open'], df['high'], df['low'], df['close']),
            'CDL_ENGULFING': talib.CDLENGULFING(df['open'], df['high'], df['low'], df['close']),
            'CDL_MORNINGSTAR': talib.CDLMORNINGSTAR(df['open'], df['high'], df['low'], df['close']),
            'CDL_EVENINGSTAR': talib.CDLEVENINGSTAR(df['open'], df['high'], df['low'], df['close']),
            'CDL_3BLACKCROWS': talib.CDL3BLACKCROWS(df['open'], df['high'], df['low'], df['close']),
            'CDL_3WHITESOLDIERS': talib.CDL3WHITESOLDIERS(df['open'], df['high'], df['low'], df['close']),
        }
        
        for name, pattern in patterns.items():
            df[name] = pattern
        
        return df