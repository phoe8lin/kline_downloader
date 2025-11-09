"""
完整测试：获取OKX IMX/USDT 2025-11-07的K线数据并添加技术指标

注意：由于OKX API限制，1分钟K线只能获取最近几小时的数据
本测试使用1小时K线获取全天24条数据，然后添加技术指标
"""

import sys
from pathlib import Path

# 添加父目录到路径，以便导入模块
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from exchange_manager import ExchangeManager
from indicator_calculator import IndicatorCalculator
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def main():
    """主测试函数"""
    print("=" * 80)
    print("完整测试：获取OKX IMX/USDT 2025-11-07数据并添加技术指标")
    print("=" * 80)
    print()
    
    # 配置
    proxy_config = {
        'http': 'http://127.0.0.1:7890',
        'https': 'http://127.0.0.1:7890'
    }
    
    target_date = '2025-11-07'
    symbol = 'IMX/USDT'
    
    try:
        # ========== 步骤1: 初始化交易所管理器 ==========
        print("步骤1: 初始化交易所管理器")
        print("-" * 80)
        manager = ExchangeManager(proxy_config, timezone='Asia/Shanghai')
        print("✓ 交易所管理器初始化成功")
        print(f"  时区: 北京时间 (UTC+8)")
        print()
        
        # ========== 步骤2: 连接OKX现货市场 ==========
        print("步骤2: 连接OKX现货市场")
        print("-" * 80)
        success = manager.initialize_exchange('okx', 'spot')
        if not success:
            print("❌ 连接失败")
            return
        print("✓ 连接成功")
        print(f"  交易所: OKX")
        print(f"  市场类型: 现货")
        print(f"  交易对: {symbol}")
        print()
        
        # ========== 步骤3: 获取K线数据 ==========
        print("步骤3: 获取K线数据")
        print("-" * 80)
        print(f"  目标日期: {target_date}")
        print(f"  时间周期: 1小时 (1h)")
        print(f"  说明: 由于API限制，1分钟K线只能获取最近几小时数据")
        print(f"       使用1小时K线可获取全天24条数据")
        print()
        
        df = manager.fetch_ohlcv_range(
            symbol=symbol,
            timeframe='1h',
            start_date=target_date,
            end_date=target_date
        )
        
        if df.empty:
            print("❌ 未获取到数据")
            return
        
        print(f"✓ 成功获取 {len(df)} 条数据")
        print(f"  时间范围: {df['datetime'].iloc[0]} 到 {df['datetime'].iloc[-1]}")
        print()
        
        # 数据统计
        print("📊 基础数据统计:")
        print(f"  开盘价: {df['open'].iloc[0]:.6f} USDT")
        print(f"  收盘价: {df['close'].iloc[-1]:.6f} USDT")
        print(f"  最高价: {df['high'].max():.6f} USDT")
        print(f"  最低价: {df['low'].min():.6f} USDT")
        print(f"  涨跌幅: {((df['close'].iloc[-1] / df['open'].iloc[0] - 1) * 100):.2f}%")
        print(f"  总成交量: {df['volume'].sum():.2f}")
        print(f"  平均成交量: {df['volume'].mean():.2f}")
        print()
        
        # ========== 步骤4: 计算技术指标 ==========
        print("步骤4: 计算技术指标")
        print("-" * 80)
        
        calculator = IndicatorCalculator()
        
        if not calculator.is_available():
            print("⚠️  TA-Lib未安装，跳过指标计算")
            print("   安装方法: brew install ta-lib && pip install TA-Lib")
        else:
            print("✓ TA-Lib可用")
            print()
            
            # 选择要计算的指标
            indicators_to_calculate = [
                'SMA',      # 简单移动平均线
                'EMA',      # 指数移动平均线
                'RSI',      # 相对强弱指标
                'MACD',     # MACD指标
                'BBANDS',   # 布林带
            ]
            
            print(f"计算以下技术指标: {', '.join(indicators_to_calculate)}")
            print()
            
            # 计算指标
            df_with_indicators = calculator.calculate_multiple_indicators(
                df, 
                indicators_to_calculate
            )
            
            print("✓ 指标计算完成")
            print()
            
            # 显示新增的列
            new_columns = [col for col in df_with_indicators.columns if col not in df.columns]
            print(f"新增指标列 ({len(new_columns)}个):")
            for col in new_columns:
                print(f"  - {col}")
            print()
            
            # 更新df
            df = df_with_indicators
        
        # ========== 步骤5: 显示数据样本 ==========
        print("步骤5: 数据预览")
        print("-" * 80)
        
        # 选择要显示的列
        if calculator.is_available():
            display_cols = ['datetime', 'open', 'high', 'low', 'close', 'volume', 
                          'SMA_20', 'EMA_20', 'RSI_14']
        else:
            display_cols = ['datetime', 'open', 'high', 'low', 'close', 'volume']
        
        print("前5条数据:")
        print(df[display_cols].head().to_string(index=False))
        print()
        
        print("最后5条数据:")
        print(df[display_cols].tail().to_string(index=False))
        print()
        
        # ========== 步骤6: 保存数据 ==========
        print("步骤6: 保存数据")
        print("-" * 80)
        
        # 保存到CSV
        csv_filename = f"imx_usdt_{target_date.replace('-', '')}_1h_with_indicators.csv"
        df.to_csv(csv_filename, index=False)
        print(f"✓ CSV文件已保存: {csv_filename}")
        
        # 保存到Excel（如果可用）
        try:
            excel_filename = f"imx_usdt_{target_date.replace('-', '')}_1h_with_indicators.xlsx"
            # Excel不支持带时区的datetime，需要先转换
            df_excel = df.copy()
            df_excel['datetime'] = df_excel['datetime'].dt.tz_localize(None)
            df_excel.to_excel(excel_filename, index=False, sheet_name='KlineData')
            print(f"✓ Excel文件已保存: {excel_filename}")
        except ImportError:
            print("⚠️  openpyxl未安装，跳过Excel导出")
            print("   安装方法: pip install openpyxl")
        except Exception as e:
            print(f"⚠️  Excel导出失败: {e}")
        
        print()
        
        # ========== 步骤7: 数据分析摘要 ==========
        print("步骤7: 数据分析摘要")
        print("-" * 80)
        
        if calculator.is_available():
            # RSI分析
            latest_rsi = df['RSI_14'].iloc[-1]
            print(f"📈 RSI分析:")
            print(f"  最新RSI: {latest_rsi:.2f}")
            if latest_rsi > 70:
                print(f"  状态: 超买 (>70)")
            elif latest_rsi < 30:
                print(f"  状态: 超卖 (<30)")
            else:
                print(f"  状态: 正常 (30-70)")
            print()
            
            # MACD分析
            latest_macd = df['MACD'].iloc[-1]
            latest_signal = df['MACD_signal'].iloc[-1]
            latest_hist = df['MACD_hist'].iloc[-1]
            print(f"📊 MACD分析:")
            print(f"  MACD: {latest_macd:.6f}")
            print(f"  Signal: {latest_signal:.6f}")
            print(f"  Histogram: {latest_hist:.6f}")
            if latest_macd > latest_signal:
                print(f"  信号: 看涨 (MACD > Signal)")
            else:
                print(f"  信号: 看跌 (MACD < Signal)")
            print()
            
            # 布林带分析
            latest_price = df['close'].iloc[-1]
            latest_bb_upper = df['BB_upper'].iloc[-1]
            latest_bb_middle = df['BB_middle'].iloc[-1]
            latest_bb_lower = df['BB_lower'].iloc[-1]
            print(f"📉 布林带分析:")
            print(f"  当前价格: {latest_price:.6f}")
            print(f"  上轨: {latest_bb_upper:.6f}")
            print(f"  中轨: {latest_bb_middle:.6f}")
            print(f"  下轨: {latest_bb_lower:.6f}")
            
            bb_position = (latest_price - latest_bb_lower) / (latest_bb_upper - latest_bb_lower) * 100
            print(f"  位置: {bb_position:.1f}% (0%=下轨, 100%=上轨)")
            
            if latest_price > latest_bb_upper:
                print(f"  状态: 突破上轨，可能超买")
            elif latest_price < latest_bb_lower:
                print(f"  状态: 跌破下轨，可能超卖")
            else:
                print(f"  状态: 在布林带内")
            print()
        
        # ========== 完成 ==========
        print("=" * 80)
        print("✅ 测试完成！")
        print("=" * 80)
        print()
        print("📝 总结:")
        print(f"  ✓ 成功获取 {len(df)} 条{target_date}的1小时K线数据")
        if calculator.is_available():
            print(f"  ✓ 成功计算 {len(indicators_to_calculate)} 个技术指标")
        print(f"  ✓ 数据已保存到CSV文件")
        print()
        print("💡 说明:")
        print("  - 由于OKX API限制，1分钟K线只能获取最近几小时的数据")
        print("  - 1小时K线可以获取历史数据，24条数据覆盖全天")
        print("  - 如需更细粒度的历史数据，建议使用实时采集系统")
        print()
        
        return df
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    result = main()
    
    if result is not None:
        print("✨ 数据已成功获取并处理，可以进行进一步分析")
