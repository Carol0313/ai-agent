# 第 4 课：调用 LLM API

从这课开始，你要能稳定地把模型接进自己的程序。

## 学完你能做到

- 用环境变量配置 OpenAI 兼容接口
- 完成一次聊天补全和一次流式输出
- 记录耗时与 token 用量
- 处理超时、鉴权失败和空响应

## 核心概念

### 1. 兼容接口

本课程统一使用 OpenAI 兼容 Chat Completions 风格，这样你可以切换官方 API、国内网关或本地服务。

关键配置：

- `LLM_API_KEY`
- `LLM_BASE_URL`
- `LLM_MODEL`

### 2. 消息角色

| 角色 | 用途 |
|------|------|
| system | 长期规则、角色、输出约束 |
| user | 用户或上游系统输入 |
| assistant | 模型历史回复 |
| tool | 工具执行结果 |

系统提示放规则，用户提示放本次任务。不要把全部业务规则只写在用户一句话里。

### 3. 最小调用

```python
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ["LLM_BASE_URL"],
)

resp = client.chat.completions.create(
    model=os.environ["LLM_MODEL"],
    temperature=0.2,
    messages=[
        {"role": "system", "content": "你是严谨的助手，不知道就说不知道。"},
        {"role": "user", "content": "用三句话解释什么是 token。"},
    ],
    timeout=30,
)

print(resp.choices[0].message.content)
print(resp.usage)
```

### 4. 流式输出

流式改善的是等待体验，不是答案质量。CLI 和聊天界面都应该支持。

```python
stream = client.chat.completions.create(
    model=os.environ["LLM_MODEL"],
    messages=[{"role": "user", "content": "讲一个工程师学 LLM 的建议"}],
    stream=True,
)

for event in stream:
    delta = event.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
```

### 5. 用量与成本

每次调用后记录：

- model
- latency_ms
- prompt_tokens
- completion_tokens
- 是否成功

没有这些数字，你无法做优化。后面的评测课会反复用到。

### 6. 失败分类

| 现象 | 优先检查 |
|------|----------|
| 401 | Key 或 Base URL |
| 404 | 模型名或路径 |
| 429 | 限流，退避重试 |
| timeout | 超时设置、网络、模型排队 |
| 空 content | 是否被截断、是否只返回了工具调用 |

## 动手

完成 `实践/lab02-llm-chat/`：

- 命令行多轮对话
- 支持流式输出
- 每轮打印耗时和 token
- 输入 `exit` 退出

## 练习

1. 增加 `/reset` 清空历史。
2. 历史超过 N 轮时，只保留最近 N 轮，并观察回答是否丢失关键信息。
3. 把 temperature 分别设为 0 和 1，对同一问题各问 3 次，记录差异。

## 过关标准

- [ ] `.env` 配置成功，代码中无密钥
- [ ] 流式对话可用
- [ ] 能展示至少 3 次调用的用量记录
- [ ] 故意填错 Key 时，程序给出可读错误

## 常见错误

- Base URL 少了 `/v1` 或多了完整 path
- 把历史对话无限累积，最终超出窗口
- 流式模式下仍按非流式字段取完整 `usage`

## 下一步

[../03-提示词与结构化输出/01-提示词工程.md](../03-提示词与结构化输出/01-提示词工程.md)
