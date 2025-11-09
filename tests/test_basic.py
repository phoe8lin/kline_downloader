"""
基础功能测试脚本
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from exchange_manager import ExchangeManager
from indicator_calculator import IndicatorCalculator


def test_exchange():
    """测试交易所连接"""
    print("测试交易所连接...")
    print("时区: 北京时间 (Asia/Shanghai, UTC+8)\n")
    
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
    success = manager.initialize_exchange('binance', 'spot')
    
    if success:
        print("✓ 连接成功")
        df = manager.fetch_ohlcv('BTC/USDT', '1h', limit=10)
        print(f"✓ 获取数据: {len(df)} 条")
        print(df.head())
    else:
        print("✗ 连接失败")


def test_indicators():
    """测试指标计算"""
    print("\n测试指标计算...")
    calc = IndicatorCalculator()
    print(f"TA-Lib可用: {calc.is_available()}")
    print(f"可用指标: {len(calc.get_available_indicators())} 个")


if __name__ == "__main__":
    test_exchange()
    test_indicators()
