# 资源清单

先读官方文档和原始文章，再看二手教程。每个模块读 1 到 2 份就动手，不要把收藏资料当成学习进度。

链接会过期。如果打不开，用文档标题搜索当前官方页面。

## 模块 02 大模型基础

- 你所选用的模型供应商 API 文档：认证、聊天或 Responses 接口、流式输出、错误码、用量统计
- 任意一份 tokenizer 说明，用来亲手看一句话如何被切成 token

## 模块 03 提示词与结构化输出

- 供应商文档中的 prompt engineering 指南
- 供应商文档中的 structured outputs / JSON schema 指南
- [Pydantic 文档](https://docs.pydantic.dev/)：用来校验模型输出

## 模块 04 检索增强 RAG

- 供应商或开源社区的 embeddings 文档
- 你选用的向量库入门文档，先会插入、检索、过滤即可
- 原始论文可后读：Lewis 等，Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

## 模块 05 工具调用与 Agent

- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic: Writing effective tools for AI agents](https://www.anthropic.com/research/writing-tools-for-agents)
- [Claude tool use 文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OpenAI Agents SDK](https://developers.openai.com/api/docs/guides/agents/sdk)：在手写循环之后再看
- [MCP 规范](https://modelcontextprotocol.io/specification/2026-07-28)：先理解 tools、resources、prompts 三个概念
- 原始论文可后读：Yao 等，ReAct: Synergizing Reasoning and Acting in Language Models

## 模块 06 评测、安全与可观测

- 供应商文档中的 evaluation 指南
- OWASP Top 10 for LLM Applications，重点看提示注入和过度授权
- 你所用 SDK 的 tracing 文档，例如 Agents SDK 的 tracing

## 模块 07 生产化

- 供应商文档中的 rate limit、错误处理和 prompt caching
- 你准备部署时所用的服务框架文档，例如 FastAPI

## 阅读时要记下来的问题

- 这份材料解决的是调用、检索、工具、评测还是上线问题？
- 它的建议依赖哪一家模型或哪一个框架？
- 我能否用一个小实验验证其中一条建议？
