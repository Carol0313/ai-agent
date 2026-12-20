# lab06：研究助手 Agent

## 目标

做一个基于本地资料的多步研究助手。它必须能搜索、阅读、给出证据，并在超步数时停止。

## 运行

```powershell
$env:PYTHONPATH = "实践"
python 实践/lab06-research-agent/research_agent.py "RAG 系统在什么情况下应该拒答？"
```

## 改造题（只选一项）

1. 增加工作记忆 JSON，记录已确认事实
2. 开始前先输出粗计划
3. 最终答案必须通过“引用文件存在”检查

## 过关

- 有工具轨迹
- 有 max_steps
- 结论能回溯到本地资料
- 完成一次工作流 vs Agent 的对比说明
