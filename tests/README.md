# 测试文件说明

本目录包含K线数据下载器的各种测试脚本。

## 📁 文件列表

### 主要测试脚本

#### `test_all_exchanges_1min.py` ⭐⭐⭐ 强烈推荐
**测试所有交易所的1分钟历史K线数据获取能力**

功能：
- ✅ 测试Binance、OKX、Bybit三个交易所
- ✅ 获取2025-11-07 BTC/USDT的1分钟K线
- ✅ 数据质量检查（时间连续性、重复数据、缺失值）
- ✅ 横向对比分析
- ✅ 自动保存各交易所数据

运行方法：
```bash
/opt/anaconda3/envs/trade/bin/python tests/test_all_exchanges_1min.py
```

测试结果：
- ✅ Binance: 1440条，100%完整
- ✅ OKX: 1440条，100%完整
- ✅ Bybit: 1440条，100%完整

---

#### `test_imx_1107_1min_with_indicators.py` ⭐⭐ 推荐
**完整测试：获取OKX IMX/USDT 2025-11-07的1分钟K线并添加技术指标**

功能：
- ✅ 获取完整1440条1分钟K线数据
- ✅ 计算7个技术指标
- ✅ 数据分析和可视化
- ✅ 导出CSV和Excel文件

---

#### `test_imx_1107_with_indicators.py` ⭐ 推荐
**完整测试：获取OKX IMX/USDT 2025-11-07数据并添加技术指标（1小时K线版本）**

功能：
- ✅ 获取2025-11-07全天的1小时K线数据（24条）
- ✅ 计算5个技术指标（SMA、EMA、RSI、MACD、BBANDS）
- ✅ 数据分析和可视化预览
- ✅ 导出CSV和Excel文件
- ✅ 提供详细的分析摘要

运行方法：
```bash
cd /Volumes/external/trade/kline_downloader
/opt/anaconda3/envs/trade/bin/python tests/test_imx_1107_with_indicators.py
```

输出文件：
- `imx_usdt_20251107_1h_with_indicators.csv` - CSV格式数据
- `imx_usdt_20251107_1h_with_indicators.xlsx` - Excel格式数据

---

### 其他测试脚本

#### `test_basic.py`
基础功能测试，验证交易所连接和数据获取。

#### `test_imx_check.py`
检查IMX交易对是否存在，并获取最近的数据。

#### `test_imx_okx.py`
测试获取OKX IMX/USDT数据的基础脚本。

#### `test_imx_okx_final.py`
改进版的IMX数据获取测试。

#### `test_imx_1107.py`
测试获取2025-11-07数据的不同方法。

#### `test_imx_1107_1h.py`
测试不同时间周期（1h、4h、1d）获取数据。

## 🎯 测试结果总结

### 成功案例

**测试日期**: 2025-11-09  
**目标**: 获取OKX IMX/USDT 2025-11-07的K线数据

✅ **结果**:
- 成功获取24条1小时K线数据
- 时间范围: 2025-11-07 00:00:00 到 23:00:00（北京时间）
- 数据完整性: 100%
- 技术指标: 成功计算5个指标

📊 **数据统计**:
- 开盘价: 0.396500 USDT
- 收盘价: 0.434400 USDT
- 涨跌幅: +9.56%
- 最高价: 0.436000 USDT
- 最低价: 0.390000 USDT
- 总成交量: 1,476,555.22

📈 **技术指标分析**:
- RSI(14): 68.68 - 正常范围
- 布林带: 价格突破上轨，可能超买
- SMA(20): 0.417705
- EMA(20): 0.416406

## ⚠️ 重要说明

### 1分钟K线的限制

由于OKX API限制，**无法通过API获取历史日期的1分钟K线数据**。

| 时间周期 | 可获取历史范围 | 说明 |
|---------|---------------|------|
| 1m | 约5小时 | ❌ 仅限最近数据 |
| 5m | 约1-2天 | ⚠️ 短期历史 |
| 15m | 约3-7天 | ⚠️ 中期历史 |
| 1h | 约4-5天 | ✅ 推荐用于历史数据 |
| 4h | 约180-365天 | ✅ 长期历史 |
| 1d | 数年 | ✅ 完整历史 |

### 解决方案

**对于历史数据分析**:
- 使用1小时或更大时间周期
- 24条1小时数据可以覆盖全天
- 足够进行大部分技术分析

**对于1分钟级别数据**:
- 只能获取最近几小时的实时数据
- 如需历史1分钟数据，需要搭建实时采集系统
- 参考项目: `/Volumes/external/trade/binance_ws/`

## 🚀 快速开始

### 1. 测试基础功能
```bash
/opt/anaconda3/envs/trade/bin/python tests/test_basic.py
```

### 2. 检查交易对
```bash
/opt/anaconda3/envs/trade/bin/python tests/test_imx_check.py
```

### 3. 完整测试（推荐）
```bash
/opt/anaconda3/envs/trade/bin/python tests/test_imx_1107_with_indicators.py
```

## 📝 自定义测试

### 修改目标日期
编辑 `test_imx_1107_with_indicators.py`:
```python
target_date = '2025-11-07'  # 修改为你想要的日期
```

### 修改交易对
```python
symbol = 'IMX/USDT'  # 修改为其他交易对，如 'BTC/USDT'
```

### 修改时间周期
```python
timeframe='1h'  # 可选: '1m', '5m', '15m', '1h', '4h', '1d'
```

### 修改技术指标
```python
indicators_to_calculate = [
    'SMA',      # 简单移动平均线
    'EMA',      # 指数移动平均线
    'RSI',      # 相对强弱指标
    'MACD',     # MACD指标
    'BBANDS',   # 布林带
    'STOCH',    # 随机指标 (新增)
    'ATR',      # 平均真实波幅 (新增)
]
```

## 🔍 故障排查

### 问题1: 无法获取数据
**检查**:
- Clash代理是否运行在7890端口
- 日期是否在可获取范围内
- 交易对名称是否正确

### 问题2: TA-Lib未安装
**解决**:
```bash
brew install ta-lib
/opt/anaconda3/envs/trade/bin/pip install TA-Lib
```

### 问题3: 指标计算结果为NaN
**原因**: 数据量不足，某些指标需要更多历史数据
**解决**: 增加数据获取范围或使用更大的时间周期

## 📚 相关文档

- **BUG_FIX_SUMMARY.md** - Bug修复说明
- **TIMEZONE_INFO.md** - 时区设置说明
- **IMX_TEST_RESULT.md** - IMX测试详细结果
- **README.md** - 项目主文档

## 💡 最佳实践

1. **历史数据分析**: 使用1小时或1天K线
2. **实时监控**: 使用1分钟或5分钟K线
3. **回测**: 使用1天K线获取长期数据
4. **短线交易**: 使用1小时K线配合技术指标

---

**最后更新**: 2025-11-09  
**版本**: 1.0.1
