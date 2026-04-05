@echo off
chcp 65001 >nul

echo ========================================
echo OpenClaw WeChat Bot 启动器
echo ========================================

:: 检查 Python
echo 检查 Python 环境...
python --version

:: 安装依赖
echo 安装依赖...
pip install -r requirements.txt

:: 检查 .env 文件
if not exist ".env" (
    echo 警告: .env 文件不存在，复制 .env.example
    copy .env.example .env
    echo 请编辑 .env 文件配置你的 API 密钥
)

:: 启动
echo.
echo 启动机器人...
python bot.py

pause
