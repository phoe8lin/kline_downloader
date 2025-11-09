#!/bin/bash

# K线数据下载器启动脚本

# 设置Python解释器路径
PYTHON_PATH="/opt/anaconda3/envs/trade/bin/python"

# 检查Python是否存在
if [ ! -f "$PYTHON_PATH" ]; then
    echo "错误: Python解释器不存在: $PYTHON_PATH"
    echo "请修改run.sh中的PYTHON_PATH变量"
    exit 1
fi

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 切换到脚本目录
cd "$SCRIPT_DIR"

# 创建必要的目录
mkdir -p data
mkdir -p logs

# 检查依赖
echo "检查依赖..."
$PYTHON_PATH -c "import streamlit" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "警告: streamlit未安装"
    echo "正在安装依赖..."
    $PYTHON_PATH -m pip install -r requirements.txt
fi

# 启动应用
echo "启动K线数据下载器..."
echo "浏览器将自动打开，如果没有自动打开，请访问: http://localhost:8501"
echo "按 Ctrl+C 停止程序"
echo ""

$PYTHON_PATH -m streamlit run download_app.py --server.port 8501 --server.address localhost
