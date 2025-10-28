import pandas as pd
import numpy as np

class TradingStrategies:
    """Trading strategies for stock selection"""
    
    @staticmethod
    def golden_crossover(df):
        """Golden Cross: MA50 crosses above MA200"""
        if 'MA50' not in df.columns or 'MA200' not in df.columns:
            return False
        
        if len(df) < 2:
            return False
        
        # Check if MA50 crossed above MA200
        return (df['MA50'].iloc[-1] > df['MA200'].iloc[-1] and 
                df['MA50'].iloc[-2] <= df['MA200'].iloc[-2])
    
    @staticmethod
    def rsi_oversold(df, threshold=30):
        """RSI below threshold (oversold)"""
        if 'RSI14' not in df.columns:
            return False
        
        return df['RSI14'].iloc[-1] < threshold
    
    @staticmethod
    def rsi_overbought(df, threshold=70):
        """RSI above threshold (overbought)"""
        if 'RSI14' not in df.columns:
            return False
        
        return df['RSI14'].iloc[-1] > threshold
    
    @staticmethod
    def macd_bullish_crossover(df):
        """MACD crosses above signal line"""
        if 'MACD' not in df.columns or 'MACD_signal' not in df.columns:
            return False
        
        if len(df) < 2:
            return False
        
        return (df['MACD'].iloc[-1] > df['MACD_signal'].iloc[-1] and 
                df['MACD'].iloc[-2] <= df['MACD_signal'].iloc[-2])
    
    @staticmethod
    def volume_breakout(df, multiplier=2):
        """Volume breakout: Current volume > multiplier * average volume"""
        if len(df) < 20:
            return False
        
        avg_volume = df['volume'].iloc[-20:-1].mean()
        current_volume = df['volume'].iloc[-1]
        
        return current_volume > (avg_volume * multiplier)
    
    @staticmethod
    def breakout_52week_high(df):
        """Stock breaks 52-week high"""
        if len(df) < 252:  # Approx 1 year of trading days
            return False
        
        week_52_high = df['high'].iloc[-252:-1].max()
        current_price = df['close'].iloc[-1]
        
        return current_price > week_52_high
    
    @staticmethod
    def support_resistance_breakout(df, lookback=20):
        """Price breaks resistance level"""
        if len(df) < lookback + 1:
            return False
        
        resistance = df['high'].iloc[-lookback:-1].max()
        current_price = df['close'].iloc[-1]
        
        return current_price > resistance