# 测试数据说明

本目录包含所有测试生成的K线数据文件。

## 📁 文件分类

### 现货市场数据 (2025-11-07)

#### BTC/USDT 现货
- `binance_btc_usdt_20251107_1min.csv` (123KB) - Binance现货1分钟K线
- `okx_btc_usdt_20251107_1min.csv` (122KB) - OKX现货1分钟K线
- `bybit_btc_usdt_20251107_1min.csv` (119KB) - Bybit现货1分钟K线

**数据特征**:
- 数据条数: 1440条/文件
- 时间范围: 2025-11-07 00:00 - 23:59 (北京时间)
- 数据完整性: 100%

#### IMX/USDT 现货
- `imx_usdt_20251107_1min_with_indicators.csv` (441KB) - 1分钟K线+技术指标
- `imx_usdt_20251107_1min_with_indicators.xlsx` (257KB) - Excel格式
- `imx_usdt_20251107_1h_with_indicators.csv` (2.8KB) - 1小时K线+技术指标
- `imx_usdt_20251107_1h_with_indicators.xlsx` (7.1KB) - Excel格式
- `imx_1min_20251107.csv` (108KB) - 基础1分钟K线
- `imx_usdt_1h_20251107_fixed.csv` (2.0KB) - 测试文件
- `imx_usdt_1h_20251107_success.csv` (1.9KB) - 测试文件

**数据特征**:
- 1分钟数据: 1440条
- 1小时数据: 24条
- 包含技术指标: SMA, EMA, RSI, MACD, BBANDS, STOCH, ATR

---

### 永续合约数据 (2024-10-15)

#### BTC/USDT 永续合约
- `binance_future_btc_usdt_20241015_1min.csv` (340KB) - Binance永续合约
- `okx_swap_btc_usdt_20241015_1min.csv` (339KB) - OKX永续合约
- `bybit_linear_btc_usdt_20241015_1min.csv` (347KB) - Bybit永续合约

**数据特征**:
- 数据条数: 1440条/文件
- 时间范围: 2024-10-15 00:00 - 23:59 (北京时间)
- 数据完整性: 100%
- 包含技术指标: SMA, EMA, RSI, MACD, BBANDS

**市场类型说明**:
- Binance: `future` (永续合约)
- OKX: `swap` (永续合约)
- Bybit: `linear` (USDT永续合约)

---

## 📊 数据结构

### 基础K线数据列

所有CSV文件都包含以下基础列：

| 列名 | 类型 | 说明 |
|------|------|------|
| datetime | datetime64[ns, Asia/Shanghai] | 时间（北京时间） |
| timestamp | int64 | 时间戳（毫秒） |
| open | float64 | 开盘价 |
| high | float64 | 最高价 |
| low | float64 | 最低价 |
| close | float64 | 收盘价 |
| volume | float64 | 成交量 |

### 技术指标列（带indicators的文件）

额外包含的技术指标列：

| 列名 | 说明 |
|------|------|
| SMA_20 | 20周期简单移动平均线 |
| EMA_20 | 20周期指数移动平均线 |
| RSI_14 | 14周期相对强弱指标 |
| MACD | MACD指标 |
| MACD_signal | MACD信号线 |
| MACD_hist | MACD柱状图 |
| BB_upper | 布林带上轨 |
| BB_middle | 布林带中轨 |
| BB_lower | 布林带下轨 |
| STOCH_slowk | 随机指标K值 |
| STOCH_slowd | 随机指标D值 |
| ATR_14 | 14周期平均真实波幅 |

---

## 📈 数据统计

### 现货市场 (2025-11-07)

| 交易所 | 开盘价 | 收盘价 | 涨跌幅 | 成交量 |
|--------|--------|--------|--------|--------|
| Binance | 102,014.49 | 100,797.95 | -1.19% | 31,985.81 BTC |
| OKX | 102,014.00 | 100,802.50 | -1.19% | 11,376.52 BTC |
| Bybit | 102,005.30 | 100,794.50 | -1.19% | 10,823.46 BTC |

### 永续合约市场 (2024-10-15)

| 交易所 | 开盘价 | 收盘价 | 涨跌幅 | 成交量 |
|--------|--------|--------|--------|--------|
| Binance | 65,870.00 | 66,022.00 | +0.23% | 40,682.42 BTC |
| OKX | 65,878.00 | 66,023.10 | +0.22% | 13,486.37 BTC |
| Bybit | 65,874.33 | 66,022.16 | +0.22% | 23,771.16 BTC |

---

## 🔍 使用示例

### 读取CSV文件

```python
import pandas as pd

# 读取数据
df = pd.read_csv('test_data/binance_btc_usdt_20251107_1min.csv')

# 转换时间列
df['datetime'] = pd.to_datetime(df['datetime'])

# 查看数据
print(df.head())
print(f"数据条数: {len(df)}")
```

### 读取Excel文件

```python
import pandas as pd

# 读取Excel
df = pd.read_excel('test_data/imx_usdt_20251107_1min_with_indicators.xlsx')

# 查看技术指标
print(df[['datetime', 'close', 'SMA_20', 'RSI_14']].tail())
```

### 数据分析

```python
import pandas as pd
import matplotlib.pyplot as plt

# 读取数据
df = pd.read_csv('test_data/binance_btc_usdt_20251107_1min.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

# 绘制K线图
plt.figure(figsize=(12, 6))
plt.plot(df['datetime'], df['close'], label='Close Price')
plt.xlabel('Time')
plt.ylabel('Price (USDT)')
plt.title('BTC/USDT 1-minute K-line')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

### 对比分析

```python
import pandas as pd

# 读取现货和永续数据
spot = pd.read_csv('test_data/binance_btc_usdt_20251107_1min.csv')
futures = pd.read_csv('test_data/binance_future_btc_usdt_20241015_1min.csv')

# 计算统计信息
print("现货市场:")
print(f"  平均价格: {spot['close'].mean():.2f}")
print(f"  价格波动: {spot['close'].std():.2f}")

print("\n永续合约市场:")
print(f"  平均价格: {futures['close'].mean():.2f}")
print(f"  价格波动: {futures['close'].std():.2f}")
```

---

## 📝 注意事项

### 时区
- 所有datetime列都是**北京时间 (UTC+8)**
- CSV文件保留时区信息
- Excel文件已移除时区信息（Excel限制）

### 数据质量
- ✅ 所有数据100%完整
- ✅ 无重复数据
- ✅ 时间连续性正常
- ✅ 价格数据完整

### 文件大小
- 基础1分钟K线: 约120KB
- 带技术指标: 约340-440KB
- Excel格式: 约为CSV的60%

### 数据来源
- 所有数据通过CCXT库从交易所API获取
- 使用Clash代理 (127.0.0.1:7890)
- 自动分批获取（每批300条）

---

## 🔗 相关文档

- [测试脚本说明](../tests/README.md)
- [现货vs永续对比](../test_md/SPOT_VS_FUTURES_COMPARISON.md)
- [交易所对比](../test_md/EXCHANGE_COMPARISON.md)
- [项目主文档](../README.md)

---

**数据生成时间**: 2025-11-09  
**数据版本**: v1.1.0  
**数据状态**: ✅ 验证通过
