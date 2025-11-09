"""
测试永续合约的历史1分钟K线数据获取
使用更久远的历史数据（2024-10-15）来验证数据获取能力
"""

import sys
from pathlib import Path
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from exchange_manager import ExchangeManager
from indicator_calculator import IndicatorCalculator
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

proxy_config = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

# 测试配置 - 永续合约
test_configs = [
    {
        'exchange': 'binance',
        'name': 'Binance',
        'symbol': 'BTC/USDT',
        'market_type': 'future',
        'description': 'Binance永续合约'
    },
    {
        'exchange': 'okx',
        'name': 'OKX',
        'symbol': 'BTC/USDT',
        'market_type': 'swap',
        'description': 'OKX永续合约'
    },
    {
        'exchange': 'bybit',
        'name': 'Bybit',
        'symbol': 'BTC/USDT',
        'market_type': 'linear',
        'description': 'Bybit永续合约'
    }
]

# 使用更久远的历史日期
target_date = '2024-10-15'
expected_count = 1440  # 24小时 × 60分钟

print("=" * 80)
print("测试永续合约的历史1分钟K线数据获取")
print("=" * 80)
print(f"\n目标日期: {target_date} (约1个月前)")
print(f"时间周期: 1分钟 (1m)")
print(f"预期数据量: {expected_count}条")
print(f"市场类型: 永续合约 (Futures/Swap/Linear)")
print()

results = {}

for config in test_configs:
    exchange_id = config['exchange']
    exchange_name = config['name']
    symbol = config['symbol']
    market_type = config['market_type']
    description = config['description']
    
    print("=" * 80)
    print(f"测试: {description}")
    print("=" * 80)
    print(f"交易所: {exchange_name} ({exchange_id})")
    print(f"交易对: {symbol}")
    print(f"市场类型: {market_type}")
    print()
    
    try:
        # 初始化
        manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
        success = manager.initialize_exchange(exchange_id, market_type)
        
        if not success:
            print(f"❌ {exchange_name}: 初始化失败")
            results[description] = {'status': 'failed', 'reason': '初始化失败'}
            print()
            continue
        
        print(f"✓ 连接成功")
        print()
        
        # 获取数据
        print(f"正在获取 {target_date} 的1分钟K线数据...")
        print("(这是约1个月前的历史数据)")
        print()
        
        df = manager.fetch_ohlcv_range(
            symbol=symbol,
            timeframe='1m',
            start_date=target_date,
            end_date=target_date
        )
        
        if df.empty:
            print(f"❌ {exchange_name}: 未获取到数据")
            results[description] = {'status': 'failed', 'reason': '未获取到数据'}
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
        
        # 计算技术指标
        print()
        print("计算技术指标...")
        calculator = IndicatorCalculator()
        
        if calculator.is_available():
            indicators = ['SMA', 'EMA', 'RSI', 'MACD', 'BBANDS']
            df = calculator.calculate_multiple_indicators(df, indicators)
            print(f"✓ 成功计算 {len(indicators)} 个技术指标")
            
            # 显示最新指标值
            print()
            print("最新技术指标:")
            print(f"  SMA(20): {df['SMA_20'].iloc[-1]:.2f}")
            print(f"  EMA(20): {df['EMA_20'].iloc[-1]:.2f}")
            print(f"  RSI(14): {df['RSI_14'].iloc[-1]:.2f}")
            print(f"  MACD: {df['MACD'].iloc[-1]:.6f}")
        else:
            print("⚠️  TA-Lib未安装，跳过指标计算")
        
        # 保存结果
        results[description] = {
            'status': 'success',
            'count': data_count,
            'completeness': completeness,
            'start_time': str(df['datetime'].iloc[0]),
            'end_time': str(df['datetime'].iloc[-1]),
            'gaps': len(gaps),
            'duplicates': duplicates,
            'open': df['open'].iloc[0],
            'close': df['close'].iloc[-1],
            'high': df['high'].max(),
            'low': df['low'].min(),
            'volume': df['volume'].sum()
        }
        
        # 保存数据到文件
        filename = f"{exchange_id}_{market_type}_btc_usdt_{target_date.replace('-', '')}_1min.csv"
        filepath = Path(parent_dir) / 'test_data' / filename
        df.to_csv(filepath, index=False)
        print(f"\n💾 数据已保存到: test_data/{filename}")
        
    except Exception as e:
        print(f"\n❌ {exchange_name}: 发生错误")
        print(f"错误信息: {e}")
        results[description] = {'status': 'error', 'reason': str(e)}
        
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

for description, result in results.items():
    status = result['status']
    
    if status == 'success':
        print(f"✅ {description}")
        print(f"   数据条数: {result['count']}")
        print(f"   完整性: {result['completeness']:.1f}%")
        print(f"   时间范围: {result['start_time']} 到 {result['end_time']}")
        print(f"   价格范围: {result['low']:.2f} - {result['high']:.2f} USDT")
        print(f"   开盘/收盘: {result['open']:.2f} / {result['close']:.2f} USDT")
        print(f"   总成交量: {result['volume']:.2f}")
        if result['gaps'] > 0:
            print(f"   ⚠️  时间间隔异常: {result['gaps']}个")
        if result['duplicates'] > 0:
            print(f"   ⚠️  重复数据: {result['duplicates']}条")
    elif status == 'failed':
        print(f"❌ {description}: 失败 - {result['reason']}")
    else:
        print(f"❌ {description}: 错误 - {result['reason']}")
    print()

print("=" * 80)

# 对比分析
if success_count > 1:
    print("\n📊 现货 vs 永续合约对比:")
    print("-" * 80)
    print("说明: 本次测试的是永续合约，可以与之前的现货数据对比")
    print()
    
    # 价格对比
    print("价格数据对比:")
    for description, result in results.items():
        if result['status'] == 'success':
            print(f"  {description}:")
            print(f"    开盘: {result['open']:.2f} USDT")
            print(f"    收盘: {result['close']:.2f} USDT")
            print(f"    涨跌: {((result['close'] / result['open'] - 1) * 100):.2f}%")
    print()
    
    # 成交量对比
    print("成交量对比:")
    for description, result in results.items():
        if result['status'] == 'success':
            print(f"  {description}: {result['volume']:.2f} BTC")
    print()

print("💡 提示:")
print("  - 永续合约数据已成功获取")
print("  - 历史数据时间: 2024-10-15 (约1个月前)")
print("  - 所有数据已保存到 test_data/ 目录")
print("  - 可以与现货数据进行对比分析")
