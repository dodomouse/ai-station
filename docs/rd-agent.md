# RD-Agent

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/RD-Agent](https://github.com/microsoft/RD-Agent)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 16011 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

自动提出量化研究假设，运行因子实验并比较结果。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/RD-Agent/blob/484776c211e4fbbeef03e0ec00d6bbee7362a4f4/README.md)了解命令行、Web界面。
- **输入与输出**　自然语言指令 → 表格数据

### 环境要求

示例使用 Python 3.10 + Docker + LLM。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`rdagent fin_quant`](https://github.com/microsoft/RD-Agent/blob/484776c211e4fbbeef03e0ec00d6bbee7362a4f4/README.md#L273) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/RD-Agent) 在 2026-12-30T14:29:26Z 记录了 16011 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T17:55:12Z · issue](https://github.com/microsoft/RD-Agent/issues/1636)。

本次为文档复核，未安装或运行上游项目。

## English

Generate quantitative research hypotheses and compare factor experiments.

### Features

- [Upstream reference](https://github.com/microsoft/RD-Agent/blob/484776c211e4fbbeef03e0ec00d6bbee7362a4f4/README.md) · CLI, web UI
- **Inputs and outputs**　prompts → tables

### Requirements

The example uses Python 3.10 + Docker + LLM.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`rdagent fin_quant`](https://github.com/microsoft/RD-Agent/blob/484776c211e4fbbeef03e0ec00d6bbee7362a4f4/README.md#L273) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/RD-Agent) recorded 16011 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-29T17:55:12Z](https://github.com/microsoft/RD-Agent/issues/1636).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rd-agent",
    "name": "RD-Agent",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/RD-Agent",
    "repo_node_id": "R_kgDOLpEaJQ",
    "category": "ai",
    "summary": {
      "zh-CN": "自动提出量化研究假设，运行因子实验并比较结果。",
      "en": "Generate quantitative research hypotheses and compare factor experiments."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "自动提出量化研究假设，运行因子实验并比较结果。上游示例或接入说明见 rdagent fin_quant。",
        "en": "Generate quantitative research hypotheses and compare factor experiments. See rdagent fin_quant in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/RD-Agent/blob/484776c211e4fbbeef03e0ec00d6bbee7362a4f4/README.md#L273"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/microsoft/RD-Agent/issues/1636",
        "occurred_at": "2026-12-29T17:55:12Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/RD-Agent/blob/484776c211e4fbbeef03e0ec00d6bbee7362a4f4/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/RD-Agent/blob/484776c211e4fbbeef03e0ec00d6bbee7362a4f4/README.md#L273"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/RD-Agent"
      }
    ],
    "ai_profile": {
      "subdomain": "finance-quant-research",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "generate-quantitative-research-hypotheses-compare-factor-experiments",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "rdagent fin_quant"
    }
  },
  "snapshot": {
    "full_name": "microsoft/RD-Agent",
    "repo_node_id": "R_kgDOLpEaJQ",
    "stargazers_count": 16011,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/RD-Agent"
  }
}
```

</details>
