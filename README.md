# OpenClaw WeChat Bot

基于 gewechat 的微信机器人，对接 OpenClaw API。

## 功能

- 接收微信私聊和群聊消息
- 转发到 OpenClaw 处理
- 返回 AI 回复

## 部署到 GitHub Codespaces

1. Fork 本仓库
2. 在 GitHub 页面点击 `Code` → `Codespaces` → `Create codespace`
3. 等待环境初始化
4. 在终端运行：`python bot.py`
5. 扫码登录微信

## 配置

复制 `.env.example` 为 `.env`，填写：

```
OPENCLAW_API_KEY=你的OpenClaw API密钥
OPENCLAW_BASE_URL=http://localhost:8080  # OpenClaw网关地址
```

## 保活

Codespaces 30分钟无操作会休眠。已内置保活脚本，每5分钟自动 ping。

## 注意事项

- 免费额度：每月120小时
- 微信扫码后不要退出 Codespaces
- 建议绑定微信小号，非主号
