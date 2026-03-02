"""
MACD 策略示例
"""
import sys
sys.path.append('..')

from src.data.stock_data import StockData
from src.strategy.macd_strategy import MACDStrategy
from src.backtest.backtest_engine import BacktestEngine


def main():
    """运行 MACD 策略示例"""
    print("=" * 50)
    print("A股量化交易系统 - MACD策略示例")
    print("=" * 50)
    
    # 1. 获取数据
    stock_code = "000001.SZ"  # 平安银行
    print(f"\n📊 获取股票数据: {stock_code}")
    
    data_fetcher = StockData()
    df = data_fetcher.get_daily(stock_code, start="2023-01-01")
    
    if df is None or df.empty:
        print("❌ 数据获取失败")
        return
    
    print(f"✅ 获取到 {len(df)} 条数据")
    print(f"   日期范围: {df.index[0]} ~ {df.index[-1]}")
    
    # 2. 生成信号
    print("\n📈 生成 MACD 信号...")
    strategy = MACDStrategy(fast=12, slow=26, signal=9)
    signals = strategy.generate_signals(df)
    
    # 最新信号
    latest = strategy.get_latest_signal(df)
    print(f"\n📢 最新信号 ({latest['date']}):")
    print(f"   收盘价: ¥{latest['close']:.2f}")
    print(f"   MACD: {latest['macd']:.4f}")
    print(f"   信号线: {latest['signal']:.4f}")
    print(f"   柱状图: {latest['histogram']:.4f}")
    print(f"   交易信号: {latest['signal_type']}")
    
    # 3. 回测
    print("\n🔄 运行回测...")
    engine = BacktestEngine(initial_capital=100000)
    results = engine.run_backtest(df, signals)
    
    print("\n📊 回测结果:")
    print(f"   初始资金: ¥{results['initial_capital']:,.2f}")
    print(f"   最终权益: ¥{results['final_equity']:,.2f}")
    print(f"   总收益率: {results['total_return']}")
    print(f"   最大回撤: {results['max_drawdown']}")
    print(f"   夏普比率: {results['sharpe_ratio']}")
    print(f"   交易次数: {results['total_trades']}")
    print(f"   胜率: {results['win_rate']}")
    
    print("\n" + "=" * 50)
    print("示例运行完成！")
    print("=" * 50)


if __name__ == "__main__":
    main()
