"""
测试：获取2025-11-07 IMX/USDT 1分钟K线
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from exchange_manager import ExchangeManager
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

proxy_config = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

print("=" * 70)
print("获取OKX IMX/USDT现货 2025-11-07 0点到23点的1分钟K线")
print("=" * 70)

manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
manager.initialize_exchange('okx', 'spot')

print("\n方法1: 使用fetch_ohlcv_range获取全天数据...")
df1 = manager.fetch_ohlcv_range(
    symbol='IMX/USDT',
    timeframe='1m',
    start_date='2025-11-07',
    end_date='2025-11-07'
)

if not df1.empty:
    print(f"✓ 成功! 获取 {len(df1)} 条数据")
    print(f"时间范围: {df1['datetime'].iloc[0]} 到 {df1['datetime'].iloc[-1]}")
    df1.to_csv('imx_20251107_method1.csv', index=False)
    print("已保存到: imx_20251107_method1.csv")
else:
    print("❌ 未获取到数据")
    
print("\n方法2: 直接获取最近1440条数据（1天）...")
df2 = manager.fetch_ohlcv(
    symbol='IMX/USDT',
    timeframe='1m',
    limit=1000  # OKX限制最多1000条
)

if not df2.empty:
    print(f"✓ 成功! 获取 {len(df2)} 条数据")
    print(f"时间范围: {df2['datetime'].iloc[0]} 到 {df2['datetime'].iloc[-1]}")
    
    # 筛选11月7日的数据
    df2_filtered = df2[df2['datetime'].dt.date.astype(str) == '2025-11-07']
    if not df2_filtered.empty:
        print(f"\n11月7日的数据: {len(df2_filtered)} 条")
        print(f"时间范围: {df2_filtered['datetime'].iloc[0]} 到 {df2_filtered['datetime'].iloc[-1]}")
        df2_filtered.to_csv('imx_20251107_method2.csv', index=False)
        print("已保存到: imx_20251107_method2.csv")
    else:
        print("❌ 最近1000条数据中没有11月7日的数据")
        print(f"最早数据: {df2['datetime'].iloc[0]}")
else:
    print("❌ 未获取到数据")

print("\n" + "=" * 70)
