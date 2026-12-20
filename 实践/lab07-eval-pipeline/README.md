# lab07：评测流水线

## 目标

对 lab03 或规则函数跑可复现评测，输出报告。默认评测“结构化字段规则”，不强制每次都打真实模型，便于先把流水线跑通。

## 运行

```powershell
$env:PYTHONPATH = "实践"
python 实践/lab07-eval-pipeline/run_eval.py
```

若要评测真实抽取模型：

```powershell
python 实践/lab07-eval-pipeline/run_eval.py --live
```

## 改造题

1. 增加失败样本明细
2. 为 lab05 另做一套拒答评测
3. 对比两个版本并写结论：是否采用

## 过关

- 一键生成报告
- 报告含通过率和失败样本
- 完成一次版本对比说明
