# lab02：流式对话 CLI

## 目标

稳定调用 LLM API，支持多轮对话、流式输出和用量记录。

## 运行

```powershell
$env:PYTHONPATH = "实践"
python 实践/lab02-llm-chat/chat.py
```

命令：

- 直接输入问题
- `/reset` 清空历史
- `/exit` 退出

## 改造题

1. 历史超过 6 轮时自动截断，并观察是否丢失关键信息
2. 把每次调用记录追加到 `实践/lab02-llm-chat/output/usage.jsonl`
3. 对比 temperature=0 和 1 的三次回答差异

## 过关

- 密钥只来自 `.env`
- 能流式输出
- 每轮能看到耗时；若接口返回 usage，也能看到 token
