"""
检查IMX交易对并获取最近数据
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from exchange_manager import ExchangeManager
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def check_imx():
    print("=" * 70)
    print("检查OKX上的IMX交易对")
    print("=" * 70)
    
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    try:
        manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
        
        print("\n1. 连接OKX现货市场...")
        manager.initialize_exchange('okx', 'spot')
        print("✓ 连接成功")
        
        # 检查可用的交易对
        print("\n2. 检查IMX相关交易对...")
        markets = manager.exchange.load_markets()
        
        imx_markets = [symbol for symbol in markets.keys() if 'IMX' in symbol and markets[symbol].get('spot')]
        
        if imx_markets:
            print(f"✓ 找到 {len(imx_markets)} 个IMX相关现货交易对:")
            for symbol in imx_markets:
                market = markets[symbol]
                print(f"   - {symbol} (活跃: {market.get('active', 'Unknown')})")
        else:
            print("❌ 未找到IMX相关现货交易对")
            print("\n尝试搜索所有包含'IMX'的交易对...")
            all_imx = [s for s in markets.keys() if 'IMX' in s]
            if all_imx:
                print(f"找到 {len(all_imx)} 个包含IMX的交易对:")
                for s in all_imx[:10]:  # 只显示前10个
                    print(f"   - {s} ({markets[s].get('type', 'unknown')})")
            return
        
        # 尝试获取最近的数据
        print("\n3. 尝试获取IMX/USDT最近100条1分钟K线...")
        try:
            df = manager.fetch_ohlcv(
                symbol='IMX/USDT',
                timeframe='1m',
                limit=100
            )
            
            if not df.empty:
                print(f"✓ 成功获取 {len(df)} 条数据")
                print(f"\n最新数据:")
                print(f"   时间: {df['datetime'].iloc[-1]}")
                print(f"   价格: {df['close'].iloc[-1]:.6f}")
                print(f"   成交量: {df['volume'].iloc[-1]:.2f}")
                
                print(f"\n时间范围:")
                print(f"   开始: {df['datetime'].iloc[0]}")
                print(f"   结束: {df['datetime'].iloc[-1]}")
                
                # 保存数据
                filename = "imx_usdt_okx_recent_1m.csv"
                df.to_csv(filename, index=False)
                print(f"\n💾 数据已保存到: {filename}")
                
                # 显示前5条
                print("\n前5条数据:")
                print(df[['datetime', 'open', 'high', 'low', 'close', 'volume']].head().to_string())
                
            else:
                print("❌ 未获取到数据")
                
        except Exception as e:
            print(f"❌ 获取数据失败: {e}")
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_imx()
