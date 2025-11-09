#!/bin/bash

# K线数据下载器安装脚本

echo "================================================"
echo "  K线数据下载器 - 安装脚本"
echo "================================================"
echo ""

# 设置Python路径
PYTHON_PATH="/opt/anaconda3/envs/trade/bin/python"
PIP_PATH="/opt/anaconda3/envs/trade/bin/pip"

# 检查Python
echo "1. 检查Python环境..."
if [ ! -f "$PYTHON_PATH" ]; then
    echo "❌ 错误: Python解释器不存在: $PYTHON_PATH"
    echo "请修改install.sh中的PYTHON_PATH变量"
    exit 1
fi

PYTHON_VERSION=$($PYTHON_PATH --version)
echo "✓ Python环境: $PYTHON_VERSION"
echo ""

# 检查TA-Lib系统依赖
echo "2. 检查TA-Lib系统依赖..."
if brew list ta-lib &>/dev/null; then
    echo "✓ TA-Lib已安装"
else
    echo "⚠️  TA-Lib未安装"
    read -p "是否现在安装TA-Lib? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "正在安装TA-Lib..."
        brew install ta-lib
        if [ $? -eq 0 ]; then
            echo "✓ TA-Lib安装成功"
        else
            echo "❌ TA-Lib安装失败，请手动安装: brew install ta-lib"
        fi
    else
        echo "⚠️  跳过TA-Lib安装（技术指标功能将不可用）"
    fi
fi
echo ""

# 检查Clash代理
echo "3. 检查Clash代理..."
if curl -x http://127.0.0.1:7890 -s --connect-timeout 3 https://www.google.com > /dev/null 2>&1; then
    echo "✓ Clash代理运行正常"
else
    echo "⚠️  Clash代理未运行或端口不是7890"
    echo "   请确保Clash代理已启动并运行在7890端口"
    echo "   或修改config.yaml中的代理设置"
fi
echo ""

# 创建必要的目录
echo "4. 创建必要的目录..."
mkdir -p data logs
echo "✓ 目录创建完成"
echo ""

# 安装Python依赖
echo "5. 安装Python依赖..."
echo "   这可能需要几分钟时间..."
$PIP_PATH install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Python依赖安装成功"
else
    echo "❌ Python依赖安装失败"
    echo "   请检查网络连接和requirements.txt文件"
    exit 1
fi
echo ""

# 设置启动脚本权限
echo "6. 设置启动脚本权限..."
chmod +x run.sh
echo "✓ 权限设置完成"
echo ""

# 完成
echo "================================================"
echo "  ✓ 安装完成！"
echo "================================================"
echo ""
echo "使用方法："
echo "  启动程序: ./run.sh"
echo "  测试功能: $PYTHON_PATH test_basic.py"
echo ""
echo "文档："
echo "  快速开始: cat QUICKSTART.md"
echo "  完整文档: cat README.md"
echo ""
echo "注意事项："
echo "  1. 确保Clash代理运行在7890端口"
echo "  2. 首次使用建议先运行测试脚本"
echo "  3. 如遇问题请查看logs/kline_downloader.log"
echo ""
