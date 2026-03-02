"""
回测引擎
"""
import pandas as pd
import numpy as np
from typing import Dict, List
from datetime import datetime


class BacktestEngine:
    """简单的回测引擎"""
    
    def __init__(self, initial_capital: float = 100000.0):
        self.initial_capital = initial_capital
        self.capital = initial_capital
        self.positions = {}
        self.trades = []
        
    def run_backtest(self, data: pd.DataFrame, signals: pd.DataFrame) -> Dict:
        """
        运行回测
        
        Args:
            data: 价格数据
            signals: 包含 signal_type 列的信号数据
        
        Returns:
            回测结果统计
        """
        df = data.copy()
        df['signal'] = signals['signal_type']
        
        position = 0  # 持仓数量
        cash = self.initial_capital
        equity_curve = []
        
        for i, row in df.iterrows():
            price = row['close']
            signal = row['signal']
            
            # 买入信号
            if signal == 1 and position == 0:
                position = cash / price * 0.95  # 留5%现金
                cash -= position * price
                self.trades.append({
                    'date': i,
                    'action': 'BUY',
                    'price': price,
                    'quantity': position
                })
            
            # 卖出信号
            elif signal == -1 and position > 0:
                cash += position * price
                self.trades.append({
                    'date': i,
                    'action': 'SELL',
                    'price': price,
                    'quantity': position
                })
                position = 0
            
            # 计算当前权益
            current_equity = cash + position * price
            equity_curve.append(current_equity)
        
        df['equity'] = equity_curve
        
        return self._calculate_metrics(df)
    
    def _calculate_metrics(self, df: pd.DataFrame) -> Dict:
        """计算回测指标"""
        final_equity = df['equity'].iloc[-1]
        total_return = (final_equity - self.initial_capital) / self.initial_capital * 100
        
        # 计算最大回撤
        cummax = df['equity'].cummax()
        drawdown = (df['equity'] - cummax) / cummax
        max_drawdown = drawdown.min() * 100
        
        # 计算夏普比率（简化版）
        returns = df['equity'].pct_change().dropna()
        sharpe_ratio = returns.mean() / returns.std() * np.sqrt(252) if len(returns) > 1 else 0
        
        return {
            'initial_capital': self.initial_capital,
            'final_equity': final_equity,
            'total_return': f"{total_return:.2f}%",
            'max_drawdown': f"{max_drawdown:.2f}%",
            'sharpe_ratio': f"{sharpe_ratio:.2f}",
            'total_trades': len(self.trades),
            'win_rate': self._calculate_win_rate(),
        }
    
    def _calculate_win_rate(self) -> str:
        """计算胜率"""
        if len(self.trades) < 2:
            return "N/A"
        
        profits = []
        for i in range(0, len(self.trades) - 1, 2):
            if i + 1 < len(self.trades):
                buy_price = self.trades[i]['price']
                sell_price = self.trades[i + 1]['price']
                profit = (sell_price - buy_price) / buy_price
                profits.append(profit)
        
        if not profits:
            return "N/A"
        
        wins = sum(1 for p in profits if p > 0)
        return f"{wins / len(profits) * 100:.1f}%"
