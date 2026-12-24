# 大模型应用 / Agent 开发学习仓库

面向准备面试、并希望入职后能独立交付的学习者。默认按每天 2 到 3 小时、12 周安排。目标岗位是北京商业航天的大模型及 Agent 开发。

## 假设

- 目标城市：北京。
- 公司类型：商业航天公司，以及技能要求接近的北京航天软件、测运控和遥感应用团队。
- 模型 API：你没有指定服务商。默认按 OpenAI 兼容的 Chat Completions，也兼容内网里常见的同类网关。默认 `OPENAI_BASE_URL=https://api.openai.com/v1`，默认模型名 `gpt-4.1-mini`。这个模型名是占位，未验证你的账号是否可用。商业航天场景里更常见的是内网部署的国产开源模型，有环境后再改这两个变量。
- 没有 `OPENAI_API_KEY` 时，全部示例和测试走 mock。
- 你已有 Python、软件设计和需求文档经验，因此工程基础不再单独占一周，但项目里仍要求测试、接口和权限。
- 项目使用虚构的地面测试和遥测规程，不包含真实型号数据，也不实现真实指令发送。

## 环境搭建

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export PYTHONPATH=.
export LLM_FORCE_MOCK=1
pytest -q
python scripts/check_learner_stubs.py
python projects/01-rag-qa/eval/run_eval.py
python projects/02-tool-agent/eval/run_eval.py
python projects/03-deployable-agent/eval/run_eval.py
```

直接运行示例时也要先 `export PYTHONPATH=.`，否则找不到 `llmkit`。

有真实密钥时：

```bash
export OPENAI_API_KEY=你的密钥
export OPENAI_BASE_URL=你的兼容接口
export LLM_MODEL=你的模型名
unset LLM_FORCE_MOCK
```

不要把密钥写进代码或提交到 Git。

## 学习顺序

1. 读 [ROADMAP.md](ROADMAP.md)
2. 按周学习 `modules/`：先读 `notes.md`，再跑 `examples/`，再做 `exercises/`，最后看 `solutions/` 和测验
3. 第 5、8、11 周分别做三个 `projects/`
4. 第 12 周用 `interview/` 做模拟面试

`exercises/` 和 `projects/*/starter/` 在你完成前，测试应当失败。`solutions/` 和 `reference/` 是参考实现。

## 目录

- `modules/`：九个主题
- `projects/`：三个项目
- `interview/`：题库和模拟面试
- `research/`：JD 与文档来源
- `PROGRESS.md`：生成进度
