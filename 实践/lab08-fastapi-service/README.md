# lab08：把抽取能力服务化

对应第 15 课。把 lab03 的抽取器包成最小 FastAPI 服务。

## 运行

```powershell
$env:PYTHONPATH = "实践;实践/lab03-structured-extract"
uvicorn app:app --app-dir 实践/lab08-fastapi-service --reload
```

然后访问：

- `GET http://127.0.0.1:8000/health`
- `POST http://127.0.0.1:8000/extract`，JSON body：`{"text":"..."}`

## 过关

- 健康检查可用
- 非法空文本返回 4xx
- 超时或模型失败时不返回原始堆栈
