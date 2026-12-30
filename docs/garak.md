# garak

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/garak](https://github.com/NVIDIA/garak)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 12595 |
| 评估时间 / Evaluated at | 2026-12-23T04:00:14.990608Z |

## 中文

garak 是 LLM 漏洞扫描器与生成式 AI 红队评估工具，用于检查 LLM 支撑的应用是否可能以非预期方式失效。它提供 190 余个探针，覆盖幻觉、数据泄露、提示注入、错误信息、有害内容生成、越狱等弱点，可测试从裸模型到带护栏与工具的完整应用，并结合静态、动态与自适应探针。

它通过插件化组件帮助 AI 安全与评估流程自动构造失败用例、判定响应并记录命中证据。

### 主要功能

- 插件体系：generators 连接被测系统，probes 发送诱发失效的提示，detectors 检查响应，buffs 在发送前对提示做编码、改写或翻译，harnesses 组织探测与检测，evaluators 汇总评分。
- 支持本地模型（Hugging Face、Ollama、经 llama.cpp 的 gguf）、模型 API（OpenAI 及兼容 API、Anthropic、Azure OpenAI、AWS Bedrock、Cohere、Groq、Mistral、NVIDIA NIM、IBM watsonx、Replicate）、框架（LiteLLM、LangChain、NeMo Guardrails、Rasa、llm）以及 REST/WebSocket 端点、LangChain Serve 与 Python 函数。
- 可按模块或标签运行探针（如 `--spec probes.promptinject`、`--spec tag:owasp:llm01`），并用 `--taxonomy` 归类结果；`--list_probes`、`--list_detectors`、`--list_buffs` 列出插件。
- 生成 `garak.log`、结构化 JSONL 运行报告与命中日志，并提供 `garak/analyze/analyze_log.py` 分析结果。

### 环境要求

- 基础必需：Linux、macOS 或 Windows 上通过 `python -m pip install -U garak` 安装命令行工具；从源码安装时建议使用 Python 3.11–3.14 的独立 Conda 环境并执行 `python -m pip install -e .`。
- 按所选目标配置的凭据或运行时：例如 OpenAI 目标需要 `OPENAI_API_KEY`，NVIDIA NIM 需要 `NIM_API_KEY`，AWS Bedrock 需要 `BEDROCK_API_KEY`；Ollama 目标需 Ollama 运行在默认端口；gguf 目标需设置 `GGML_MAIN_PATH` 指向 llama.cpp 可执行文件。无需配置所有提供方的密钥；部分生成器会在需要时提示所需环境变量。
- 无模型测试可用 `--target_type test.Blank` 或 `test.Repeat`。

### 使用限制

- 更大的模型文件与语料不随仓库分发，需由客户端从 Hugging Face Hub 等位置自行获取并本地加载。
- 默认会运行所有启用的探针；结果以失败率与检测器判定呈现，需结合报告与日志人工解读。
- 部分探针使用 `--spec` 指定模块或单个插件；扫描行为依赖所选生成器、模型与目标端点。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 执行 `python -m pip install -U garak`（或按[官方 README](https://github.com/NVIDIA/garak/blob/main/README.md) 从源码安装），再用 `garak --list_probes` 查看可用探针。
2. 为所选目标配置必要凭据或本地服务，指定 `--target_type` 与可选 `--target_name` 运行扫描，例如设置 `OPENAI_API_KEY` 后执行 `python3 -m garak --target_type openai --target_name gpt-5-nano --spec probes.encoding`。
3. 本地 Hugging Face 模型可用 `python3 -m garak --target_type huggingface --target_name gpt2 --spec probes.dan.Dan_11_0`；运行结束后查看终端报告、`garak.log` 与 JSONL 报告，详细用法见 [User guide](https://reference.garak.ai/)。

### 收录与来源

Star 快照 12595（2026-12-23T04:00:14.990608Z），满足总量 ≥1,000 条件；近期活动：[2026-12-22 · commit](https://github.com/NVIDIA/garak/commit/c4f36935c6420af192cd3668bb9b785e8284653d)（CLI 支持 `--list_detectors`、`--list_buffs` 的 markdown 表格输出 #2722）。许可不作为准入条件。

- [Official README](https://github.com/NVIDIA/garak/blob/main/README.md)
- [User guide](https://reference.garak.ai/)
- [FAQ](https://github.com/NVIDIA/garak/blob/main/FAQ.md)

## English

garak is an LLM vulnerability scanner and generative AI red-teaming kit that checks whether an LLM-backed application can be made to fail in undesired ways. It offers 190+ probes covering hallucination, data leakage, prompt injection, misinformation, toxic generation, jailbreaks, and more, working from a bare model to a full application with guardrails and tools using static, dynamic, and adaptive probes.

Its plugin components help AI security workflows construct failure cases, judge responses, and record hit evidence automatically.

### Features

- Plugin architecture: generators connect to the target, probes send failure-inducing prompts, detectors check responses, buffs transform prompts by encoding, paraphrasing, or translation, harnesses run probes with detectors, and evaluators score results.
- Supports local models (Hugging Face, Ollama, gguf via llama.cpp), model APIs (OpenAI and OpenAI-compatible, Anthropic, Azure OpenAI, AWS Bedrock, Cohere, Groq, Mistral, NVIDIA NIM, IBM watsonx, Replicate), frameworks (LiteLLM, LangChain, NeMo Guardrails, Rasa, llm), and REST/WebSocket endpoints, LangChain Serve, and Python functions.
- Probes can be selected by module or tag (for example `--spec probes.promptinject` or `--spec tag:owasp:llm01`) and grouped with `--taxonomy`; `--list_probes`, `--list_detectors`, and `--list_buffs` list plugins.
- Produces `garak.log`, a structured JSONL run report, and a hit log, with `garak/analyze/analyze_log.py` for analysis.

### Requirements

- Base requirement: install the CLI on Linux, macOS, or Windows with `python -m pip install -U garak`; for source installs, use an isolated Conda environment with Python 3.11–3.14 and `python -m pip install -e .`.
- Credentials or runtime components depend on the chosen target: for example `OPENAI_API_KEY` for OpenAI, `NIM_API_KEY` for NVIDIA NIM, `BEDROCK_API_KEY` for AWS Bedrock; Ollama targets need Ollama running on its default port; gguf targets need `GGML_MAIN_PATH` pointing to the llama.cpp executable. You do not need keys for every provider; generators report the environment variables they require.
- Model-free testing is available via `--target_type test.Blank` or `test.Repeat`.

### Limitations

- Larger model files and corpora are kept out of the repository and must be fetched and loaded locally by clients, for example from Hugging Face Hub.
- All active probes run by default; results are failure rates and detector judgments that need interpretation alongside reports and logs.
- Some probes require explicit `--spec` module or plugin selection, and scanning behavior depends on the chosen generator, model, and target endpoint.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Run `python -m pip install -U garak` (or install from source per the [Official README](https://github.com/NVIDIA/garak/blob/main/README.md)), then list probes with `garak --list_probes`.
2. Configure only the credentials or local service your chosen target needs, set `--target_type` and optionally `--target_name`, and run a scan, for example with `OPENAI_API_KEY` set: `python3 -m garak --target_type openai --target_name gpt-5-nano --spec probes.encoding`.
3. For a local Hugging Face model, use `python3 -m garak --target_type huggingface --target_name gpt2 --spec probes.dan.Dan_11_0`; inspect the terminal summary, `garak.log`, and JSONL report. See the [User guide](https://reference.garak.ai/) for details.

### Review and sources

Star snapshot 12595 at 2026-12-23T04:00:14.990608Z, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-22 · commit](https://github.com/NVIDIA/garak/commit/c4f36935c6420af192cd3668bb9b785e8284653d), adding `-v` markdown table output for `--list_detectors` and `--list_buffs` (#2722). Licensing is not an admission criterion.

- [Official README](https://github.com/NVIDIA/garak/blob/main/README.md)
- [User guide](https://reference.garak.ai/)
- [FAQ](https://github.com/NVIDIA/garak/blob/main/FAQ.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/NVIDIA/garak/commit/c4f36935c6420af192cd3668bb9b785e8284653d) (2026-12-22T20:45:14Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T04:00:14.990608Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "garak",
    "name": "garak",
    "repository": "NVIDIA/garak",
    "repo_node_id": "R_kgDOJhfZ-g",
    "category": "development",
    "summary": {
      "zh-CN": "NVIDIA 开源的 LLM 漏洞扫描与红队评估 CLI，内置 190 余个探针与插件化检测器，覆盖提示注入、越狱与幻觉测试并输出 JSONL 报告。",
      "en": "Python CLI and LLM red-teaming scanner with 190+ probes, buffs, and detectors to test prompt injection, jailbreaks, leakage, and hallucinations with JSONL reports."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T04:00:14.990608Z",
        "en": "2026-12-23T04:00:14.990608Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "LLM 漏洞扫描与红队评估工具，通过 190 余个探针及插件化生成器、检测器检查模型与 LLM 应用的失效风险。",
        "en": "LLM vulnerability scanner and red-teaming kit with 190+ probes and pluggable generators, detectors, and buffs for assessing models and LLM-backed applications."
      },
      "source_url": "https://github.com/NVIDIA/garak/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/garak/commit/c4f36935c6420af192cd3668bb9b785e8284653d",
        "occurred_at": "2026-12-22T20:45:14Z",
        "reviewed_at": "2026-12-23T04:00:14.990608Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/NVIDIA/garak/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "llm-vulnerability-scanning",
        "automated-red-teaming",
        "prompt-injection-probing",
        "jailbreak-hallucination-detection",
        "structured-jsonl-audit-reporting"
      ],
      "inputs": [
        "text",
        "json-yaml",
        "model-weights"
      ],
      "outputs": [
        "json-yaml",
        "markdown",
        "text"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "garak --list_probes",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/garak",
    "repo_node_id": "R_kgDOJhfZ-g",
    "stargazers_count": 12595,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T04:00:14.990608Z",
    "source_url": "https://api.github.com/repos/NVIDIA/garak"
  }
}
```

</details>
