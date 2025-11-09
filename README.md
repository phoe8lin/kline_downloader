# K线数据下载器

一个功能完整的加密货币K线数据下载和分析工具，支持多个交易所，提供美观的GUI界面。

## ✨ 功能特点

- 🌐 **多交易所支持**：Binance、OKX、Bybit
- 📊 **市场类型**：现货和永续合约
- ⏰ **灵活时间周期**：1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w
- 🕐 **时区设置**：默认使用北京时间（UTC+8），可配置
- 📈 **技术指标计算**：基于TA-Lib的14种常用技术指标
- 📉 **交互式图表**：使用Plotly的专业K线图表
- 💾 **多格式导出**：CSV、Excel、JSON
- 🔒 **代理支持**：默认通过Clash代理访问

## 🚀 快速开始

### 环境要求

- Python 3.8+
- Clash代理（默认端口7890）

### 安装步骤

1. **克隆或下载项目**

```bash
cd /Volumes/external/trade/kline_downloader
```

2. **安装依赖**

```bash
/opt/anaconda3/envs/trade/bin/python -m pip install -r requirements.txt
```

注意：TA-Lib需要先安装系统依赖：

```bash
# macOS
brew install ta-lib

# 然后安装Python包
pip install TA-Lib
```

3. **配置代理**

编辑 `config.yaml` 文件，确保代理设置正确：

```yaml
proxy:
  http: "http://127.0.0.1:7890"
  https: "http://127.0.0.1:7890"
```

4. **启动程序**

```bash
chmod +x run.sh
./run.sh
```

或直接使用Python：

```bash
/opt/anaconda3/envs/trade/bin/python -m streamlit run download_app.py
```

程序将在浏览器中自动打开：http://localhost:8501

## 📖 使用指南

### 1. 数据获取

在左侧边栏设置：
- 选择交易所（Binance/OKX/Bybit）
- 选择市场类型（现货/永续合约）
- 输入交易对（如BTC/USDT）
- 选择时间周期
- 设置时间范围
- 点击"获取数据"

### 2. 技术指标

支持的指标包括：
- **趋势指标**：SMA、EMA、MACD、ADX
- **震荡指标**：RSI、STOCH、CCI、WILLR
- **波动指标**：BBANDS、ATR
- **成交量指标**：OBV
- **其他指标**：SAR、MOM、ROC

选择需要的指标后点击"计算指标"。

### 3. 数据可视化

- 交互式K线图表
- 可调整显示的数据条数
- 支持缩放和平移
- 悬停显示详细信息

### 4. 数据导出

支持三种格式：
- **CSV**：适合Excel和数据分析
- **Excel**：带格式的电子表格
- **JSON**：适合程序处理

## 📁 项目结构

```
kline_downloader/
├── download_app.py           # Streamlit GUI主程序
├── exchange_manager.py       # 交易所管理模块
├── indicator_calculator.py   # 技术指标计算模块
├── config.yaml              # 配置文件
├── requirements.txt         # Python依赖
├── run.sh                   # 启动脚本
├── README.md               # 说明文档
├── data/                   # 数据存储目录
└── logs/                   # 日志目录
```

## ⚙️ 配置说明

### config.yaml

```yaml
# 代理设置
proxy:
  http: "http://127.0.0.1:7890"
  https: "http://127.0.0.1:7890"

# 交易所配置
exchanges:
  binance:
    name: "Binance"
    spot_suffix: ""
    futures_suffix: ""
    
  okx:
    name: "OKX"
    spot_suffix: ""
    futures_suffix: "-SWAP"
    
  bybit:
    name: "Bybit"
    spot_suffix: ""
    futures_suffix: ""

# 数据存储路径
data_path: "./data"

# 时区设置（所有时间将转换为此时区）
timezone: "Asia/Shanghai"  # 北京时间 UTC+8

# 日志配置
logging:
  level: "INFO"
  file: "./logs/kline_downloader.log"
```

**时区说明**：
- 默认使用北京时间（Asia/Shanghai，UTC+8）
- 所有显示的时间都是北京时间
- 详细说明请查看 [TIMEZONE_INFO.md](TIMEZONE_INFO.md)

## 🔧 技术栈

- **数据获取**：CCXT
- **技术指标**：TA-Lib
- **GUI框架**：Streamlit
- **图表库**：Plotly
- **数据处理**：Pandas、NumPy

## 📝 注意事项

1. **代理设置**：确保Clash代理已启动并运行在7890端口
2. **交易对格式**：
   - Binance现货：BTC/USDT
   - Binance永续：BTC/USDT
   - OKX现货：BTC/USDT
   - OKX永续：BTC/USDT-SWAP
   - Bybit现货：BTC/USDT
   - Bybit永续：BTC/USDT
3. **数据限制**：单次请求最多1000条K线，程序会自动分批获取
4. **TA-Lib安装**：如果指标计算失败，请确保正确安装了TA-Lib

## 🐛 常见问题

### Q: 无法连接到交易所
A: 检查Clash代理是否正常运行，端口是否为7890

### Q: TA-Lib安装失败
A: 
```bash
# macOS
brew install ta-lib
pip install TA-Lib

# 如果还是失败，尝试
pip install --no-cache-dir TA-Lib
```

### Q: 获取数据失败
A: 
- 检查交易对格式是否正确
- 检查时间范围是否合理
- 查看日志文件了解详细错误

### Q: 图表显示不正常
A: 尝试减少显示的数据条数，或刷新页面

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📧 联系方式

如有问题或建议，请通过Issue联系。
