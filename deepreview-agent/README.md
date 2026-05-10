# DeepReview-Agent

一个面向 PyTorch 深度学习项目的 AI Code Review & Debug Agent。

## 功能

- AST 静态代码分析
- RAG 知识库检索
- GPT 代码审查
- 自动修复建议
- FastAPI 接口

## 项目结构

```text
deepreview-agent/
│
├── app/
│   ├── main.py
│   ├── reviewer.py
│   ├── ast_checker.py
│   ├── rag_engine.py
│   ├── prompt.py
│   └── utils.py
│
├── knowledge/
├── vector_store/
├── examples/
├── requirements.txt
└── README.md
```

## 安装

```bash
pip install -r requirements.txt
```

## 配置 OpenAI API Key

Linux / Mac:

```bash
export OPENAI_API_KEY=your_api_key
```

Windows:

```bash
set OPENAI_API_KEY=your_api_key
```

## 构建向量数据库

```bash
python build_vector_store.py
```

## 启动服务

```bash
uvicorn app.main:app --reload
```

## 测试接口

```bash
curl -X POST http://127.0.0.1:8000/review \
-H "Content-Type: application/json" \
-d "{\"code\":\"print('hello')\"}"
```