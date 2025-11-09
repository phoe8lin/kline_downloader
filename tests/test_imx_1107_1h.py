"""
可行方案：获取OKX IMX/USDT 2025-11-07的1小时K线数据
由于OKX API限制，1分钟K线只能获取最近几小时的数据
使用1小时K线可以获取历史数据（24条覆盖全天）
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from exchange_manager import ExchangeManager
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

print("=" * 70)
print("获取OKX IMX/USDT现货 2025-11-07的K线数据")
print("时区: 北京时间 (UTC+8)")
print("=" * 70)

proxy_config = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')

print("\n1. 连接OKX现货市场...")
manager.initialize_exchange('okx', 'spot')
print("✓ 连接成功")

print("\n2. 交易对: IMX/USDT")

# 测试不同时间周期
timeframes = [
    ('1h', '1小时', 24),   # 24条数据覆盖全天
    ('4h', '4小时', 6),    # 6条数据
    ('1d', '1天', 1),      # 1条数据
]

results = {}

for tf, name, expected in timeframes:
    print(f"\n{'='*70}")
    print(f"测试时间周期: {name} ({tf})")
    print(f"预期数据量: {expected} 条")
    print(f"{'='*70}")
    
    try:
        df = manager.fetch_ohlcv_range(
            symbol='IMX/USDT',
            timeframe=tf,
            start_date='2025-11-07',
            end_date='2025-11-07'
        )
        
        if df.empty:
            print(f"❌ 未获取到数据")
            results[tf] = None
            continue
        
        print(f"✅ 成功获取 {len(df)} 条数据")
        
        # 数据统计
        print(f"\n📊 数据统计:")
        print(f"   时间范围: {df['datetime'].iloc[0]} 到 {df['datetime'].iloc[-1]}")
        print(f"   开盘价: {df['open'].iloc[0]:.6f} USDT")
        print(f"   收盘价: {df['close'].iloc[-1]:.6f} USDT")
        print(f"   最高价: {df['high'].max():.6f} USDT")
        print(f"   最低价: {df['low'].min():.6f} USDT")
        print(f"   涨跌幅: {((df['close'].iloc[-1] / df['open'].iloc[0] - 1) * 100):.2f}%")
        print(f"   总成交量: {df['volume'].sum():.2f}")
        
        # 显示数据
        print(f"\n📋 数据详情:")
        print(df[['datetime', 'open', 'high', 'low', 'close', 'volume']].to_string(index=False))
        
        # 保存文件
        filename = f"imx_usdt_okx_{tf}_20251107.csv"
        df.to_csv(filename, index=False)
        print(f"\n💾 已保存到: {filename}")
        
        results[tf] = df
        
    except Exception as e:
        print(f"❌ 错误: {e}")
        results[tf] = None

# 总结
print("\n" + "=" * 70)
print("测试总结")
print("=" * 70)

for tf, name, expected in timeframes:
    if results[tf] is not None:
        print(f"✅ {name:6s} ({tf}): 成功获取 {len(results[tf])} 条数据")
    else:
        print(f"❌ {name:6s} ({tf}): 未获取到数据")

print("\n💡 建议:")
print("   - 使用1小时K线获取全天24条数据，适合大部分分析需求")
print("   - 如需1分钟数据，只能获取最近几小时的实时数据")
print("   - 详细说明请查看: IMX_TEST_RESULT.md")

print("\n" + "=" * 70)
