"""
K线数据下载器 - Streamlit GUI应用
支持从Binance、OKX、Bybit下载K线数据并计算技术指标
"""

import streamlit as st
import pandas as pd
import yaml
import logging
from pathlib import Path
from datetime import datetime, timedelta
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from exchange_manager import ExchangeManager
from indicator_calculator import IndicatorCalculator

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# 页面配置
st.set_page_config(
    page_title="加密货币K线数据下载器 - Crypto Kline Downloader",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 1rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #1f77b4;
        padding-bottom: 0.5rem;
    }
    .info-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ffc107;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


def load_config():
    """加载配置文件"""
    config_path = Path(__file__).parent / 'config.yaml'
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except Exception as e:
        st.error(f"加载配置文件失败: {e}")
        return None


def initialize_session_state():
    """初始化session state"""
    if 'data' not in st.session_state:
        st.session_state.data = None
    if 'exchange_manager' not in st.session_state:
        st.session_state.exchange_manager = None
    if 'indicator_calculator' not in st.session_state:
        st.session_state.indicator_calculator = IndicatorCalculator()
    if 'selected_indicators' not in st.session_state:
        st.session_state.selected_indicators = []


def create_candlestick_chart(df: pd.DataFrame, indicators: list = None):
    """创建K线图表"""
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=[0.7, 0.3],
        subplot_titles=('价格', '成交量'),
        specs=[[{"secondary_y": True}], [{"secondary_y": False}]]
    )
    
    # K线图
    fig.add_trace(
        go.Candlestick(
            x=df['datetime'],
            open=df['open'],
            high=df['high'],
            low=df['low'],
            close=df['close'],
            name='K线'
        ),
        row=1, col=1
    )
    
    # 添加指标线
    if indicators:
        # 定义需要使用第二纵坐标的指标（数值范围通常在0-100之间）
        secondary_indicators = ['RSI', 'STOCH', 'CCI', 'WILLR', 'MOM', 'ROC', 'ADX']
        
        for col in df.columns:
            if any(ind in col for ind in indicators):
                if 'volume' not in col.lower() and 'obv' not in col.lower():
                    # 判断是否使用第二纵坐标
                    use_secondary = any(sec_ind in col for sec_ind in secondary_indicators)
                    
                    fig.add_trace(
                        go.Scatter(
                            x=df['datetime'],
                            y=df[col],
                            name=col,
                            mode='lines'
                        ),
                        row=1, col=1,
                        secondary_y=use_secondary
                    )
    
    # 成交量
    colors = ['red' if close < open else 'green' 
              for close, open in zip(df['close'], df['open'])]
    
    fig.add_trace(
        go.Bar(
            x=df['datetime'],
            y=df['volume'],
            name='成交量',
            marker_color=colors
        ),
        row=2, col=1
    )
    
    # 更新布局
    fig.update_layout(
        height=800,
        xaxis_rangeslider_visible=False,
        showlegend=True,
        hovermode='x unified'
    )
    
    fig.update_xaxes(title_text="时间", row=2, col=1)
    fig.update_yaxes(title_text="价格", row=1, col=1, secondary_y=False)
    fig.update_yaxes(title_text="指标值", row=1, col=1, secondary_y=True)
    fig.update_yaxes(title_text="成交量", row=2, col=1)
    
    return fig


def main():
    """主函数"""
    # 初始化
    initialize_session_state()
    config = load_config()
    
    if not config:
        st.error("无法加载配置文件，请检查config.yaml是否存在")
        return
    
    # 标题
    st.markdown('<div class="main-header">📊 加密货币K线数据下载器</div>', unsafe_allow_html=True)
    
    # 侧边栏 - 数据获取设置
    with st.sidebar:
        st.markdown('<div class="section-header">⚙️ 数据获取设置</div>', unsafe_allow_html=True)
        
        # 交易所选择
        exchange_id = st.selectbox(
            "选择交易所",
            options=['binance', 'okx', 'bybit'],
            format_func=lambda x: config['exchanges'][x]['name']
        )
        
        # 市场类型
        market_type = st.radio(
            "市场类型",
            options=['spot', 'futures'],
            format_func=lambda x: '现货' if x == 'spot' else '永续合约'
        )
        
        # 交易对设置
        st.markdown("**交易对设置**")
        col1, col2 = st.columns(2)
        with col1:
            base_currency = st.text_input("基础货币", value="BTC")
        with col2:
            quote_currency = st.text_input("计价货币", value="USDT")
        
        # 时间周期
        timeframe = st.selectbox(
            "时间周期",
            options=['1m', '5m', '15m', '30m', '1h', '4h', '1d', '1w'],
            index=4
        )
        
        # 时间范围
        st.markdown("**时间范围**")
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input(
                "开始日期",
                value=datetime.now() - timedelta(days=30)
            )
        with col2:
            end_date = st.date_input(
                "结束日期",
                value=datetime.now()
            )
        
        # 获取数据按钮
        st.markdown("---")
        if st.button("🚀 获取数据", use_container_width=True, type="primary"):
            with st.spinner("正在获取数据..."):
                try:
                    # 初始化交易所管理器
                    if not st.session_state.exchange_manager:
                        st.session_state.exchange_manager = ExchangeManager(
                            proxy_config=config['proxy'],
                            timezone=config.get('timezone', 'Asia/Shanghai')
                        )
                    
                    # 初始化交易所
                    success = st.session_state.exchange_manager.initialize_exchange(
                        exchange_id, market_type
                    )
                    
                    if not success:
                        st.error("初始化交易所失败")
                        return
                    
                    # 获取交易对符号
                    symbol = st.session_state.exchange_manager.get_symbol(
                        base_currency.upper(),
                        quote_currency.upper(),
                        market_type
                    )
                    
                    # 获取数据
                    df = st.session_state.exchange_manager.fetch_ohlcv_range(
                        symbol=symbol,
                        timeframe=timeframe,
                        start_date=start_date.strftime('%Y-%m-%d'),
                        end_date=end_date.strftime('%Y-%m-%d')
                    )
                    
                    if df.empty:
                        st.warning("未获取到数据，请检查参数设置")
                    else:
                        st.session_state.data = df
                        st.success(f"成功获取 {len(df)} 条数据！")
                        
                except Exception as e:
                    st.error(f"获取数据失败: {e}")
    
    # 主内容区域
    if st.session_state.data is not None:
        df = st.session_state.data
        
        # 数据概览
        st.markdown('<div class="section-header">📈 数据概览</div>', unsafe_allow_html=True)
        
        # 时区提示
        timezone_name = config.get('timezone', 'Asia/Shanghai')
        timezone_display = "北京时间 (UTC+8)" if timezone_name == 'Asia/Shanghai' else timezone_name
        st.info(f"⏰ 时区: {timezone_display}")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("数据条数", len(df))
        with col2:
            st.metric("开始时间", df['datetime'].iloc[0].strftime('%Y-%m-%d %H:%M'))
        with col3:
            st.metric("结束时间", df['datetime'].iloc[-1].strftime('%Y-%m-%d %H:%M'))
        with col4:
            st.metric("最新价格", f"{df['close'].iloc[-1]:.2f}")
        
        # 技术指标选择
        st.markdown('<div class="section-header">📊 技术指标</div>', unsafe_allow_html=True)
        
        if st.session_state.indicator_calculator.is_available():
            available_indicators = IndicatorCalculator.get_available_indicators()
            
            # 指标选择
            selected = st.multiselect(
                "选择要计算的技术指标",
                options=list(available_indicators.keys()),
                format_func=lambda x: f"{x} - {available_indicators[x]['name']}",
                default=st.session_state.selected_indicators
            )
            
            if selected:
                if st.button("计算指标", type="primary"):
                    with st.spinner("正在计算指标..."):
                        try:
                            df = st.session_state.indicator_calculator.calculate_multiple_indicators(
                                df, selected
                            )
                            st.session_state.data = df
                            st.session_state.selected_indicators = selected
                            st.success("指标计算完成！")
                        except Exception as e:
                            st.error(f"计算指标失败: {e}")
        else:
            st.warning("TA-Lib未安装，无法计算技术指标。请运行: pip install TA-Lib")
        
        # 数据可视化
        st.markdown('<div class="section-header">📉 数据可视化</div>', unsafe_allow_html=True)
        
        # 显示最近的数据条数
        display_rows = st.slider("显示最近的数据条数", 50, min(500, len(df)), 200)
        display_df = df.tail(display_rows)
        
        # 创建图表
        fig = create_candlestick_chart(display_df, st.session_state.selected_indicators)
        st.plotly_chart(fig, use_container_width=True)
        
        # 数据表格
        st.markdown('<div class="section-header">📋 数据表格</div>', unsafe_allow_html=True)
        
        # 显示选项
        col1, col2 = st.columns([3, 1])
        with col1:
            show_all = st.checkbox("显示所有列", value=False)
        with col2:
            table_rows = st.number_input("显示行数", 10, 100, 20)
        
        if show_all:
            st.dataframe(df.tail(table_rows), use_container_width=True)
        else:
            basic_cols = ['datetime', 'open', 'high', 'low', 'close', 'volume']
            st.dataframe(df[basic_cols].tail(table_rows), use_container_width=True)
        
        # 数据统计
        with st.expander("📊 数据统计信息"):
            st.write(df.describe())
        
        # 数据导出
        st.markdown('<div class="section-header">📥 数据导出</div>', unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        
        # 生成文件名（包含交易所和市场类型）
        market_label = 'futures' if market_type == 'futures' else 'spot'
        base_filename = f"{exchange_id}_{market_label}_{base_currency}{quote_currency}_{timeframe}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        with col1:
            # CSV导出
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 下载CSV文件",
                data=csv,
                file_name=f"{base_filename}.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col2:
            # Excel导出
            try:
                from io import BytesIO
                buffer = BytesIO()
                # 移除时区信息以兼容Excel
                df_export = df.copy()
                if 'datetime' in df_export.columns:
                    df_export['datetime'] = df_export['datetime'].dt.tz_localize(None)
                
                with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                    df_export.to_excel(writer, index=False, sheet_name='KlineData')
                excel_data = buffer.getvalue()
                
                st.download_button(
                    label="📥 下载Excel文件",
                    data=excel_data,
                    file_name=f"{base_filename}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )
            except ImportError:
                st.info("需要安装openpyxl才能导出Excel: pip install openpyxl")
        
        with col3:
            # JSON导出
            json_data = df.to_json(orient='records', date_format='iso').encode('utf-8')
            st.download_button(
                label="📥 下载JSON文件",
                data=json_data,
                file_name=f"{base_filename}.json",
                mime="application/json",
                use_container_width=True
            )
    
    else:
        # 欢迎页面
        st.markdown('<div class="info-box">', unsafe_allow_html=True)
        st.markdown("""
        ### 👋 欢迎使用K线数据下载器
        
        **功能特点：**
        - 🌐 支持多个交易所：Binance、OKX、Bybit
        - 📊 支持现货和永续合约市场
        - ⏰ 灵活的时间周期选择
        - 📈 丰富的技术指标计算（基于TA-Lib）
        - 📉 交互式K线图表展示
        - 💾 多种格式数据导出（CSV、Excel、JSON）
        
        **使用步骤：**
        1. 在左侧边栏选择交易所和市场类型
        2. 设置交易对和时间范围
        3. 点击"获取数据"按钮
        4. 选择需要计算的技术指标
        5. 查看图表和数据
        6. 导出数据文件
        
        **注意事项：**
        - 程序默认使用Clash代理（127.0.0.1:7890）
        - 首次使用可能需要等待交易所数据加载
        - 技术指标计算需要安装TA-Lib库
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # 页脚
    st.markdown("---")
    st.markdown(
        '<div style="text-align: center; color: #7f8c8d; font-size: 0.9rem;">'
        '💡 提示：确保Clash代理已启动 | 📚 技术支持：CCXT + TA-Lib + Streamlit'
        '</div>',
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
