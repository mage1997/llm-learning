# 框架、MCP 与 Skills

阅读时间：约 30 分钟。

## 类比

LangGraph 像工作流引擎：节点是步骤，边是跳转，状态是这次任务的共享数据。它不替你决定业务规则，只负责把循环、分支、暂停和恢复跑起来。

MCP 像给模型应用用的 USB 协议。工具和数据源按统一方式暴露，Host 不必为每个系统写一套私有适配。它类似 LSP 之于编辑器。

Skills 是可复用的操作说明：告诉 Agent 在某类任务里按什么步骤做。它更像 runbook，不是新的模型。

## 本仓库核实的版本

查阅日期：2026-12-24

- langgraph 1.3.6，发布于 2026-12-22。文档：https://docs.langchain.com/oss/python/langgraph/overview
- 最小图 API：`StateGraph`、`START`、`END`、`compile()`、`invoke()`
- MCP Python SDK 2.4.1，发布于 2026-12-23。文档：https://py.sdk.modelcontextprotocol.io/
- 服务端：`from mcp.server import MCPServer`，`@mcp.tool()`
- 客户端：`from mcp import Client`，可用 `async with Client(mcp)` 做内存测试
- 协议说明：https://modelcontextprotocol.io/specification/2026-07-28

LangGraph 快速入门仍展示 `langchain.tools` 和具体模型。本仓库示例不调用真实模型，只用 mock 节点，保证无密钥可测。

## 什么时候用框架

- 已经手写过 loop
- 需要持久化、人工确认、复杂分支
- 团队要共享同一套编排方式

如果只是一次工具调用，手写循环更清楚。

## MCP 的三个基本能力

- Tools：模型可调用的函数
- Resources：可读取的数据
- Prompts：可复用的提示模板

安全上，工具等于任意代码执行入口。描述不可全信，调用前要授权。

## 练习

用 LangGraph 搭一个两节点图：先规范化问题，再给出 mock 回答。
