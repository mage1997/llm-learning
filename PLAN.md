# 12 周学习计划

目标岗位：北京商业航天的大模型及 Agent 开发。  
节奏：每天 2 到 3 小时，共 12 周。  
项目已经生成，学习时直接阅读和运行，不需要先自己从空白实现。

## 怎么用这份计划

每天按下面三步进行：

1. 读当天指定的讲义或项目文档。
2. 运行当天指定的示例或项目。
3. 用自己的话记下：这个模块解决什么问题，失败时先看哪里。

测验和面试题用来检查自己能不能讲清楚。参考答案已经写好。

## 第 1 周：大模型基础

目标：能向同事解释模型调用、token、上下文窗口和注意力在做什么。

- 第 1 天：读 `modules/01-llm-basics/notes.md`
- 第 2 天：运行 `modules/01-llm-basics/examples/token_demo.py`
- 第 3 天：读 `modules/01-llm-basics/solutions/task.py`，对照注意力实现
- 第 4 天：做 `modules/01-llm-basics/quiz.md`，再看 `answers.md`
- 第 5 天：整理一页笔记，写清幻觉、截断和温度

## 第 2 周：API、提示词和结构化输出

目标：能稳定调用模型，并让输出能被程序继续处理。

- 读 `modules/02-api-prompt-context/notes.md`
- 运行 `modules/02-api-prompt-context/examples/demo.py`
- 阅读 `solutions/task.py` 的 JSON 提取
- 完成测验

## 第 3 周：工具调用

目标：能讲清模型只提出调用，程序负责执行。

- 读 `modules/03-tool-calling/notes.md`
- 运行示例，看一次工具往返
- 阅读参考实现里的最大调用次数和参数校验
- 完成测验

## 第 4 周：RAG

目标：能区分检索失败和生成失败。

- 读 `modules/04-rag/notes.md`
- 运行混合检索示例
- 阅读参考实现
- 完成测验

## 第 5 周：项目 1，规程问答

目标：读懂并运行带评测的规程知识库。

- 读 `projects/01-rag-qa/需求文档.md` 和 `架构设计.md`
- 读 `projects/01-rag-qa/reference/rag.py`
- 运行 `python projects/01-rag-qa/run_demo.py`
- 看 `projects/01-rag-qa/eval/last_run.json`
- 按 `resume.md` 练习 5 分钟讲稿

## 第 6 周：Agent 循环

目标：能手写带停止条件的循环，并判断何时不该用 Agent。

- 读 `modules/05-agent/notes.md`
- 运行示例
- 阅读参考实现
- 完成测验

## 第 7 周：框架、MCP、Skills

目标：知道 LangGraph 和 MCP 分别解决什么问题。

- 读 `modules/06-frameworks-mcp-skills/notes.md`
- 运行 LangGraph 示例
- 阅读参考实现
- 完成测验

## 第 8 周：项目 2，值班工具 Agent

目标：读懂并运行不依赖框架的工具 Agent。

- 读项目 2 的需求和架构
- 读 `projects/02-tool-agent/reference/agent.py`
- 运行 `python projects/02-tool-agent/run_demo.py`
- 看轨迹和评测结果
- 练习讲稿

## 第 9 周：评测、观测和安全

目标：能说明一次错误回答如何追查。

- 读 `modules/07-eval-obs-security/notes.md`
- 运行评分示例
- 完成测验

## 第 10 周：工程落地与推理边界

目标：知道服务化、重试、成本和私有化部署的边界。

- 读模块 08、09 讲义
- 运行 FastAPI 示例和量化示例
- 完成两份测验

## 第 11 周：项目 3，可部署 Agent

目标：读懂鉴权、权限、追踪和部署方式。

- 读项目 3 的需求和架构
- 读 `reference/app.py` 和 `mcp_server.py`
- 运行 `python projects/03-deployable-agent/run_demo.py`
- 看评测结果
- 练习讲稿

## 第 12 周：面试

目标：能用三个项目讲清问题、方案、证据和限制。

- 做 `interview/` 里的题目，先自己答，再看答案
- 按 `interview/system-design.md` 讲两道商业航天场景题
- 按 `interview/mock-interview.md` 做一次模拟面试
- 用三个项目的 `resume.md` 改自己的简历描述

## 每周固定检查

- 这周能不能不用文档讲清核心概念
- 对应示例或项目能不能运行
- 有没有记下一次失败该先看哪里
