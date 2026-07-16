# RepoQA MVP

## 代码仓库智能问答与测试建议系统

RepoQA MVP 是一个基于 **FastAPI + 大语言模型** 的代码分析工具。

项目通过解析代码仓库、建立代码索引，并结合 LLM 对代码进行理解，实现代码仓库问答和自动化测试建议生成，帮助开发者快速理解陌生代码，并辅助设计测试方案。


## 项目功能

### 1. 代码仓库解析

支持对代码仓库进行解析：

- 遍历仓库文件
- 提取代码内容
- 按代码片段进行切分
- 生成代码索引文件

目前支持常见代码文件，如：

- C/C++
- Python
- Java


---

### 2. 代码智能问答

用户可以针对代码仓库提出问题，例如：

```
main.cpp实现了什么功能？
```

系统会根据问题检索相关代码片段，并结合大语言模型生成回答。


实现流程：

```
用户问题

↓

代码索引检索

↓

获取相关代码片段

↓

LLM分析生成答案
```


---

### 3. 自动测试建议生成

用户输入目标代码文件，例如：

```
main.cpp
```

系统会分析代码逻辑，并生成测试建议，包括：

- 功能分析
- 测试重点
- 正常场景测试
- 边界条件测试
- 异常情况测试


示例：

```
目标文件：

main.cpp


生成结果：

功能分析：
程序读取学生成绩文件，
利用最大堆结构获取成绩最高的学生。


测试重点：

1. 文件读取逻辑
2. 参数校验
3. 堆数据结构操作


异常测试：

1. 文件不存在
2. 输入格式错误
3. 空文件输入
```


---
# Demo

## 代码智能问答

输入代码相关问题，系统会检索仓库中的相关代码片段，并结合大语言模型生成回答。
系统返回：
- 代码功能分析
- 相关实现说明
- 参考代码文件
效果展示：

![Demo](docs/demo.png)

---
# 技术栈

## 后端

- Python
- FastAPI
- Pydantic
- Uvicorn


## 大语言模型

- OpenAI Compatible API
- SiliconFlow
- Qwen2.5-7B-Instruct


## 数据处理

- 文件解析
- 代码切片
- JSON索引存储


---

# 项目结构

```
RepoQA-MVP

├── app
│
│   ├── llm
│   │   └── siliconflow.py       # LLM调用
│   │
│   ├── routers                 # API接口
│   │   ├── qa.py
│   │   ├── repo.py
│   │   └── test_suggestion.py
│   │
│   ├── schemas                 # 请求响应模型
│   │
│   ├── services                # 核心业务逻辑
│   │   ├── file_service.py
│   │   ├── parse_service.py
│   │   ├── index_service.py
│   │   ├── qa_service.py
│   │   └── test_service.py
│   │
│   └── utils                   # 工具函数
│
├── data
│   └── indexes                 # 代码索引文件
│
├── .env                        # 环境变量
├── requirements.txt
└── README.md
```


---

# 环境配置

## 1. 安装依赖

```bash
pip install -r requirements.txt
```


## 2. 配置 API Key

创建 `.env` 文件：

```
SILICONFLOW_API_KEY=your_api_key
```


---

# 启动项目

运行：

```bash
uvicorn app.main:app --reload
```


启动成功后访问：

```
http://127.0.0.1:8000/docs
```

通过 Swagger UI 调试接口。


---

# API 示例


## 测试建议生成接口


请求：

```
POST /test-suggestion/generate
```


参数：

```json
{
    "repo_id": "student",
    "target": "main.cpp"
}
```


返回：

```json
{
    "repo_id": "student",
    "target": "main.cpp",
    "suggestions": [
        "功能分析...",
        "测试重点..."
    ],
    "references": [
        "main.cpp"
    ]
}
```


---

# 项目特点

- 基于代码检索和 LLM 的智能代码分析
- 支持针对具体代码文件生成测试建议
- 后端采用模块化设计，接口和业务逻辑分离
- 支持后续扩展向量检索和自动测试代码生成


---

# 后续优化

- 引入 Embedding 和向量数据库优化代码检索
- 支持更多编程语言解析
- 自动生成 Pytest / JUnit 测试代码
- 增加前端可视化页面