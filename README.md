# A股量化交易系统

> 基于 Python 的 A 股量化交易框架

## 📁 项目结构

```
a-stock-quant/
├── src/              # 源代码
│   ├── data/         # 数据获取模块
│   ├── strategy/     # 策略模块
│   ├── backtest/     # 回测模块
│   └── trading/      # 交易执行模块
├── data/             # 数据存储
├── config/           # 配置文件
├── tests/            # 单元测试
└── docs/             # 文档
```

## 🚀 功能特性

- [x] A股数据获取（AKShare/Tushare）
- [x] 技术指标计算（TA-Lib）
- [x] 策略回测框架
- [ ] 实盘交易接口（QMT/Ptrade）
- [ ] 风险管理系统
- [ ] 可视化报表

## 📦 依赖安装

```bash
pip install -r requirements.txt
```

## 🔧 快速开始

```python
from src.data.stock_data import StockData
from src.strategy.macd_strategy import MACDStrategy

# 获取数据
data = StockData().get_daily('000001.SZ', start='2023-01-01')

# 运行策略
strategy = MACDStrategy()
signals = strategy.generate_signals(data)
```

## ⚠️ 免责声明

本项目仅供学习和研究使用，不构成投资建议。股市有风险，投资需谨慎。

---
*Created by OpenClaw AI Assistant*
