"""
MACD 交易策略
"""
import pandas as pd
import numpy as np
from typing import Dict, List


class MACDStrategy:
    """MACD 金叉死叉策略"""
    
    def __init__(self, fast=12, slow=26, signal=9):
        self.fast = fast
        self.slow = slow
        self.signal = signal
    
    def calculate_macd(self, data: pd.DataFrame) -> pd.DataFrame:
        """计算 MACD 指标"""
        df = data.copy()
        
        # 计算 EMA
        ema_fast = df['close'].ewm(span=self.fast, adjust=False).mean()
        ema_slow = df['close'].ewm(span=self.slow, adjust=False).mean()
        
        # MACD 线
        df['macd'] = ema_fast - ema_slow
        
        # 信号线
        df['signal'] = df['macd'].ewm(span=self.signal, adjust=False).mean()
        
        # MACD 柱状图
        df['histogram'] = df['macd'] - df['signal']
        
        return df
    
    def generate_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        """生成交易信号"""
        df = self.calculate_macd(data)
        
        # 初始化信号列
        df['signal_type'] = 0  # 0: 无信号, 1: 买入, -1: 卖出
        
        # MACD 金叉：MACD 线上穿信号线
        df.loc[(df['macd'] > df['signal']) & 
               (df['macd'].shift(1) <= df['signal'].shift(1)), 'signal_type'] = 1
        
        # MACD 死叉：MACD 线下穿信号线
        df.loc[(df['macd'] < df['signal']) & 
               (df['macd'].shift(1) >= df['signal'].shift(1)), 'signal_type'] = -1
        
        return df
    
    def get_latest_signal(self, data: pd.DataFrame) -> Dict:
        """获取最新信号"""
        signals = self.generate_signals(data)
        latest = signals.iloc[-1]
        
        return {
            'date': latest.name,
            'close': latest['close'],
            'macd': latest['macd'],
            'signal': latest['signal'],
            'histogram': latest['histogram'],
            'signal_type': '买入' if latest['signal_type'] == 1 else 
                          '卖出' if latest['signal_type'] == -1 else '持仓',
        }
