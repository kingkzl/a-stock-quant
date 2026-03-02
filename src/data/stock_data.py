"""
A股数据获取模块
支持 AKShare 和 Tushare 数据源
"""

import akshare as ak
import pandas as pd
from typing import Optional


class StockData:
    """股票数据获取类"""
    
    def __init__(self):
        self.data_source = "akshare"
    
    def get_daily(self, symbol: str, start: str, end: Optional[str] = None) -> pd.DataFrame:
        """
        获取日线数据
        
        Args:
            symbol: 股票代码 (如: '000001.SZ')
            start: 开始日期 (YYYY-MM-DD)
            end: 结束日期 (YYYY-MM-DD)
            
        Returns:
            DataFrame with columns: date, open, high, low, close, volume
        """
        # 转换代码格式
        code = symbol.split('.')[0]
        
        # 使用 AKShare 获取数据
        df = ak.stock_zh_a_hist(
            symbol=code,
            period="daily",
            start_date=start.replace('-', ''),
            end_date=end.replace('-', '') if end else None,
            adjust="qfq"  # 前复权
        )
        
        # 标准化列名
        df.columns = ['date', 'open', 'close', 'high', 'low', 'volume', 
                      'amount', 'amplitude', 'pct_change', 'change', 'turnover']
        
        return df[['date', 'open', 'high', 'low', 'close', 'volume']]
    
    def get_realtime(self, symbol: str) -> pd.DataFrame:
        """获取实时行情"""
        code = symbol.split('.')[0]
        return ak.stock_zh_a_spot_em()
    
    def get_stock_list(self) -> pd.DataFrame:
        """获取A股所有股票列表"""
        return ak.stock_zh_a_spot_em()
