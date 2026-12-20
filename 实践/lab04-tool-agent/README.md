# lab04：工具调用 Agent

## 目标

实现最小工具循环：模型选工具，程序校验并执行，限制步数，打印轨迹。

## 运行

```powershell
$env:PYTHONPATH = "实践"
python 实践/lab04-tool-agent/agent.py "现在几点？再帮我算 23*17"
python 实践/lab04-tool-agent/agent.py "在笔记里搜索 RAG"
```

## 改造题

1. 增加一个只读工具 `list_notes`
2. 用户要求读取仓库外路径时必须拒绝
3. 把 `max_steps` 改为 1，记录失败现象

## 过关

- 至少 3 个工具
- 未注册工具不能执行
- 能打印 tool 轨迹
- 计算器不能执行任意 Python 代码
