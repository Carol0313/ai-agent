# 第 2 课：API、异步与工程习惯

LLM 应用几乎都在做同一件事：接收请求，调用外部 API，处理 JSON，返回结果。本课补齐这个底座。

## 学完你能做到

- 读懂 HTTP 方法、状态码、Header、JSON Body
- 用 `httpx` 调用 REST API，并设置超时
- 区分同步与异步，知道什么时候该用 `async`
- 养成日志、重试、幂等这些工程习惯

## 核心概念

### 1. HTTP 最小必要知识

| 概念 | 你要记住的 |
|------|------------|
| GET | 读取资源 |
| POST | 提交数据，LLM API 基本都是 POST |
| 200 | 成功 |
| 401 / 403 | 密钥或权限问题 |
| 429 | 频率超限，应退避重试 |
| 500 / 503 | 服务端故障，可有限重试 |
| Timeout | 你等太久，必须由你的代码主动设置 |

LLM 请求示例：

```python
import httpx

response = httpx.post(
    "https://api.example.com/v1/chat/completions",
    headers={"Authorization": "Bearer YOUR_KEY"},
    json={"model": "demo", "messages": [{"role": "user", "content": "你好"}]},
    timeout=30.0,
)
response.raise_for_status()
data = response.json()
```

真实项目里密钥从环境变量读取，不要写成上面这种示例值。

### 2. JSON 是系统边界

模型输出、工具参数、配置文件，最终都要变成结构化数据。边界上必须校验：

- 字段在不在
- 类型对不对
- 枚举值合不合法

这就是后面 Pydantic 要解决的问题。

### 3. 超时、重试、退避

没有超时的网络调用，会把整个 Agent 卡死。

重试只用于**短暂故障**：超时、429、部分 5xx。  
参数错误、401、业务校验失败，重试没有意义。

```python
import time
import httpx

def post_with_retry(url: str, payload: dict, retries: int = 3) -> dict:
    delay = 1.0
    last_error: Exception | None = None
    for _ in range(retries):
        try:
            r = httpx.post(url, json=payload, timeout=20.0)
            if r.status_code in {429, 500, 502, 503}:
                time.sleep(delay)
                delay *= 2
                continue
            r.raise_for_status()
            return r.json()
        except httpx.TimeoutException as exc:
            last_error = exc
            time.sleep(delay)
            delay *= 2
    raise RuntimeError(f"请求失败: {last_error}")
```

### 4. 同步还是异步

- 脚本、实验、单用户 CLI：先用同步，简单可靠。
- Web 服务要同时处理很多请求：再用 `async`。

不要为了“看起来高级”把 lab01 改成异步。先正确，再并发。

### 5. 日志是未来的评测数据

每次外部调用至少记录：

- 请求 ID
- 目标系统
- 耗时
- 成功或失败
- 关键输入摘要（注意脱敏）

```python
import logging
import time

logger = logging.getLogger(__name__)

def timed_call() -> None:
    start = time.perf_counter()
    try:
        ...
        logger.info("llm_call_ok", extra={"elapsed_ms": int((time.perf_counter() - start) * 1000)})
    except Exception:
        logger.exception("llm_call_failed")
        raise
```

### 6. Git 最低要求

你至少要会：

```powershell
git init
git status
git add .
git commit -m "完成 lab01 待办 CLI"
```

每个实验过关后提交一次。提交说明写“为什么”，例如：`为 lab01 增加空标题校验和测试`。

本课程不强制你现在就开 GitHub，但本地要能回看历史。

## 动手

1. 用 `httpx` 请求一个公开 JSON API，打印状态码和 1 个字段。
2. 故意把超时设成 `0.001`，观察异常类型。
3. 给 lab01 增加 `logging`，记录每次命令和是否成功。

## 练习

1. 写函数：遇到 429 最多重试 3 次，指数退避。
2. 写函数：把 API 错误映射成用户能看懂的中文信息。
3. 解释：为什么 Agent 里的“写文件工具”需要考虑重复执行。

## 过关标准

- [ ] 能独立发出带超时的 HTTP 请求
- [ ] 能区分该重试和不该重试的错误
- [ ] lab01 有基础日志
- [ ] 本地至少有 1 次 git commit（若你已安装 Git）

## 常见错误

- 不看状态码，直接 `response.json()`
- 把 API Key 打印到日志
- 失败后无限重试，造成费用和封禁

## 下一步

进入第 3 课：[../02-LLM原理与API/01-LLM如何工作.md](../02-LLM原理与API/01-LLM如何工作.md)
