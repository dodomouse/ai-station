# Harness²

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/harness2](https://github.com/google-research/harness2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 34014 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:20.247908Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:12.505634Z |

## 中文

Harness² 是递归优化智能体运行配置的 Python 框架。命令行工具比较同一任务的多次执行轨迹，改进提示词、工具指引与脚本，同时保持模型权重不变。

智能体提出多种修改，试运行后根据行为差异组合方案，并将采纳的配置和有证据支持的经验留给后续任务。

### 主要功能

并行模式同时探索多组候选方案，串行模式逐轮改进。支持 OpenCode 和 Codex 执行器，以及 JobBench、LAB 和 WorkBuddy-Bench。

### 环境要求

README 推荐 Linux、Python 3.12 和 uv。在仓库根目录依次运行 `uv venv --python 3.12 .venv`、`source .venv/bin/activate` 和 `uv pip install -e '.[render]'`。

### 使用限制

本地演示用预设规则修改脚本，无需模型凭据。模型基准另需 Node.js 20+、Google Cloud CLI、模型配置和基准依赖，调用可能收费。WorkBuddy-Bench 还需要 Docker。

### 开始使用

运行 `harness2-demo --output runs/demo --k 2`，在输出目录对照各次执行的 `trajectory.md` 和 `answer.txt`。第一份 `ledger.csv` 包含 100.25、−20.10 和 5.00，移除只累计正数的过滤条件后，预期合计从 105.25 变为 85.15。

### 收录与来源

[2026-11-02 · Commit 6868817](https://github.com/google-research/harness2/commit/6868817518876de8fd170c6a8354daca273b6191) · JobBench 在执行返回非零退出码时将该情况记入轨迹。

GitHub API 在 2026-12-30T04:01:12.505634Z 记录了 34014 Star，达到 1,000 Star 门槛。X 链接仅记录发现渠道。本次为文档复核，未安装或运行上游项目。

[README.md](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/README.md) · [pyproject.toml](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/pyproject.toml) · [harness2/demo.py](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/demo.py) · [harness2/cli/demo.py](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/cli/demo.py) · [GitHub API](https://api.github.com/repos/google-research/harness2) · [X 发现源 / Discovery 1](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## English

Harness² is a Python framework for recursive agent harness refinement. Its CLI compares execution traces on the same task to refine prompts, tool guidance and scripts while keeping model weights fixed.

An agent proposes edits, probes their effects and combines them based on observed behavior. It retains adopted configurations and evidence from runs to guide later tasks.

### Features

Parallel mode explores several candidates, while sequential mode refines one step at a time. The framework supports OpenCode and Codex executors and the JobBench, LAB and WorkBuddy-Bench suites.

### Requirements

The README recommends Linux, Python 3.12 and uv. From the repository root run `uv venv --python 3.12 .venv`, `source .venv/bin/activate` and `uv pip install -e '.[render]'` in order.

### Limitations

The local demo edits scripts deterministically without model credentials. Model benchmarks require Node.js 20+, the Google Cloud CLI, model configuration and benchmark dependencies. API usage can incur charges. WorkBuddy-Bench also requires Docker.

### Getting started

Run `harness2-demo --output runs/demo --k 2` and compare each execution’s `trajectory.md` and `answer.txt`. The first `ledger.csv` contains 100.25, −20.10 and 5.00. Removing the positive-only filter should change the total from 105.25 to 85.15.

### Review and sources

[2026-11-02 · Commit 6868817](https://github.com/google-research/harness2/commit/6868817518876de8fd170c6a8354daca273b6191) · JobBench now records nonzero rollout exits in the trajectory.

The GitHub API snapshot at 2026-12-30T04:01:12.505634Z recorded 34014 stars, meeting the 1,000-star threshold. X links record discovery only. This is a documentation review; the upstream software was not installed or run.

[README.md](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/README.md) · [pyproject.toml](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/pyproject.toml) · [harness2/demo.py](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/demo.py) · [harness2/cli/demo.py](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/cli/demo.py) · [GitHub API](https://api.github.com/repos/google-research/harness2) · [X 发现源 / Discovery 1](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:20.247908Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "harness2",
    "name": "Harness²",
    "repository": "google-research/harness2",
    "repo_node_id": "R_kgDOU-uhKw",
    "category": "ai",
    "summary": {
      "zh-CN": "Harness² 是递归优化智能体运行配置的 Python 框架。命令行工具比较同一任务的多次执行轨迹，改进提示词、工具指引与脚本，同时保持模型权重不变。",
      "en": "Harness² is a Python framework for recursive agent harness refinement. Its CLI compares execution traces on the same task to refine prompts, tool guidance and scripts while keeping model weights fixed."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:20.247908Z",
        "en": "2026-12-30T04:01:20.247908Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体提出多种修改，试运行后根据行为差异组合方案，并将采纳的配置和有证据支持的经验留给后续任务。",
        "en": "An agent proposes edits, probes their effects and combines them based on observed behavior. It retains adopted configurations and evidence from runs to guide later tasks."
      },
      "source_url": "https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-research/harness2/commit/6868817518876de8fd170c6a8354daca273b6191",
        "occurred_at": "2026-11-02T02:17:27Z",
        "reviewed_at": "2026-12-30T04:01:20.247908Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "JobBench 在执行返回非零退出码时将该情况记入轨迹。",
          "en": "JobBench now records nonzero rollout exits in the trajectory."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/README.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/pyproject.toml"
      },
      {
        "title": "harness2/demo.py",
        "url": "https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/demo.py"
      },
      {
        "title": "harness2/cli/demo.py",
        "url": "https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/cli/demo.py"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/google-research/harness2"
      },
      {
        "title": "X 发现源 / Discovery 1",
        "url": "https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "recursive-agent-harness-refinement",
        "contrastive-execution-probes",
        "cross-task-experience-reuse",
        "parallel-and-sequential-benchmarking"
      ],
      "inputs": [
        "natural-language-prompt",
        "markdown",
        "source-code",
        "sql-tabular-data"
      ],
      "outputs": [
        "source-code",
        "text",
        "markdown"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "harness2-demo --output runs/demo --k 2",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "google-research/harness2",
    "repo_node_id": "R_kgDOU-uhKw",
    "stargazers_count": 34014,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:12.505634Z",
    "source_url": "https://api.github.com/repos/google-research/harness2"
  }
}
```

</details>
