# lab03：结构化信息抽取

## 目标

把课程反馈抽取成经过校验的 JSON。校验失败时自动重试 1 次。

## 运行

```powershell
$env:PYTHONPATH = "实践"
python 实践/lab03-structured-extract/extract.py "这课例子很好，但实验步骤有点跳，希望补充 Windows 命令。"
```

## 改造题

1. 增加 `confidence` 字段，范围 0–1
2. 对 `samples.json` 全量跑一遍，统计 Schema 通过率
3. 比较“把校验错误喂回模型”和“原样重问”的差别

## 过关

- 输出能通过 Pydantic 校验
- 失败不会直接崩溃
- 至少记录 1 条失败或边界样本
