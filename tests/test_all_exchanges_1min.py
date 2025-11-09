"""
测试所有交易所的1分钟历史K线数据获取能力
测试交易所：Binance、OKX、Bybit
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

# 测试配置
test_configs = [
    {
        'exchange': 'binance',
        'name': 'Binance',
        'symbol': 'BTC/USDT',
        'market_type': 'spot'
    },
    {
        'exchange': 'okx',
        'name': 'OKX',
        'symbol': 'BTC/USDT',
        'market_type': 'spot'
    },
    {
        'exchange': 'bybit',
        'name': 'Bybit',
        'symbol': 'BTC/USDT',
        'market_type': 'spot'
    }
]

target_date = '2025-11-07'
expected_count = 1440  # 24小时 × 60分钟

print("=" * 80)
print("测试所有交易所的1分钟历史K线数据获取")
print("=" * 80)
print(f"\n目标日期: {target_date}")
print(f"时间周期: 1分钟 (1m)")
print(f"预期数据量: {expected_count}条")
print()

results = {}

for config in test_configs:
    exchange_id = config['exchange']
    exchange_name = config['name']
    symbol = config['symbol']
    market_type = config['market_type']
    
    print("=" * 80)
    print(f"测试交易所: {exchange_name} ({exchange_id})")
    print("=" * 80)
    print(f"交易对: {symbol}")
    print(f"市场类型: {market_type}")
    print()
    
    try:
        # 初始化
        manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
        success = manager.initialize_exchange(exchange_id, market_type)
        
        if not success:
            print(f"❌ {exchange_name}: 初始化失败")
            results[exchange_name] = {'status': 'failed', 'reason': '初始化失败'}
            print()
            continue
        
        print(f"✓ 连接成功")
        print()
        
        # 获取数据
        print(f"正在获取 {target_date} 的1分钟K线数据...")
        
        df = manager.fetch_ohlcv_range(
            symbol=symbol,
            timeframe='1m',
            start_date=target_date,
            end_date=target_date
        )
        
        if df.empty:
            print(f"❌ {exchange_name}: 未获取到数据")
            results[exchange_name] = {'status': 'failed', 'reason': '未获取到数据'}
            print()
            continue
        
        # 统计结果
        data_count = len(df)
        completeness = (data_count / expected_count) * 100
        
        print()
        print(f"✅ {exchange_name}: 成功获取数据")
        print(f"  数据条数: {data_count}")
        print(f"  时间范围: {df['datetime'].iloc[0]} 到 {df['datetime'].iloc[-1]}")
        print(f"  数据完整性: {completeness:.1f}% ({data_count}/{expected_count})")
        
        # 数据质量检查
        print()
        print("数据质量检查:")
        
        # 检查时间连续性
        time_diff = df['datetime'].diff()
        expected_diff = '0 days 00:01:00'
        gaps = time_diff[time_diff != expected_diff].dropna()
        
        if len(gaps) > 0:
            print(f"  ⚠️  发现 {len(gaps)} 个时间间隔异常")
        else:
            print(f"  ✓ 时间连续性正常")
        
        # 检查重复数据
        duplicates = df.duplicated(subset=['timestamp']).sum()
        if duplicates > 0:
            print(f"  ⚠️  发现 {duplicates} 条重复数据")
        else:
            print(f"  ✓ 无重复数据")
        
        # 检查价格数据
        null_prices = df[['open', 'high', 'low', 'close']].isnull().sum().sum()
        if null_prices > 0:
            print(f"  ⚠️  发现 {null_prices} 个空价格数据")
        else:
            print(f"  ✓ 价格数据完整")
        
        # 基础统计
        print()
        print("基础统计:")
        print(f"  开盘价: {df['open'].iloc[0]:.2f} USDT")
        print(f"  收盘价: {df['close'].iloc[-1]:.2f} USDT")
        print(f"  最高价: {df['high'].max():.2f} USDT")
        print(f"  最低价: {df['low'].min():.2f} USDT")
        print(f"  涨跌幅: {((df['close'].iloc[-1] / df['open'].iloc[0] - 1) * 100):.2f}%")
        print(f"  总成交量: {df['volume'].sum():.2f}")
        
        # 保存结果
        results[exchange_name] = {
            'status': 'success',
            'count': data_count,
            'completeness': completeness,
            'start_time': str(df['datetime'].iloc[0]),
            'end_time': str(df['datetime'].iloc[-1]),
            'gaps': len(gaps),
            'duplicates': duplicates
        }
        
        # 保存数据到文件
        filename = f"{exchange_id}_btc_usdt_{target_date.replace('-', '')}_1min.csv"
        df.to_csv(filename, index=False)
        print(f"\n💾 数据已保存到: {filename}")
        
    except Exception as e:
        print(f"\n❌ {exchange_name}: 发生错误")
        print(f"错误信息: {e}")
        results[exchange_name] = {'status': 'error', 'reason': str(e)}
        
        import traceback
        traceback.print_exc()
    
    print()

# 总结
print("=" * 80)
print("测试总结")
print("=" * 80)
print()

success_count = sum(1 for r in results.values() if r['status'] == 'success')
total_count = len(test_configs)

print(f"测试交易所数量: {total_count}")
print(f"成功: {success_count}")
print(f"失败: {total_count - success_count}")
print()

print("详细结果:")
print("-" * 80)

for exchange_name, result in results.items():
    status = result['status']
    
    if status == 'success':
        print(f"✅ {exchange_name:10s}: 成功")
        print(f"   数据条数: {result['count']}")
        print(f"   完整性: {result['completeness']:.1f}%")
        print(f"   时间范围: {result['start_time']} 到 {result['end_time']}")
        if result['gaps'] > 0:
            print(f"   ⚠️  时间间隔异常: {result['gaps']}个")
        if result['duplicates'] > 0:
            print(f"   ⚠️  重复数据: {result['duplicates']}条")
    elif status == 'failed':
        print(f"❌ {exchange_name:10s}: 失败 - {result['reason']}")
    else:
        print(f"❌ {exchange_name:10s}: 错误 - {result['reason']}")
    print()

print("=" * 80)

# 推荐
if success_count > 0:
    print("\n💡 推荐:")
    best_exchange = max(
        [(name, r) for name, r in results.items() if r['status'] == 'success'],
        key=lambda x: x[1]['completeness']
    )
    print(f"   数据最完整的交易所: {best_exchange[0]} ({best_exchange[1]['completeness']:.1f}%)")
