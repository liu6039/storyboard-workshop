# 分镜工坊 · AI 短剧分镜助手

输入一句话剧情，选择风格、时长与画幅，生成三幕结构、人物一致性锚点和逐镜分镜表（景别 / 运镜 / 动作 / 台词 / 首帧建议 / 转场 / 可直接粘贴到视频生成工具的提示词），支持每镜提示词复制与 Markdown 提示词包导出。

参赛项目：OpenCSG 开放引力 OPC 先锋挑战赛（盐城站）。

## OPC 平台调用说明

核心功能通过 OPC 社区平台调用大模型：OpenAI 兼容网关 `https://opencsg.com/aigateway/v1`，模型可选 `deepseek-v4-pro`、`glm-5.3`、`kimi-k3`、`qwen3.8-max` 等。已实测经 CC Switch 接入 OpenCode 调用 `qwen3.8-max` 成功返回。

浏览器直连网关会被 CORS 拦截（预检 403），因此真实调用需要一层转发，见下方两种方式。API Key 由使用者在页面中临时填入，只随请求发送，不保存在页面、不写入仓库。

## 演示模式

无 Key 时点页面上的「演示样例」，可看预置的雨夜古镇 6 镜完整效果（标题、三幕、锚点、分镜卡、复制与导出均可操作）。

## 本地运行（真实调用）

```bash
python proxy.py
# 打开 http://127.0.0.1:8765 ，填入自己的 OpenCSG API Key 后生成
```

`proxy.py` 只用 Python 标准库：托管本页，并把 `/api/chat` 透传到 OpenCSG 网关，不保存、不打印 Key。

## 云端演示（Cloudflare Worker 转发）

演示链接（Worker 转发层已部署）：https://liu6039.github.io/storyboard-workshop/?api=https://storyboard-proxy.3221552369.workers.dev

在页面填入自己的 OpenCSG Key 即可真实生成；演示模式免 Key。Worker 只透传 Authorization 到网关并加 CORS 头，不存 Key。切勿把 Key 写进代码或仓库。

自行部署：在 Cloudflare 新建 Worker，粘贴本仓库 `worker.js` 并部署，打开演示页时加参数 `?api=https://你的worker域名`，页面会把请求发到 `<worker>/api/chat`。

## 生成式 AI 使用披露

本项目由参赛者使用 AI 辅助开发（代码与文案），核心功能通过 OPC 社区平台调用大模型实现剧情扩写与分镜生成；项目创意、场景选择与最终审核由参赛者完成。
