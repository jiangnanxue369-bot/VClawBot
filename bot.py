import os
import time
import json
import requests
import schedule
from flask import Flask, request
from dotenv import load_dotenv
from threading import Thread

load_dotenv()

# 配置
OPENCLAW_API_KEY = os.getenv('OPENCLAW_API_KEY', '')
OPENCLAW_BASE_URL = os.getenv('OPENCLAW_BASE_URL', 'http://localhost:8080')
WECHAT_APP_ID = os.getenv('WECHAT_APP_ID', '')
WECHAT_TOKEN = os.getenv('WECHAT_TOKEN', '')

app = Flask(__name__)

# 存储gewechat回调URL
gewechat_callback_url = None

def call_openclaw(message, sender_name=""):
    """调用 OpenClaw API"""
    try:
        headers = {
            'Authorization': f'Bearer {OPENCLAW_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        # 构建提示词
        prompt = f"[{sender_name}] {message}" if sender_name else message
        
        data = {
            'message': prompt,
            'session': f'wechat_{sender_name}'
        }
        
        response = requests.post(
            f'{OPENCLAW_BASE_URL}/api/chat',
            headers=headers,
            json=data,
            timeout=60
        )
        
        if response.status_code == 200:
            return response.json().get('response', '抱歉，处理失败')
        else:
            return f"API错误: {response.status_code}"
    except Exception as e:
        return f"调用失败: {str(e)}"

def send_wechat_msg(wxid, content):
    """发送微信消息"""
    try:
        if gewechat_callback_url:
            data = {
                'wxid': wxid,
                'content': content
            }
            requests.post(f'{gewechat_callback_url}/send', json=data, timeout=10)
    except Exception as e:
        print(f"发送消息失败: {e}")

@app.route('/gewechat/callback', methods=['POST'])
def gewechat_callback():
    """接收 gewechat 消息回调"""
    try:
        data = request.json
        print(f"收到消息: {json.dumps(data, ensure_ascii=False)}")
        
        # 解析消息
        msg_type = data.get('type')
        wxid = data.get('wxid')
        content = data.get('content', '')
        sender_name = data.get('sender_name', '')
        
        # 只处理文本消息
        if msg_type == 'text' and content:
            # 调用 OpenClaw
            reply = call_openclaw(content, sender_name)
            
            # 发送回复
            send_wechat_msg(wxid, reply)
        
        return {'code': 0, 'msg': 'success'}
    except Exception as e:
        print(f"处理消息出错: {e}")
        return {'code': -1, 'msg': str(e)}

@app.route('/gewechat/register', methods=['POST'])
def register_callback():
    """注册 gewechat 回调地址"""
    global gewechat_callback_url
    data = request.json
    callback_url = data.get('callback_url')
    if callback_url:
        gewechat_callback_url = callback_url
        print(f"已注册回调: {callback_url}")
        return {'code': 0, 'msg': 'registered'}
    return {'code': -1, 'msg': 'no callback_url'}

@app.route('/health', methods=['GET'])
def health():
    """健康检查"""
    return {'status': 'ok', 'time': time.time()}

def keep_alive():
    """保活任务"""
    try:
        requests.get('http://localhost:5000/health', timeout=5)
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] 保活 ping")
    except Exception as e:
        print(f"保活失败: {e}")

def run_scheduler():
    """运行定时任务"""
    schedule.every(5).minutes.do(keep_alive)
    while True:
        schedule.run_pending()
        time.sleep(1)

def main():
    print("=" * 50)
    print("OpenClaw WeChat Bot 启动中...")
    print("=" * 50)
    
    # 检查配置
    if not OPENCLAW_API_KEY:
        print("警告: 未配置 OPENCLAW_API_KEY")
    
    # 启动保活线程
    scheduler_thread = Thread(target=run_scheduler, daemon=True)
    scheduler_thread.start()
    
    # 启动 Flask
    print("\n服务已启动，访问: http://localhost:5000")
    print("等待 gewechat 连接...")
    print("\n请确保:")
    print("1. OpenClaw 网关已运行")
    print("2. gewechat 已配置回调地址")
    print("3. 微信已扫码登录\n")
    
    app.run(host='0.0.0.0', port=5000, debug=False)

if __name__ == '__main__':
    main()
