# 第 1 课：Python 工程基础

AI 应用首先是软件。模型再强，脚本混乱、无法复现、没有测试，项目也走不远。

## 学完你能做到

- 用虚拟环境隔离依赖
- 把程序拆成模块：入口、业务、配置、工具
- 用类型标注和异常让错误可读
- 用 `pytest` 写最小测试

## 前置

会安装 Python，会在终端运行命令。不会也没关系，本课从工程习惯讲起。

## 核心概念

### 1. 项目比脚本重要

学习阶段最常见的写法：

```python
# 不推荐：所有逻辑、密钥、提示词都在一个文件
```

工程师写法：

```
lab01-cli-todo/
  README.md
  pyproject 或依赖说明
  src/todo_cli/
    __init__.py
    __main__.py
    cli.py
    store.py
    models.py
  tests/
    test_store.py
```

拆分标准很简单：**改存储逻辑时，不必打开命令行解析代码。**

### 2. 虚拟环境

不同项目依赖不同版本。每个项目一个 `.venv`。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -r requirements.txt
```

确认当前解释器：

```powershell
python -c "import sys; print(sys.executable)"
```

路径里应出现本项目的 `.venv`。

### 3. 类型标注

类型不是为了好看，是为了让你和助手都更少猜。

```python
def add_task(title: str, priority: int = 1) -> dict[str, str | int]:
    if not title.strip():
        raise ValueError("title 不能为空")
    return {"title": title.strip(), "priority": priority}
```

### 4. 异常要具体

```python
# 推荐
try:
    data = load_json(path)
except FileNotFoundError:
    raise SystemExit(f"找不到数据文件: {path}")
except json.JSONDecodeError as exc:
    raise SystemExit(f"数据文件不是合法 JSON: {exc}") from exc
```

不要空 `except:`。吞掉错误会让 Agent 线上故障无法排查。

### 5. 配置与代码分离

会变的东西不要写死：文件路径、模型名、超时、开关。密钥只放环境变量。

```python
import os

def get_data_path() -> str:
    return os.getenv("TODO_DATA_PATH", "data/tasks.json")
```

### 6. 测试最小集

每个核心函数至少覆盖：

- 正常路径
- 非法输入
- 边界条件（空列表、缺文件）

```python
def test_add_task_rejects_empty_title():
    try:
        add_task("   ")
        assert False, "应当抛出 ValueError"
    except ValueError:
        pass
```

后面会改用 `pytest.raises`，先理解“测试就是自动检查约定”。

## 动手

完成本课阅读后，进入 `实践/lab01-cli-todo/`。先自己实现 30 分钟，再看参考结构。

建议实现一个待办 CLI：

- `add` 添加任务
- `list` 列出任务
- `done` 完成任务
- 数据存在 JSON 文件

## 练习

1. 给 `priority` 加上范围校验，只允许 1–3。
2. 文件不存在时自动创建空列表，并写测试。
3. 用 `argparse` 或 `sys.argv` 做子命令，错误时返回非 0 退出码。

## 过关标准

- [ ] 能解释为什么要用虚拟环境
- [ ] lab01 能增删改查任务
- [ ] 至少 3 个测试通过
- [ ] 密钥和本机路径没有写进代码
- [ ] 你能不看代码讲清模块职责

## 常见错误

- 在系统全局 Python 里乱装包，过两周项目就坏
- 用中文路径时不做编码处理。读写文件一律 `encoding="utf-8"`
- 把测试写成 `print`，没有断言

## 下一步

[02-API与异步与工程习惯.md](02-API与异步与工程习惯.md)
