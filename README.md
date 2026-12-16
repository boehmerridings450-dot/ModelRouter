# ModelRouter · 询盘路由与异常恢复

![运行截图](preview.jpg)

[演示视频](https://boehmerridings450-dot.github.io/boehmerridings450-dot/demos/ModelRouter.mp4)

```mermaid
flowchart LR
  来源校验 --> 缓存与请求合并 --> Flash --> Pro --> 人工复核
```


## [ModelRouter 询盘网关](https://boehmerridings450-dot.github.io/boehmerridings450-dot/agenteval/web/router.html)

基于 [AgentEval](https://github.com/boehmerridings450-dot/AgentEval) 离线对比，优先 Flash。公司名为空、HTTPS 或域名检查失败直接复核。超时或 5xx 重试一次，429 或格式错误直接切换 Pro，备用失败返回人工标记。只缓存主模型成功结果。两个模型共用供应商，无法隔离供应商整体故障。

- python router_eval.py 用已保存的 36 条结果回放，10 条规则分流，模拟调用 26 次。缓存有效期内原样重放无新增调用。另用模拟上游验证并发合并、限流和 6 条 DSH 故障用例。python -m unittest -v 运行测试，TEST_REDIS_URL 指向独立空 Redis 时还会验证跨实例读取。
- 默认不调用云端。仅在可信本机开启 ROUTER_LIVE=1 并设置 DEEPSEEK_API_KEY，启动后在 /docs 选 POST /api/router/classify，提交 history 数组与 row 对象，字段见下例。会向 DeepSeek 发送输入并产生费用。GET /api/router/metrics 提供进程计数。REDIS_URL 可选，未配置则使用进程内缓存。
- 示例输入 `{"history":[],"row":{"company":"Bay","domain":"bay.example","source":"https://bay.example","qty":"20","product":"pump"}}`
- 单用户本机演示，默认 60 请求/秒、4 并发、缓存 300 秒。限流和相同请求合并仅在一个进程内生效。无公网鉴权、租户隔离或真实工单派发，请勿直接暴露到公网。


本地运行 `python -m pip install -r requirements.txt` 后执行 `python -m uvicorn app:app --port 8770`。也可运行 `docker compose up --build` 并访问 http://127.0.0.1:8770 。容器默认仅展示回放。