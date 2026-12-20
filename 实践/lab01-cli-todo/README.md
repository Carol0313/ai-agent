# lab01：待办 CLI

## 目标

独立完成一个可测试的命令行待办工具，建立工程底座。

## 建议你先自己实现

功能：

- `python -m todo_cli add "学习第1课"`
- `python -m todo_cli list`
- `python -m todo_cli done 1`

要求：

- 数据保存在 JSON
- 空标题要报错
- 至少 3 个测试
- 模块拆分，不要单文件堆逻辑

## 参考运行

在仓库根目录、已激活虚拟环境时：

```powershell
$env:PYTHONPATH = "实践/lab01-cli-todo/src"
python -m todo_cli add "完成 lab01"
python -m todo_cli list
pytest 实践/lab01-cli-todo/tests
```

## 改造题

1. 增加 priority，只允许 1–3
2. 支持 `delete`
3. 给 list 增加按完成状态过滤

## 过关

- 测试通过
- 你能讲清 `store.py` 和 `cli.py` 的分工
- 完成实验复盘
