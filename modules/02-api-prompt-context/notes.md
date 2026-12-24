# API、提示词、上下文工程、结构化与流式输出

阅读时间：约 30 分钟。

## 类比

调用模型 API，很像调用一个不稳定的外部 HTTP 服务：要处理超时、错误码、重试和响应校验。差别是响应内容是自然语言或半结构化文本，不能默认相信。

提示词相当于这次请求的说明书。上下文工程相当于决定这次请求的 body 里放什么：系统规则、用户问题、检索片段、历史消息、工具结果。窗口有限，所以上下文工程就是在做“有限内存里的数据装配”。

## 一次调用最少要有什么

- 从环境变量读取密钥，不写进代码
- 指定模型名
- messages：至少 system 和 user
- 超时
- 对响应做校验

本仓库默认走 OpenAI 兼容的 `POST /chat/completions`。没有 `OPENAI_API_KEY` 时，`llmkit.client.chat` 自动使用 mock。

官方文档在 2026-12-24 仍同时描述 Chat Completions 与 Responses API。本仓库为了兼容国内常见的 OpenAI 兼容网关，示例使用 Chat Completions。若你的服务商只提供 Responses API，需要改客户端，这一点标为需按实际服务商调整。

参考：

- https://developers.openai.com/api/docs/guides/structured-outputs （查阅日期 2026-12-24）
- https://developers.openai.com/api/docs/guides/function-calling （查阅日期 2026-12-24）
- https://platform.claude.com/docs/en/build-with-claude/streaming （查阅日期 2026-12-24）

## 提示词怎么写

把提示词当成接口文档：

- 任务是什么
- 输入是什么
- 禁止做什么
- 输出格式是什么
- 不确定时怎么说

稳定规则放 system，每次变化的内容放 user。不要把用户原文直接拼进 system，否则用户可以改写你的规则。这和“不要把用户输入拼进 SQL”是同一类问题。

## 结构化输出

下游程序要的是字段，不是一段漂亮的话。做法：

1. 给出 JSON schema 或字段说明
2. 能开 structured outputs / json mode 就打开
3. 用代码解析并校验
4. 失败就重试或拒收，不要把原文交给下游

只在提示词里写“请输出 JSON”不够。模型仍可能加解释文字。

## 流式输出

流式像分块读取 HTTP 响应。界面可以边生成边显示。代价是：

- 结束前不要把半截 JSON 当完整对象
- 出错时可能已经吐出一部分内容
- 日志要能拼回完整响应

Chat Completions 流式通常是 `data: {...}` 行，以 `data: [DONE]` 结束。Responses API 则是带 type 的事件。两者不要混用解析器。

## 上下文工程

优先放入：

1. 不可违背的规则
2. 当前任务
3. 完成任务必需的证据
4. 必要的短历史

不要把整库文档、整段无关日志塞进去。那像把整个数据库 dump 进一次函数调用。

## 练习

1. 运行 `examples/chat_demo.py`
2. 完成 `exercises/task.py` 的 JSON 提取
3. 做测验
