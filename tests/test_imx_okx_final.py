"""
测试脚本：获取OKX IMX/USDT现货指定日期的1分钟K线数据
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from exchange_manager import ExchangeManager
from datetime import datetime, timedelta
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def test_imx_okx_date(target_date='2024-11-07'):
    """
    测试获取IMX现货数据
    
    Args:
        target_date: 目标日期，格式YYYY-MM-DD
    """
    print("=" * 70)
    print(f"测试：获取OKX IMX/USDT现货 {target_date} 的1分钟K线数据")
    print("时区：北京时间 (UTC+8)")
    print("=" * 70)
    
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    try:
        print("\n1. 初始化交易所管理器...")
        manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
        
        print("2. 连接OKX现货市场...")
        success = manager.initialize_exchange('okx', 'spot')
        
        if not success:
            print("❌ 连接OKX失败")
            return None
        
        print("✓ 连接成功")
        
        symbol = manager.get_symbol('IMX', 'USDT', 'spot')
        print(f"3. 交易对: {symbol}")
        
        print(f"\n4. 获取数据...")
        print(f"   日期: {target_date}")
        print(f"   时间周期: 1m (1分钟)")
        print(f"   预期数据量: 1440条 (24小时 × 60分钟)")
        
        df = manager.fetch_ohlcv_range(
            symbol=symbol,
            timeframe='1m',
            start_date=target_date,
            end_date=target_date
        )
        
        if df.empty:
            print("\n⚠️  未获取到数据")
            print("\n💡 建议:")
            print("  1. 尝试使用更近的日期（如昨天或前天）")
            print("  2. 检查该日期是否有交易数据")
            
            # 尝试获取最近7天的数据看看
            print("\n尝试获取最近7天的数据...")
            end_date = datetime.now()
            start_date = end_date - timedelta(days=7)
            
            df_recent = manager.fetch_ohlcv_range(
                symbol=symbol,
                timeframe='1m',
                start_date=start_date.strftime('%Y-%m-%d'),
                end_date=end_date.strftime('%Y-%m-%d')
            )
            
            if not df_recent.empty:
                print(f"✓ 最近7天有数据，共 {len(df_recent)} 条")
                print(f"   时间范围: {df_recent['datetime'].iloc[0]} 到 {df_recent['datetime'].iloc[-1]}")
            
            return None
        
        # 显示结果
        print(f"\n✅ 成功获取 {len(df)} 条数据")
        print("=" * 70)
        
        # 数据统计
        print("\n📊 数据统计:")
        print(f"   时区: {df['datetime'].dt.tz}")
        print(f"   开始时间: {df['datetime'].iloc[0]}")
        print(f"   结束时间: {df['datetime'].iloc[-1]}")
        print(f"   最高价: {df['high'].max():.6f} USDT")
        print(f"   最低价: {df['low'].min():.6f} USDT")
        print(f"   开盘价: {df['open'].iloc[0]:.6f} USDT")
        print(f"   收盘价: {df['close'].iloc[-1]:.6f} USDT")
        print(f"   涨跌幅: {((df['close'].iloc[-1] / df['open'].iloc[0] - 1) * 100):.2f}%")
        print(f"   总成交量: {df['volume'].sum():.2f}")
        print(f"   平均成交量: {df['volume'].mean():.2f}")
        
        # 时间范围验证
        print("\n🔍 时间范围验证:")
        start_time = df['datetime'].iloc[0]
        end_time = df['datetime'].iloc[-1]
        print(f"   第一条: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"   最后条: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 检查是否覆盖全天
        if start_time.hour == 0 and start_time.minute == 0:
            print(f"   ✓ 从0点开始")
        else:
            print(f"   ⚠️  不是从0点开始 (从 {start_time.hour}:{start_time.minute:02d} 开始)")
        
        if end_time.hour == 23 and end_time.minute == 59:
            print(f"   ✓ 到23:59结束")
        else:
            print(f"   ⚠️  不是到23:59结束 (到 {end_time.hour}:{end_time.minute:02d} 结束)")
        
        # 数据完整性检查
        print("\n📋 数据完整性:")
        expected_count = 1440  # 24小时 × 60分钟
        actual_count = len(df)
        completeness = (actual_count / expected_count) * 100
        print(f"   预期数据量: {expected_count} 条")
        print(f"   实际数据量: {actual_count} 条")
        print(f"   完整度: {completeness:.1f}%")
        
        if completeness >= 99:
            print(f"   ✓ 数据完整")
        elif completeness >= 90:
            print(f"   ⚠️  数据基本完整")
        else:
            print(f"   ⚠️  数据不完整，可能有缺失")
        
        # 显示数据样本
        print("\n📋 数据样本（前10条）:")
        print(df[['datetime', 'open', 'high', 'low', 'close', 'volume']].head(10).to_string(index=False))
        
        print("\n📋 数据样本（最后10条）:")
        print(df[['datetime', 'open', 'high', 'low', 'close', 'volume']].tail(10).to_string(index=False))
        
        # 保存到CSV
        filename = f"imx_usdt_okx_spot_1m_{target_date.replace('-', '')}.csv"
        df.to_csv(filename, index=False)
        print(f"\n💾 数据已保存到: {filename}")
        
        print("\n" + "=" * 70)
        print("✅ 测试完成！")
        print("=" * 70)
        
        return df
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    print("\n提示：如果要测试2025-11-07，请确认当前日期已经过了该日期")
    print("当前日期:", datetime.now().strftime('%Y-%m-%d'))
    print()
    
    # 默认测试昨天的数据
    yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
    
    print(f"默认测试日期: {yesterday} (昨天)")
    print("如需测试其他日期，请修改下面的日期参数\n")
    
    # 可以修改这里的日期
    result = test_imx_okx_date(target_date=yesterday)
    
    # 如果想测试特定日期，取消下面的注释并修改日期
    # result = test_imx_okx_date(target_date='2024-11-07')
    
    if result is not None:
        print("\n📈 数据获取成功！可以进行进一步分析")
