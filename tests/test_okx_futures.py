"""
测试OKX永续合约数据获取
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
print("测试OKX永续合约数据获取")
print("=" * 80)
print()

# 测试不同的市场类型
market_types = ['swap', 'futures', 'future']

for market_type in market_types:
    print(f"\n{'='*80}")
    print(f"测试市场类型: {market_type}")
    print(f"{'='*80}")
    
    try:
        manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
        
        print(f"正在初始化 OKX {market_type}...")
        success = manager.initialize_exchange('okx', market_type)
        
        if not success:
            print(f"❌ 初始化失败: {market_type}")
            continue
        
        print(f"✅ 初始化成功")
        
        # 获取市场信息
        print(f"\n检查交易所对象...")
        print(f"  交易所ID: {manager.exchange.id}")
        print(f"  市场类型: {market_type}")
        
        # 尝试加载市场
        print(f"\n加载市场数据...")
        markets = manager.exchange.load_markets()
        print(f"  总市场数: {len(markets)}")
        
        # 查找BTC/USDT相关的市场
        btc_markets = [m for m in markets.keys() if 'BTC' in m and 'USDT' in m]
        print(f"  BTC/USDT相关市场数: {len(btc_markets)}")
        print(f"  前5个市场: {btc_markets[:5]}")
        
        # 测试不同的交易对格式
        symbols_to_test = [
            'BTC/USDT',
            'BTC/USDT:USDT',
            'BTC-USDT-SWAP',
            'BTC-USDT',
        ]
        
        print(f"\n测试不同的交易对格式:")
        for symbol in symbols_to_test:
            if symbol in markets:
                print(f"  ✅ {symbol} - 存在")
                market_info = markets[symbol]
                print(f"     类型: {market_info.get('type', 'N/A')}")
                print(f"     合约: {market_info.get('contract', 'N/A')}")
                print(f"     线性: {market_info.get('linear', 'N/A')}")
            else:
                print(f"  ❌ {symbol} - 不存在")
        
        # 找到正确的交易对
        correct_symbol = None
        for symbol in symbols_to_test:
            if symbol in markets:
                correct_symbol = symbol
                break
        
        if not correct_symbol:
            # 尝试从市场列表中找
            for m in btc_markets:
                market_info = markets[m]
                if market_info.get('type') == 'swap' or market_info.get('contract'):
                    correct_symbol = m
                    break
        
        if correct_symbol:
            print(f"\n使用交易对: {correct_symbol}")
            print(f"尝试获取数据...")
            
            # 获取最近的数据
            df = manager.fetch_ohlcv_range(
                symbol=correct_symbol,
                timeframe='1h',
                start_date='2025-11-08',
                end_date='2025-11-08'
            )
            
            if df.empty:
                print(f"❌ 未获取到数据")
            else:
                print(f"✅ 成功获取数据")
                print(f"  数据条数: {len(df)}")
                print(f"  时间范围: {df['datetime'].iloc[0]} 到 {df['datetime'].iloc[-1]}")
                print(f"  价格范围: {df['low'].min():.2f} - {df['high'].max():.2f}")
        else:
            print(f"\n❌ 未找到合适的交易对")
            
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
    
    print()

print("=" * 80)
print("测试完成")
print("=" * 80)
