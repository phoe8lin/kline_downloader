"""
技术指标计算模块
使用TA-Lib计算各种技术指标
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional
import logging

try:
    import talib
    TALIB_AVAILABLE = True
except ImportError:
    TALIB_AVAILABLE = False
    print("警告: TA-Lib未安装，指标计算功能将不可用")


class IndicatorCalculator:
    """技术指标计算器"""
    
    # 可用指标配置
    INDICATORS = {
        'SMA': {
            'name': '简单移动平均线',
            'params': {'timeperiod': 20},
            'function': 'SMA'
        },
        'EMA': {
            'name': '指数移动平均线',
            'params': {'timeperiod': 20},
            'function': 'EMA'
        },
        'RSI': {
            'name': '相对强弱指标',
            'params': {'timeperiod': 14},
            'function': 'RSI'
        },
        'MACD': {
            'name': 'MACD指标',
            'params': {'fastperiod': 12, 'slowperiod': 26, 'signalperiod': 9},
            'function': 'MACD'
        },
        'BBANDS': {
            'name': '布林带',
            'params': {'timeperiod': 20, 'nbdevup': 2, 'nbdevdn': 2},
            'function': 'BBANDS'
        },
        'STOCH': {
            'name': '随机指标',
            'params': {'fastk_period': 14, 'slowk_period': 3, 'slowd_period': 3},
            'function': 'STOCH'
        },
        'ATR': {
            'name': '平均真实波幅',
            'params': {'timeperiod': 14},
            'function': 'ATR'
        },
        'ADX': {
            'name': '平均趋向指标',
            'params': {'timeperiod': 14},
            'function': 'ADX'
        },
        'CCI': {
            'name': '顺势指标',
            'params': {'timeperiod': 14},
            'function': 'CCI'
        },
        'MOM': {
            'name': '动量指标',
            'params': {'timeperiod': 10},
            'function': 'MOM'
        },
        'OBV': {
            'name': '能量潮',
            'params': {},
            'function': 'OBV'
        },
        'SAR': {
            'name': '抛物线指标',
            'params': {'acceleration': 0.02, 'maximum': 0.2},
            'function': 'SAR'
        },
        'WILLR': {
            'name': '威廉指标',
            'params': {'timeperiod': 14},
            'function': 'WILLR'
        },
        'ROC': {
            'name': '变动率指标',
            'params': {'timeperiod': 10},
            'function': 'ROC'
        }
    }
    
    def __init__(self):
        """初始化指标计算器"""
        self.logger = logging.getLogger(__name__)
        self.talib_available = TALIB_AVAILABLE
        
        if not self.talib_available:
            self.logger.warning("TA-Lib未安装，指标计算功能不可用")
    
    def calculate_indicator(
        self,
        df: pd.DataFrame,
        indicator_name: str,
        params: Optional[Dict] = None
    ) -> pd.DataFrame:
        """
        计算单个指标
        
        Args:
            df: 包含OHLCV数据的DataFrame
            indicator_name: 指标名称
            params: 指标参数（可选，使用默认值）
            
        Returns:
            pd.DataFrame: 添加了指标列的DataFrame
        """
        if not self.talib_available:
            self.logger.error("TA-Lib未安装")
            return df
        
        if indicator_name not in self.INDICATORS:
            self.logger.error(f"不支持的指标: {indicator_name}")
            return df
        
        try:
            result_df = df.copy()
            indicator_config = self.INDICATORS[indicator_name]
            
            # 使用提供的参数或默认参数
            calc_params = params if params else indicator_config['params']
            
            # 准备数据
            high = df['high'].values
            low = df['low'].values
            close = df['close'].values
            volume = df['volume'].values
            
            # 根据指标类型计算
            if indicator_name == 'SMA':
                result_df[f'SMA_{calc_params["timeperiod"]}'] = talib.SMA(close, **calc_params)
                
            elif indicator_name == 'EMA':
                result_df[f'EMA_{calc_params["timeperiod"]}'] = talib.EMA(close, **calc_params)
                
            elif indicator_name == 'RSI':
                result_df[f'RSI_{calc_params["timeperiod"]}'] = talib.RSI(close, **calc_params)
                
            elif indicator_name == 'MACD':
                macd, signal, hist = talib.MACD(close, **calc_params)
                result_df['MACD'] = macd
                result_df['MACD_signal'] = signal
                result_df['MACD_hist'] = hist
                
            elif indicator_name == 'BBANDS':
                upper, middle, lower = talib.BBANDS(close, **calc_params)
                result_df['BB_upper'] = upper
                result_df['BB_middle'] = middle
                result_df['BB_lower'] = lower
                
            elif indicator_name == 'STOCH':
                slowk, slowd = talib.STOCH(high, low, close, **calc_params)
                result_df['STOCH_slowk'] = slowk
                result_df['STOCH_slowd'] = slowd
                
            elif indicator_name == 'ATR':
                result_df[f'ATR_{calc_params["timeperiod"]}'] = talib.ATR(high, low, close, **calc_params)
                
            elif indicator_name == 'ADX':
                result_df[f'ADX_{calc_params["timeperiod"]}'] = talib.ADX(high, low, close, **calc_params)
                
            elif indicator_name == 'CCI':
                result_df[f'CCI_{calc_params["timeperiod"]}'] = talib.CCI(high, low, close, **calc_params)
                
            elif indicator_name == 'MOM':
                result_df[f'MOM_{calc_params["timeperiod"]}'] = talib.MOM(close, **calc_params)
                
            elif indicator_name == 'OBV':
                result_df['OBV'] = talib.OBV(close, volume)
                
            elif indicator_name == 'SAR':
                result_df['SAR'] = talib.SAR(high, low, **calc_params)
                
            elif indicator_name == 'WILLR':
                result_df[f'WILLR_{calc_params["timeperiod"]}'] = talib.WILLR(high, low, close, **calc_params)
                
            elif indicator_name == 'ROC':
                result_df[f'ROC_{calc_params["timeperiod"]}'] = talib.ROC(close, **calc_params)
            
            self.logger.info(f"成功计算指标: {indicator_name}")
            return result_df
            
        except Exception as e:
            self.logger.error(f"计算指标失败 {indicator_name}: {e}")
            return df
    
    def calculate_multiple_indicators(
        self,
        df: pd.DataFrame,
        indicators: List[str],
        params_dict: Optional[Dict[str, Dict]] = None
    ) -> pd.DataFrame:
        """
        计算多个指标
        
        Args:
            df: 包含OHLCV数据的DataFrame
            indicators: 指标名称列表
            params_dict: 指标参数字典（可选）
            
        Returns:
            pd.DataFrame: 添加了所有指标列的DataFrame
        """
        result_df = df.copy()
        
        for indicator in indicators:
            params = params_dict.get(indicator) if params_dict else None
            result_df = self.calculate_indicator(result_df, indicator, params)
        
        return result_df
    
    @staticmethod
    def get_available_indicators() -> Dict:
        """
        获取所有可用指标的信息
        
        Returns:
            Dict: 指标信息字典
        """
        return IndicatorCalculator.INDICATORS
    
    def is_available(self) -> bool:
        """
        检查TA-Lib是否可用
        
        Returns:
            bool: TA-Lib是否可用
        """
        return self.talib_available
