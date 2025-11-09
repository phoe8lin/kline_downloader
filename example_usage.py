"""
使用示例脚本
展示如何通过代码使用K线下载器的核心功能
"""

from exchange_manager import ExchangeManager
from indicator_calculator import IndicatorCalculator
from datetime import datetime, timedelta
import pandas as pd


def example_1_basic_download():
    """示例1: 基础数据下载"""
    print("=" * 60)
    print("示例1: 下载Binance BTC/USDT 1小时K线数据")
    print("时区: 北京时间 (UTC+8)")
    print("=" * 60)
    
    # 配置代理
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    # 创建交易所管理器（使用北京时间）
    manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
    
    # 初始化Binance现货
    manager.initialize_exchange('binance', 'spot')
    
    # 获取最近100条1小时K线
    df = manager.fetch_ohlcv(
        symbol='BTC/USDT',
        timeframe='1h',
        limit=100
    )
    
    print(f"\n成功获取 {len(df)} 条数据")
    print("\n数据预览:")
    print(df.head(10))
    
    # 保存到CSV
    filename = f"btc_usdt_1h_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    df.to_csv(filename, index=False)
    print(f"\n数据已保存到: {filename}")
    
    return df


def example_2_date_range():
    """示例2: 指定日期范围下载"""
    print("\n" + "=" * 60)
    print("示例2: 下载指定日期范围的数据")
    print("=" * 60)
    
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
    manager.initialize_exchange('binance', 'spot')
    
    # 计算日期
    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)
    
    # 获取7天的数据
    df = manager.fetch_ohlcv_range(
        symbol='ETH/USDT',
        timeframe='4h',
        start_date=start_date.strftime('%Y-%m-%d'),
        end_date=end_date.strftime('%Y-%m-%d')
    )
    
    print(f"\n成功获取 {len(df)} 条数据")
    print(f"时间范围: {df['datetime'].iloc[0]} 到 {df['datetime'].iloc[-1]}")
    
    return df


def example_3_with_indicators():
    """示例3: 下载数据并计算技术指标"""
    print("\n" + "=" * 60)
    print("示例3: 下载数据并计算技术指标")
    print("=" * 60)
    
    # 获取数据
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
    manager.initialize_exchange('binance', 'spot')
    
    df = manager.fetch_ohlcv(
        symbol='BTC/USDT',
        timeframe='1d',
        limit=100
    )
    
    print(f"\n获取了 {len(df)} 条日线数据")
    
    # 计算指标
    calculator = IndicatorCalculator()
    
    if calculator.is_available():
        print("\n计算技术指标...")
        
        # 计算多个指标
        indicators = ['SMA', 'EMA', 'RSI', 'MACD', 'BBANDS']
        df = calculator.calculate_multiple_indicators(df, indicators)
        
        print(f"✓ 已计算指标: {', '.join(indicators)}")
        print(f"\n数据列: {list(df.columns)}")
        
        # 显示最新数据
        print("\n最新数据（含指标）:")
        print(df[['datetime', 'close', 'SMA_20', 'EMA_20', 'RSI_14']].tail())
        
        # 保存
        filename = f"btc_usdt_1d_with_indicators_{datetime.now().strftime('%Y%m%d')}.csv"
        df.to_csv(filename, index=False)
        print(f"\n数据已保存到: {filename}")
    else:
        print("⚠️  TA-Lib未安装，无法计算指标")
    
    return df


def example_4_multiple_exchanges():
    """示例4: 对比多个交易所的数据"""
    print("\n" + "=" * 60)
    print("示例4: 对比多个交易所的BTC价格")
    print("=" * 60)
    
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    exchanges = ['binance', 'okx', 'bybit']
    results = {}
    
    for exchange_id in exchanges:
        try:
            print(f"\n获取 {exchange_id.upper()} 数据...")
            manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
            manager.initialize_exchange(exchange_id, 'spot')
            
            df = manager.fetch_ohlcv(
                symbol='BTC/USDT',
                timeframe='1h',
                limit=10
            )
            
            results[exchange_id] = df['close'].iloc[-1]
            print(f"✓ {exchange_id.upper()} 最新价格: ${results[exchange_id]:,.2f}")
            
        except Exception as e:
            print(f"✗ {exchange_id.upper()} 获取失败: {e}")
    
    if results:
        print("\n价格对比:")
        for exchange, price in results.items():
            print(f"  {exchange.upper():10s}: ${price:,.2f}")
        
        prices = list(results.values())
        spread = max(prices) - min(prices)
        print(f"\n价差: ${spread:.2f}")
    
    return results


def example_5_batch_download():
    """示例5: 批量下载多个币种"""
    print("\n" + "=" * 60)
    print("示例5: 批量下载多个币种的数据")
    print("=" * 60)
    
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
    manager.initialize_exchange('binance', 'spot')
    
    # 要下载的币种列表
    symbols = ['BTC/USDT', 'ETH/USDT', 'BNB/USDT', 'SOL/USDT']
    
    for symbol in symbols:
        try:
            print(f"\n下载 {symbol}...")
            df = manager.fetch_ohlcv(
                symbol=symbol,
                timeframe='1h',
                limit=100
            )
            
            # 保存文件
            filename = f"{symbol.replace('/', '_')}_1h.csv"
            df.to_csv(filename, index=False)
            
            print(f"✓ {symbol}: {len(df)} 条数据 → {filename}")
            
        except Exception as e:
            print(f"✗ {symbol} 下载失败: {e}")


def main():
    """运行所有示例"""
    print("\n" + "=" * 60)
    print("K线数据下载器 - 使用示例")
    print("=" * 60)
    print("\n请确保:")
    print("1. Clash代理运行在7890端口")
    print("2. 已安装所有依赖包")
    print("\n" + "=" * 60)
    
    try:
        # 运行示例
        example_1_basic_download()
        
        # 可以取消注释运行其他示例
        # example_2_date_range()
        # example_3_with_indicators()
        # example_4_multiple_exchanges()
        # example_5_batch_download()
        
        print("\n" + "=" * 60)
        print("✓ 示例运行完成！")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        print("\n请检查:")
        print("1. Clash代理是否运行")
        print("2. 网络连接是否正常")
        print("3. 依赖包是否已安装")


if __name__ == "__main__":
    main()
