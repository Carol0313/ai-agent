# 云端 Agent 准备说明

本仓库远程地址：

https://github.com/Carol0313/ai-agent

云端 Agent 会在独立的 Ubuntu 环境中克隆这个仓库。本地 Windows 能跑，不代表云端已经准备好。

## 仓库侧已经准备的内容

- `.cursor/environment.json`：云端安装 Python 依赖
- `.cursor/skills/` 与 `.cursor/rules/`：教学和工程约定
- `AGENTS.md`：给云端和本地助手的仓库说明
- `.env.example`：只保留变量名，不含真实密钥

## 你需要在 Cursor 里完成的配置

1. 把 GitHub 账号连接到 Cursor，并授权 `Carol0313/ai-agent`
2. 在 Cloud Agents 面板为该仓库配置环境
3. 添加密钥，不要写进仓库：
   - `LLM_API_KEY`
   - `LLM_BASE_URL`
   - `LLM_MODEL`
   - 如需向量检索，再加 `EMBEDDING_MODEL`
4. 确认默认分支 `main` 上已经有课程文件。空仓库无法让云端 Agent 读到教程

## 云端运行注意

- 云端默认是 Linux，命令用 `python3`、`pip`，不要照搬 PowerShell 的激活方式
- 先跑不需要模型的检查：`python3 -m pytest -q`
- 需要调用模型的实验，依赖上面的密钥
- 学习进度仍写在 `笔记/进度.md`

## 建议的第一次云端任务

```
阅读 README.md 和 笔记/进度.md，告诉我当前该学哪一课。不要改代码。
```
