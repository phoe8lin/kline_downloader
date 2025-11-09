# 快速开始指南

## 5分钟上手

### 1. 确保环境准备就绪

```bash
# 检查Python版本
/opt/anaconda3/envs/trade/bin/python --version

# 确保Clash代理运行在7890端口
curl -x http://127.0.0.1:7890 https://www.binance.com
```

### 2. 安装依赖

```bash
cd /Volumes/external/trade/kline_downloader

# 安装TA-Lib系统依赖（仅首次需要）
brew install ta-lib

# 安装Python依赖
/opt/anaconda3/envs/trade/bin/python -m pip install -r requirements.txt
```

### 3. 启动程序

```bash
# 方式1：使用启动脚本（推荐）
./run.sh

# 方式2：直接运行
/opt/anaconda3/envs/trade/bin/python -m streamlit run download_app.py
```

### 4. 使用程序

程序会自动在浏览器中打开 http://localhost:8501

**基本操作流程：**

1. **左侧边栏设置**
   - 选择交易所：Binance / OKX / Bybit
   - 选择市场：现货 / 永续合约
   - 输入交易对：BTC + USDT
   - 选择时间周期：1h
   - 设置时间范围：最近30天

2. **获取数据**
   - 点击"🚀 获取数据"按钮
   - 等待数据加载完成

3. **添加技术指标**（可选）
   - 在"技术指标"区域选择想要的指标
   - 例如：SMA、EMA、RSI、MACD
   - 点击"计算指标"

4. **查看数据**
   - 查看交互式K线图表
   - 浏览数据表格
   - 查看统计信息

5. **导出数据**
   - 选择格式：CSV / Excel / JSON
   - 点击对应的下载按钮

## 常用场景示例

### 场景1：下载BTC现货1小时K线

```
交易所: Binance
市场类型: 现货
基础货币: BTC
计价货币: USDT
时间周期: 1h
时间范围: 最近30天
```

### 场景2：分析ETH永续合约带指标

```
交易所: OKX
市场类型: 永续合约
基础货币: ETH
计价货币: USDT
时间周期: 4h
时间范围: 最近90天
技术指标: SMA, EMA, RSI, MACD, BBANDS
```

### 场景3：批量下载多个币种

对每个币种重复以下步骤：
1. 修改基础货币（如BTC → ETH → SOL）
2. 点击获取数据
3. 下载CSV文件
4. 继续下一个币种

## 故障排除

### 问题1：无法连接交易所

**解决方案：**
```bash
# 检查Clash是否运行
ps aux | grep clash

# 测试代理
curl -x http://127.0.0.1:7890 https://www.google.com
```

### 问题2：TA-Lib导入失败

**解决方案：**
```bash
# 重新安装TA-Lib
brew reinstall ta-lib
/opt/anaconda3/envs/trade/bin/python -m pip uninstall TA-Lib
/opt/anaconda3/envs/trade/bin/python -m pip install --no-cache-dir TA-Lib
```

### 问题3：数据获取失败

**检查清单：**
- [ ] 交易对名称是否正确（BTC不是btc）
- [ ] 时间范围是否合理（不要太久远）
- [ ] 网络连接是否正常
- [ ] 查看logs/kline_downloader.log日志

### 问题4：程序启动失败

**解决方案：**
```bash
# 检查端口是否被占用
lsof -i :8501

# 如果被占用，杀掉进程或换端口
/opt/anaconda3/envs/trade/bin/python -m streamlit run download_app.py --server.port 8502
```

## 高级技巧

### 技巧1：自定义指标参数

虽然GUI使用默认参数，但你可以修改`indicator_calculator.py`中的默认值：

```python
'RSI': {
    'name': '相对强弱指标',
    'params': {'timeperiod': 14},  # 改为你想要的周期
    'function': 'RSI'
}
```

### 技巧2：批量处理脚本

创建一个Python脚本自动化下载：

```python
from exchange_manager import ExchangeManager

manager = ExchangeManager({'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'})
manager.initialize_exchange('binance', 'spot')

symbols = ['BTC', 'ETH', 'SOL', 'BNB']
for base in symbols:
    symbol = f"{base}/USDT"
    df = manager.fetch_ohlcv(symbol, '1h', limit=1000)
    df.to_csv(f"{base}_USDT_1h.csv", index=False)
    print(f"Downloaded {base}")
```

### 技巧3：修改代理设置

编辑`config.yaml`：

```yaml
proxy:
  http: "http://127.0.0.1:你的端口"
  https: "http://127.0.0.1:你的端口"
```

## 性能优化

- **大量数据**：分批下载，每次不超过90天
- **多个币种**：使用脚本批量处理而不是GUI
- **指标计算**：只选择需要的指标，避免全选
- **图表显示**：减少显示的数据条数（50-200条）

## 下一步

- 阅读完整的[README.md](README.md)
- 查看[技术文档](docs/)（如果有）
- 尝试不同的交易所和市场类型
- 探索更多技术指标组合

## 获取帮助

- 查看日志文件：`logs/kline_downloader.log`
- 检查配置文件：`config.yaml`
- 运行测试脚本：`python test_basic.py`
