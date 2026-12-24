# 自查报告

日期：2026-12-24（Asia/Shanghai）

## 完成了什么

- 调研了 15 条近 3 个月公开 JD，以及 OpenAI、Claude、LangGraph、MCP、FastAPI、vLLM、OWASP 文档。来源见 `research/`。
- 按北京商业航天目标补查了公开岗位。近 3 个月能核对日期的商业航天 LLM / Agent 岗位少于 15 条，已单独记录在 `research/beijing-commercial-space-jds.md`。
- 生成了 README、ROADMAP、9 个模块、3 个项目、面试题库和模拟面试规则。
- 无 API key 时，示例、参考实现和测试走 mock。
- `pytest -q`：27 passed。
- `python scripts/check_learner_stubs.py`：9 个 exercises 和 3 个 starter 在未完成时测试失败。
- 三个项目的评测脚本已实际运行，结果写在各自的 `eval/last_run.json`。

本次 mock 评测结果：

| 项目 | 结果 |
| --- | --- |
| RAG 规程问答 | 3 题，检索命中 2/2，拒答正确 1/1 |
| 工具 Agent | 3 题，通过 3/3 |
| 可部署 Agent | 2 题，通过 2/2 |

这些数字只代表当前教学数据和 mock 模型，不代表真实模型效果。

## 没做或没验证

- 没有真实 `OPENAI_API_KEY`，未调用线上模型。默认模型名 `gpt-4.1-mini` 未验证账号可用性。
- 没有 GPU，未安装或运行 vLLM，因此没有吞吐、延迟类推理指标。
- 未构建 Docker 镜像。Dockerfile 已写，但本环境没有实际 `docker build`。
- 项目 3 的 HTTP 循环目前内联执行搜索和删除，MCP 服务端用内存客户端单独测过，还没有把 HTTP 请求真正转到 MCP 传输。
- RAG 教学向量是哈希向量，不是生产 embedding。
- JD 统计是对公开描述的人工归类，不是全网抽样。商业航天专项样本只有 4 条可核对日期的岗位。
- 项目数据是虚构规程，没有使用真实卫星型号、遥测或客户现场数据。
- 讲义按“30 分钟内读完”写成短讲义，不是完整教材。

## 建议你接着做

1. 从模块 01 开始，先自己做 exercises，再看 solutions。
2. 有密钥后再用真实模型重跑三个项目评测，并替换简历里的数字。
3. 把项目 3 的 HTTP 工具调用改成真正走 MCP。
