"""
测试OKX永续合约数据获取（修复后）
"""

import sys
from pathlib import Path
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from exchange_manager import ExchangeManager
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

proxy_config = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

print("=" * 80)
print("测试OKX永续合约数据获取（修复后）")
print("=" * 80)
print()

try:
    manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
    
    print("初始化OKX永续合约...")
    success = manager.initialize_exchange('okx', 'futures')
    
    if not success:
        print("❌ 初始化失败")
        sys.exit(1)
    
    print("✅ 初始化成功")
    print()
    
    # 使用get_symbol获取正确的交易对格式
    symbol = manager.get_symbol('BTC', 'USDT', 'futures')
    print(f"交易对格式: {symbol}")
    print()
    
    # 获取数据
    print("获取2025-11-08的1小时K线数据...")
    df = manager.fetch_ohlcv_range(
        symbol=symbol,
        timeframe='1h',
        start_date='2025-11-08',
        end_date='2025-11-08'
    )
    
    if df.empty:
        print("❌ 未获取到数据")
    else:
        print("✅ 成功获取数据")
        print(f"  数据条数: {len(df)}")
        print(f"  时间范围: {df['datetime'].iloc[0]} 到 {df['datetime'].iloc[-1]}")
        print(f"  开盘价: {df['open'].iloc[0]:.2f}")
        print(f"  收盘价: {df['close'].iloc[-1]:.2f}")
        print(f"  最高价: {df['high'].max():.2f}")
        print(f"  最低价: {df['low'].min():.2f}")
        print(f"  总成交量: {df['volume'].sum():.2f}")
        print()
        print("前3条数据:")
        print(df[['datetime', 'open', 'high', 'low', 'close', 'volume']].head(3))
        
except Exception as e:
    print(f"❌ 发生错误: {e}")
    import traceback
    traceback.print_exc()

print()
print("=" * 80)
print("测试完成")
print("=" * 80)
