"""
测试脚本：获取OKX IMX/USDT现货 2025-11-07 的1分钟K线数据
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from exchange_manager import ExchangeManager
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def test_imx_okx():
    """测试获取IMX现货数据"""
    print("=" * 70)
    print("测试：获取OKX IMX/USDT现货 2024-11-07 的1分钟K线数据")
    print("时区：北京时间 (UTC+8)")
    print("=" * 70)
    
    # 配置代理
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    try:
        # 创建交易所管理器（使用北京时间）
        print("\n1. 初始化交易所管理器...")
        manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
        
        # 初始化OKX现货
        print("2. 连接OKX现货市场...")
        success = manager.initialize_exchange('okx', 'spot')
        
        if not success:
            print("❌ 连接OKX失败")
            return
        
        print("✓ 连接成功")
        
        # 获取交易对符号
        symbol = manager.get_symbol('IMX', 'USDT', 'spot')
        print(f"3. 交易对: {symbol}")
        
        # 获取2024-11-07的数据（使用历史日期）
        # 注意：如果当前日期是2025年，需要使用2024年的日期
        print("\n4. 获取数据...")
        print("   开始日期: 2024-11-07")
        print("   结束日期: 2024-11-07")
        print("   时间周期: 1m (1分钟)")
        print("   注意: 使用2024-11-07作为测试日期")
        
        df = manager.fetch_ohlcv_range(
            symbol=symbol,
            timeframe='1m',
            start_date='2024-11-07',
            end_date='2024-11-07'
        )
        
        if df.empty:
            print("\n⚠️  未获取到数据")
            print("可能原因：")
            print("  1. 日期超出可用范围（未来日期或太久远）")
            print("  2. 交易对不存在或名称错误")
            print("  3. 该日期没有交易数据")
            return
        
        # 显示结果
        print(f"\n✓ 成功获取 {len(df)} 条数据")
        print("=" * 70)
        
        # 数据统计
        print("\n📊 数据统计:")
        print(f"   时区: {df['datetime'].dt.tz}")
        print(f"   开始时间: {df['datetime'].iloc[0]}")
        print(f"   结束时间: {df['datetime'].iloc[-1]}")
        print(f"   最高价: {df['high'].max():.6f}")
        print(f"   最低价: {df['low'].min():.6f}")
        print(f"   平均价: {df['close'].mean():.6f}")
        print(f"   总成交量: {df['volume'].sum():.2f}")
        
        # 显示前10条数据
        print("\n📋 前10条数据预览:")
        print(df[['datetime', 'open', 'high', 'low', 'close', 'volume']].head(10).to_string())
        
        # 显示最后10条数据
        print("\n📋 最后10条数据预览:")
        print(df[['datetime', 'open', 'high', 'low', 'close', 'volume']].tail(10).to_string())
        
        # 保存到CSV
        filename = f"imx_usdt_okx_spot_1m_20251107.csv"
        df.to_csv(filename, index=False)
        print(f"\n💾 数据已保存到: {filename}")
        
        # 验证时间范围
        print("\n🔍 时间范围验证:")
        print(f"   第一条: {df['datetime'].iloc[0].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"   最后条: {df['datetime'].iloc[-1].strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 检查是否覆盖全天
        start_hour = df['datetime'].iloc[0].hour
        end_hour = df['datetime'].iloc[-1].hour
        print(f"   时间跨度: {start_hour}:00 到 {end_hour}:59")
        
        if start_hour == 0 and end_hour == 23:
            print("   ✓ 覆盖全天24小时")
        else:
            print(f"   ⚠️  未完全覆盖全天（0:00-23:59）")
        
        print("\n" + "=" * 70)
        print("✅ 测试完成！")
        print("=" * 70)
        
        return df
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        
        print("\n💡 故障排查建议:")
        print("  1. 确认Clash代理运行在7890端口")
        print("  2. 测试代理: curl -x http://127.0.0.1:7890 https://www.okx.com")
        print("  3. 检查日期是否正确（不能是未来日期）")
        print("  4. 确认IMX/USDT在OKX现货市场存在")
        return None


if __name__ == "__main__":
    result = test_imx_okx()
    
    if result is not None:
        print("\n📈 可以使用返回的DataFrame进行进一步分析")
        print("   例如: df.describe(), df.plot(), 等等")
