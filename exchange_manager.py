"""
交易所管理模块
负责处理不同交易所的连接和数据获取
"""

import ccxt
import pandas as pd
from datetime import datetime, timedelta
from typing import Optional, Dict, List
import logging


class ExchangeManager:
    """交易所管理器"""
    
    # 交易所配置
    EXCHANGE_CONFIG = {
        'binance': {
            'spot_suffix': '',
            'futures_suffix': '',
            'spot_options': {'defaultType': 'spot'},
            'futures_options': {'defaultType': 'future'},
        },
        'okx': {
            'spot_suffix': '',
            'futures_suffix': ':USDT',
            'spot_options': {'defaultType': 'spot'},
            'futures_options': {'defaultType': 'swap'},
        },
        'bybit': {
            'spot_suffix': '',
            'futures_suffix': '',
            'spot_options': {'defaultType': 'spot'},
            'futures_options': {'defaultType': 'linear'},
        }
    }
    
    def __init__(self, proxy_config: Optional[Dict] = None, timezone: str = 'Asia/Shanghai'):
        """
        初始化交易所管理器
        
        Args:
            proxy_config: 代理配置字典，包含http和https代理地址
            timezone: 时区设置，默认为北京时间 (Asia/Shanghai)
        """
        self.logger = logging.getLogger(__name__)
        self.proxy_config = proxy_config or {
            'http': 'http://127.0.0.1:7890',
            'https': 'http://127.0.0.1:7890'
        }
        self.timezone = timezone
        self.exchange = None
        self.current_exchange_id = None
        self.current_market_type = None
        
    def initialize_exchange(self, exchange_id: str, market_type: str = 'spot') -> bool:
        """
        初始化交易所连接
        
        Args:
            exchange_id: 交易所ID (binance, okx, bybit)
            market_type: 市场类型 (spot, futures)
            
        Returns:
            bool: 是否成功初始化
        """
        try:
            if exchange_id not in self.EXCHANGE_CONFIG:
                raise ValueError(f"不支持的交易所: {exchange_id}")
            
            # 获取交易所类
            exchange_class = getattr(ccxt, exchange_id)
            
            # 配置选项
            config = self.EXCHANGE_CONFIG[exchange_id]
            if market_type == 'futures':
                options = config['futures_options']
            else:
                options = config['spot_options']
            
            # 创建交易所实例
            self.exchange = exchange_class({
                'proxies': self.proxy_config,
                'enableRateLimit': True,
                'options': options,
            })
            
            self.current_exchange_id = exchange_id
            self.current_market_type = market_type
            
            # 加载市场数据
            self.exchange.load_markets()
            
            self.logger.info(f"成功初始化交易所: {exchange_id} ({market_type})")
            return True
            
        except Exception as e:
            self.logger.error(f"初始化交易所失败: {e}")
            return False
    
    def get_symbol(self, base: str, quote: str, market_type: str = 'spot') -> str:
        """
        根据交易所和市场类型获取正确的交易对符号
        
        Args:
            base: 基础货币 (如 BTC)
            quote: 计价货币 (如 USDT)
            market_type: 市场类型 (spot, futures)
            
        Returns:
            str: 格式化的交易对符号
        """
        config = self.EXCHANGE_CONFIG[self.current_exchange_id]
        
        if market_type == 'futures':
            suffix = config['futures_suffix']
        else:
            suffix = config['spot_suffix']
        
        # 标准格式
        symbol = f"{base}/{quote}{suffix}"
        
        return symbol
    
    def fetch_ohlcv(
        self,
        symbol: str,
        timeframe: str = '1h',
        since: Optional[int] = None,
        limit: int = 1000
    ) -> pd.DataFrame:
        """
        获取K线数据
        
        Args:
            symbol: 交易对符号
            timeframe: 时间周期 (1m, 5m, 15m, 1h, 4h, 1d等)
            since: 开始时间戳(毫秒)
            limit: 获取数量限制
            
        Returns:
            pd.DataFrame: K线数据
        """
        try:
            if not self.exchange:
                raise ValueError("交易所未初始化")
            
            ohlcv = self.exchange.fetch_ohlcv(
                symbol=symbol,
                timeframe=timeframe,
                since=since,
                limit=limit
            )
            
            # 转换为DataFrame
            df = pd.DataFrame(
                ohlcv,
                columns=['timestamp', 'open', 'high', 'low', 'close', 'volume']
            )
            
            # 转换时间戳为指定时区（默认北京时间 UTC+8）
            df['datetime'] = pd.to_datetime(df['timestamp'], unit='ms', utc=True).dt.tz_convert(self.timezone)
            
            # 重新排列列
            df = df[['datetime', 'timestamp', 'open', 'high', 'low', 'close', 'volume']]
            
            self.logger.info(f"成功获取 {len(df)} 条K线数据: {symbol} {timeframe}")
            return df
            
        except Exception as e:
            self.logger.error(f"获取K线数据失败: {e}")
            raise
    
    def fetch_ohlcv_range(
        self,
        symbol: str,
        timeframe: str,
        start_date: str,
        end_date: str
    ) -> pd.DataFrame:
        """
        获取指定时间范围的K线数据
        
        Args:
            symbol: 交易对符号
            timeframe: 时间周期
            start_date: 开始日期 (YYYY-MM-DD)
            end_date: 结束日期 (YYYY-MM-DD)
            
        Returns:
            pd.DataFrame: K线数据
        """
        try:
            # 转换日期为时间戳
            start_ts = int(datetime.strptime(start_date, '%Y-%m-%d').timestamp() * 1000)
            # end_date需要加1天，以包含当天的所有数据
            end_dt = datetime.strptime(end_date, '%Y-%m-%d')
            end_ts = int((end_dt + timedelta(days=1)).timestamp() * 1000)
            
            all_data = []
            current_ts = start_ts
            
            # 计算每次请求的时间跨度
            timeframe_ms = self.exchange.parse_timeframe(timeframe) * 1000
            # 不同交易所的limit不同，使用较小的值以兼容
            limit = 300  # OKX限制为300，使用保守值
            
            iteration = 0
            max_iterations = 10000  # 防止无限循环
            
            while current_ts < end_ts and iteration < max_iterations:
                iteration += 1
                
                try:
                    df = self.fetch_ohlcv(
                        symbol=symbol,
                        timeframe=timeframe,
                        since=current_ts,
                        limit=limit
                    )
                    
                    if df.empty:
                        # 如果没有数据，尝试跳过一段时间继续
                        self.logger.warning(f"第{iteration}次请求未获取到数据，跳过")
                        current_ts += timeframe_ms * limit
                        continue
                    
                    # 记录原始数据的最后时间戳，用于更新current_ts
                    last_ts = int(df['timestamp'].iloc[-1])
                    
                    # 过滤超出结束时间的数据（不包含end_ts当天的0点）
                    df_filtered = df[df['timestamp'] < end_ts]
                    if not df_filtered.empty:
                        all_data.append(df_filtered)
                        self.logger.info(f"第{iteration}次请求: 获取{len(df)}条，保留{len(df_filtered)}条")
                    
                    # 更新时间戳到下一批数据的起始位置
                    current_ts = last_ts + timeframe_ms
                    
                    # 如果过滤后没有数据了，说明已经超出范围
                    if df_filtered.empty:
                        self.logger.info(f"已超出目标时间范围，停止获取")
                        break
                    
                    # 检查是否已经到达或超过结束时间
                    if last_ts >= end_ts:
                        self.logger.info(f"已到达结束时间，停止获取")
                        break
                        
                except Exception as e:
                    self.logger.warning(f"第{iteration}次请求出错: {e}, 继续下一批")
                    current_ts += timeframe_ms * limit
            
            if not all_data:
                return pd.DataFrame()
            
            # 合并所有数据
            result = pd.concat(all_data, ignore_index=True)
            
            # 去重并排序
            result = result.drop_duplicates(subset=['timestamp']).sort_values('timestamp').reset_index(drop=True)
            
            self.logger.info(f"成功获取时间范围数据: {len(result)} 条")
            return result
            
        except Exception as e:
            self.logger.error(f"获取时间范围数据失败: {e}")
            raise
    
    def get_available_symbols(self, market_type: str = 'spot', quote: str = 'USDT') -> List[str]:
        """
        获取可用的交易对列表
        
        Args:
            market_type: 市场类型
            quote: 计价货币
            
        Returns:
            List[str]: 交易对列表
        """
        try:
            if not self.exchange:
                return []
            
            markets = self.exchange.load_markets()
            symbols = []
            
            for symbol, market in markets.items():
                # 根据市场类型过滤
                if market_type == 'spot' and market.get('spot'):
                    if market['quote'] == quote:
                        symbols.append(market['base'])
                elif market_type == 'futures' and (market.get('future') or market.get('swap') or market.get('linear')):
                    if market['quote'] == quote:
                        symbols.append(market['base'])
            
            return sorted(symbols)
            
        except Exception as e:
            self.logger.error(f"获取交易对列表失败: {e}")
            return []
