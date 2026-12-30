# T-MAC

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/T-MAC](https://github.com/microsoft/T-MAC)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1018 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

通过查找表执行低比特模型计算，在 CPU 或 NPU 上运行语言模型推理。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/T-MAC/blob/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced/README.md)了解命令行、Python接口。
- **输入与输出**　模型权重 → 文本

### 环境要求

示例使用 Python + CMake + TVM。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`import t_mac`](https://github.com/microsoft/T-MAC/blob/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced/README.md#L309) 核对所需文件和配置。
2. 用一个短输入核对输出格式，再换成实际任务。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/T-MAC) 在 2026-12-30T14:30:54Z 记录了 1018 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-04T01:12:00Z · commit](https://github.com/microsoft/T-MAC/commit/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced)。

本次为文档复核，未安装或运行上游项目。

## English

Execute low-bit lookup-table kernels and run language model inference on CPUs or NPUs.

### Features

- [Upstream reference](https://github.com/microsoft/T-MAC/blob/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced/README.md) · CLI, Python SDK
- **Inputs and outputs**　weights → text

### Requirements

The example uses Python + CMake + TVM.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`import t_mac`](https://github.com/microsoft/T-MAC/blob/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced/README.md#L309) and check the settings for that revision.
2. Check the response format on a short input before using real data.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/T-MAC) recorded 1018 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-04T01:12:00Z](https://github.com/microsoft/T-MAC/commit/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "t-mac",
    "name": "T-MAC",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/T-MAC",
    "repo_node_id": "R_kgDOLM3LYQ",
    "category": "ai",
    "summary": {
      "zh-CN": "通过查找表执行低比特模型计算，在 CPU 或 NPU 上运行语言模型推理。",
      "en": "Execute low-bit lookup-table kernels and run language model inference on CPUs or NPUs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过查找表执行低比特模型计算，在 CPU 或 NPU 上运行语言模型推理。上游示例或接入说明见 import t_mac。",
        "en": "Execute low-bit lookup-table kernels and run language model inference on CPUs or NPUs. See import t_mac in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/T-MAC/blob/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced/README.md#L309"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/T-MAC/commit/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced",
        "occurred_at": "2026-12-04T01:12:00Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/T-MAC/blob/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/T-MAC/blob/b7dd3dc51e69f7ebf25d6c1176f8824b2266eced/README.md#L309"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/T-MAC"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "execute-low-bit-lookup-table-kernels-run-language-model-inference-cpus-or-n",
        "language-model-inference"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "import t_mac"
    }
  },
  "snapshot": {
    "full_name": "microsoft/T-MAC",
    "repo_node_id": "R_kgDOLM3LYQ",
    "stargazers_count": 1018,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/T-MAC"
  }
}
```

</details>
