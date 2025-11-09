# 时区说明文档

## 📅 时区设置

本程序**默认使用北京时间（Asia/Shanghai，UTC+8）**显示所有时间数据。

## 🕐 时间转换说明

### 原始数据
- 交易所API返回的时间戳是**UTC时间**（世界标准时间）
- 时间戳格式：毫秒级Unix时间戳

### 程序处理
1. 接收UTC时间戳
2. 转换为北京时间（UTC+8）
3. 在所有界面和导出文件中显示北京时间

### 示例对比

| UTC时间 | 北京时间 | 说明 |
|---------|---------|------|
| 2025-01-01 00:00:00 | 2025-01-01 08:00:00 | 北京时间早8小时 |
| 2025-01-01 12:00:00 | 2025-01-01 20:00:00 | 北京时间晚8小时 |
| 2025-01-01 16:00:00 | 2025-01-02 00:00:00 | 可能跨天 |

## ⚙️ 配置时区

### 方法1：修改配置文件（推荐）

编辑 `config.yaml`：

```yaml
# 时区设置（所有时间将转换为此时区）
timezone: "Asia/Shanghai"  # 北京时间 UTC+8
```

**其他常用时区**：
```yaml
timezone: "UTC"              # 世界标准时间
timezone: "America/New_York" # 美国东部时间
timezone: "Europe/London"    # 伦敦时间
timezone: "Asia/Tokyo"       # 东京时间
timezone: "Asia/Hong_Kong"   # 香港时间
```

### 方法2：代码中指定

```python
from exchange_manager import ExchangeManager

# 使用北京时间
manager = ExchangeManager(
    proxy_config={'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'},
    timezone='Asia/Shanghai'
)

# 使用UTC时间
manager = ExchangeManager(
    proxy_config={'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'},
    timezone='UTC'
)
```

## 📊 数据中的时间字段

### DataFrame列说明

```python
df = manager.fetch_ohlcv('BTC/USDT', '1h', limit=10)
print(df.columns)
# ['datetime', 'timestamp', 'open', 'high', 'low', 'close', 'volume']
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `datetime` | datetime64[ns, Asia/Shanghai] | **北京时间**，带时区信息 |
| `timestamp` | int64 | UTC时间戳（毫秒），原始数据 |
| `open` | float64 | 开盘价 |
| `high` | float64 | 最高价 |
| `low` | float64 | 最低价 |
| `close` | float64 | 收盘价 |
| `volume` | float64 | 成交量 |

### 查看时间信息

```python
# 查看第一条数据的时间
print(df['datetime'].iloc[0])
# 输出: 2025-01-01 08:00:00+08:00

# 查看时区信息
print(df['datetime'].dt.tz)
# 输出: Asia/Shanghai

# 转换为其他时区
df['datetime_utc'] = df['datetime'].dt.tz_convert('UTC')
df['datetime_tokyo'] = df['datetime'].dt.tz_convert('Asia/Tokyo')
```

## 🖥️ GUI界面显示

### 时区提示
在数据概览区域会显示：
```
⏰ 时区: 北京时间 (UTC+8)
```

### 时间格式
- **开始时间**: 2025-01-01 08:00
- **结束时间**: 2025-01-01 20:00
- 格式：`YYYY-MM-DD HH:MM`

## 📁 导出文件中的时间

### CSV文件
```csv
datetime,timestamp,open,high,low,close,volume
2025-01-01 08:00:00+08:00,1704067200000,42000.0,42100.0,41900.0,42050.0,1234.56
```

### Excel文件
- `datetime`列：显示为北京时间，带时区信息
- `timestamp`列：原始UTC时间戳

### JSON文件
```json
{
  "datetime": "2025-01-01T08:00:00+08:00",
  "timestamp": 1704067200000,
  "open": 42000.0,
  ...
}
```

## ⚠️ 注意事项

### 1. 时区一致性
- 程序内所有`datetime`字段都使用相同时区
- 建议在整个分析过程中保持时区一致

### 2. 时间戳保留
- `timestamp`字段始终保留原始UTC时间戳
- 可用于与其他系统对接或时区转换

### 3. 跨时区对比
如果需要对比不同时区的数据：
```python
# 方法1：统一转换为UTC
df['datetime_utc'] = df['datetime'].dt.tz_convert('UTC')

# 方法2：使用timestamp进行对比
df1['timestamp'] == df2['timestamp']
```

### 4. 夏令时
- 使用pytz时区名称（如'Asia/Shanghai'）会自动处理夏令时
- 中国不使用夏令时，全年UTC+8

## 🔍 验证时区设置

### 测试脚本

```python
from exchange_manager import ExchangeManager

proxy_config = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
manager.initialize_exchange('binance', 'spot')

df = manager.fetch_ohlcv('BTC/USDT', '1h', limit=1)

print("时区信息:", df['datetime'].dt.tz)
print("北京时间:", df['datetime'].iloc[0])
print("UTC时间戳:", df['timestamp'].iloc[0])
print("转换为UTC:", df['datetime'].iloc[0].tz_convert('UTC'))
```

### 预期输出

```
时区信息: Asia/Shanghai
北京时间: 2025-01-01 08:00:00+08:00
UTC时间戳: 1704067200000
转换为UTC: 2025-01-01 00:00:00+00:00
```

## 📚 常见问题

### Q1: 为什么选择北京时间？
A: 考虑到主要用户群体在中国，使用北京时间更符合使用习惯。

### Q2: 可以改为其他时区吗？
A: 可以，修改`config.yaml`中的`timezone`字段即可。

### Q3: 时区转换会影响数据准确性吗？
A: 不会。时区转换只是显示方式的改变，原始时间戳保持不变。

### Q4: 导出的CSV在Excel中时间显示不对？
A: Excel可能不识别时区信息。可以使用`timestamp`字段，或在Excel中手动调整。

### Q5: 如何去除时区信息？
A: 使用pandas的`dt.tz_localize(None)`方法：
```python
df['datetime_naive'] = df['datetime'].dt.tz_localize(None)
```

## 🔗 相关资源

- [Python时区处理文档](https://docs.python.org/3/library/zoneinfo.html)
- [Pandas时区处理](https://pandas.pydata.org/docs/user_guide/timeseries.html#time-zone-handling)
- [IANA时区数据库](https://www.iana.org/time-zones)

---

**最后更新**: 2025-11-09  
**版本**: 1.0.0
