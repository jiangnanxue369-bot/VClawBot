#!/bin/bash

# 启动脚本

echo "================================"
echo "OpenClaw WeChat Bot 启动器"
echo "================================"

# 检查环境
echo "检查 Python 环境..."
python3 --version || python --version

# 安装依赖
echo "安装依赖..."
pip install -r requirements.txt

# 检查 .env 文件
if [ ! -f ".env" ]; then
    echo "警告: .env 文件不存在，复制 .env.example"
    cp .env.example .env
    echo "请编辑 .env 文件配置你的 API 密钥"
fi

# 启动
echo ""
echo "启动机器人..."
python bot.py
