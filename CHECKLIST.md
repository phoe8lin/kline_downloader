# K线数据下载器 - 使用前检查清单

## 📋 安装前检查

- [ ] Python环境已安装 (`/opt/anaconda3/envs/trade/bin/python`)
- [ ] Homebrew已安装 (用于安装TA-Lib)
- [ ] Clash代理已安装并配置

## 🔧 安装步骤

- [ ] 进入项目目录: `cd /Volumes/external/trade/kline_downloader`
- [ ] 运行安装脚本: `./install.sh`
- [ ] 或手动安装:
  - [ ] 安装TA-Lib: `brew install ta-lib`
  - [ ] 安装Python依赖: `pip install -r requirements.txt`
  - [ ] 创建目录: `mkdir -p data logs`
  - [ ] 设置权限: `chmod +x run.sh install.sh`

## ✅ 启动前检查

- [ ] Clash代理已启动
- [ ] 代理端口为7890（或已在config.yaml中修改）
- [ ] 测试代理: `curl -x http://127.0.0.1:7890 https://www.google.com`
- [ ] 测试Python环境: `/opt/anaconda3/envs/trade/bin/python --version`

## 🚀 首次使用

- [ ] 运行测试脚本: `/opt/anaconda3/envs/trade/bin/python test_basic.py`
- [ ] 启动程序: `./run.sh`
- [ ] 浏览器打开: http://localhost:8501
- [ ] 尝试获取少量数据（如最近7天）
- [ ] 测试指标计算功能
- [ ] 测试数据导出功能

## 📊 功能测试

### 数据获取测试
- [ ] Binance现货数据
- [ ] Binance期货数据
- [ ] OKX现货数据
- [ ] OKX永续合约数据
- [ ] Bybit现货数据
- [ ] Bybit永续合约数据

### 时间周期测试
- [ ] 1分钟 (1m)
- [ ] 5分钟 (5m)
- [ ] 15分钟 (15m)
- [ ] 1小时 (1h)
- [ ] 4小时 (4h)
- [ ] 1天 (1d)

### 指标计算测试
- [ ] SMA (简单移动平均)
- [ ] EMA (指数移动平均)
- [ ] RSI (相对强弱指标)
- [ ] MACD
- [ ] BBANDS (布林带)
- [ ] 其他指标

### 数据导出测试
- [ ] CSV格式导出
- [ ] Excel格式导出
- [ ] JSON格式导出

## 🔍 问题排查

### 如果无法连接交易所
- [ ] 检查Clash是否运行: `ps aux | grep clash`
- [ ] 检查代理端口: `lsof -i :7890`
- [ ] 测试代理连接: `curl -x http://127.0.0.1:7890 https://api.binance.com/api/v3/ping`
- [ ] 检查config.yaml中的代理设置

### 如果TA-Lib报错
- [ ] 检查系统依赖: `brew list ta-lib`
- [ ] 重新安装: `brew reinstall ta-lib`
- [ ] 重新安装Python包: `pip install --no-cache-dir TA-Lib`
- [ ] 检查Python版本兼容性

### 如果数据获取失败
- [ ] 检查交易对名称格式
- [ ] 检查时间范围是否合理
- [ ] 查看日志文件: `cat logs/kline_downloader.log`
- [ ] 尝试减少数据量
- [ ] 检查网络连接

### 如果程序无法启动
- [ ] 检查端口占用: `lsof -i :8501`
- [ ] 检查Python路径是否正确
- [ ] 检查依赖是否完整安装
- [ ] 查看错误信息

## 📚 学习资源

- [ ] 阅读README.md了解详细功能
- [ ] 阅读QUICKSTART.md快速上手
- [ ] 查看example_usage.py学习代码使用
- [ ] 运行test_basic.py了解测试方法

## 🎯 使用建议

### 新手建议
- [ ] 从小数据量开始（如最近7天）
- [ ] 先测试单个交易所
- [ ] 先使用现货市场
- [ ] 逐步添加技术指标
- [ ] 熟悉界面后再批量操作

### 进阶使用
- [ ] 使用脚本批量下载多个币种
- [ ] 自定义指标参数
- [ ] 结合其他分析工具
- [ ] 定期备份重要数据
- [ ] 建立自己的数据库

## ⚠️ 注意事项

- [ ] 确保有足够的磁盘空间
- [ ] 注意API请求频率限制
- [ ] 定期清理旧数据
- [ ] 备份重要配置文件
- [ ] 关注日志文件大小

## 📞 获取帮助

如果遇到问题:
1. [ ] 查看本检查清单
2. [ ] 阅读README.md和QUICKSTART.md
3. [ ] 查看日志文件
4. [ ] 运行测试脚本
5. [ ] 检查配置文件

## ✨ 完成标志

当你完成以下所有项目，说明系统已经可以正常使用：

- [ ] 安装完成且无错误
- [ ] 测试脚本运行成功
- [ ] GUI界面正常打开
- [ ] 成功获取至少一个交易所的数据
- [ ] 成功计算至少一个技术指标
- [ ] 成功导出数据文件

---

**祝你使用愉快！** 🎉
