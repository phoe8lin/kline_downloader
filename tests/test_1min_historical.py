"""
测试：验证是否可以获取历史日期的1分钟K线数据
在bug修复后重新测试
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
print("测试：获取历史日期的1分钟K线数据")
print("=" * 80)
print()

manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
manager.initialize_exchange('okx', 'spot')

# 测试1: 获取2025-11-07的1分钟K线
print("测试1: 获取2025-11-07的1分钟K线（应该是1440条）")
print("-" * 80)

df = manager.fetch_ohlcv_range(
    symbol='IMX/USDT',
    timeframe='1m',
    start_date='2025-11-07',
    end_date='2025-11-07'
)

if not df.empty:
    print(f"✅ 成功! 获取 {len(df)} 条数据")
    print(f"时间范围: {df['datetime'].iloc[0]} 到 {df['datetime'].iloc[-1]}")
    print()
    print("前5条:")
    print(df[['datetime', 'open', 'high', 'low', 'close', 'volume']].head().to_string(index=False))
    print()
    print("最后5条:")
    print(df[['datetime', 'open', 'high', 'low', 'close', 'volume']].tail().to_string(index=False))
    
    # 检查完整性
    expected = 1440  # 24小时 * 60分钟
    completeness = (len(df) / expected) * 100
    print()
    print(f"数据完整性: {completeness:.1f}% ({len(df)}/{expected})")
    
    # 保存
    df.to_csv('imx_1min_20251107.csv', index=False)
    print(f"已保存到: imx_1min_20251107.csv")
else:
    print("❌ 未获取到数据")
    print("可能原因: OKX确实不提供历史1分钟数据")

print()
print("=" * 80)
