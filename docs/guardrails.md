# Guardrails

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 7899 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

在智能体执行工具前验证参数结构，并按业务规则拦截超额退款请求。

### 环境要求

示例环境为 Python 3.11–3.13, nemoguardrails[cel]。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/Guardrails/blob/2d427deaf1c4edb832fc853f61556d0ab761d2e3/README.md)。

### 使用限制

需将示例保存为脚本并安装 CEL 扩展，判定只覆盖配置中的规则。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/Guardrails/blob/2d427deaf1c4edb832fc853f61556d0ab761d2e3/README.md#L176)，按示例准备输入和参数。入口为 `python check_refund.py`。
2. 分别测试限额以下和超额的样本，核对放行与拦截结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/Guardrails)于 2026-12-30T14:29:20Z 记录 7899 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA-NeMo/Guardrails/commit/2d427deaf1c4edb832fc853f61556d0ab761d2e3)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Validate tool arguments before execution and block refund requests above a configured limit.

### Requirements

The example uses Python 3.11–3.13, nemoguardrails[cel]. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/Guardrails/blob/2d427deaf1c4edb832fc853f61556d0ab761d2e3/README.md) for setup details.

### Limitations

Save the example as a script and install the CEL extra. Checks cover only configured rules.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/Guardrails/blob/2d427deaf1c4edb832fc853f61556d0ab761d2e3/README.md#L176) to prepare the inputs and arguments for `python check_refund.py`.
2. Test below-limit and over-limit inputs and check allow and block decisions.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/Guardrails) snapshot at 2026-12-30T14:29:20Z recorded 7899 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA-NeMo/Guardrails/commit/2d427deaf1c4edb832fc853f61556d0ab761d2e3) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "guardrails",
    "name": "Guardrails",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/Guardrails",
    "repo_node_id": "R_kgDOJYVSdg",
    "category": "ai",
    "summary": {
      "zh-CN": "在智能体执行工具前验证参数结构，并按业务规则拦截超额退款请求。",
      "en": "Validate tool arguments before execution and block refund requests above a configured limit."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:50Z",
        "en": "2026-12-30T14:46:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在智能体执行工具前验证参数结构，并按业务规则拦截超额退款请求。",
        "en": "Validate tool arguments before execution and block refund requests above a configured limit."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/Guardrails/blob/2d427deaf1c4edb832fc853f61556d0ab761d2e3/README.md#L176"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/Guardrails/commit/2d427deaf1c4edb832fc853f61556d0ab761d2e3",
        "occurred_at": "2026-12-30T08:22:31Z",
        "reviewed_at": "2026-12-30T14:46:50Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/NVIDIA-NeMo/Guardrails/blob/2d427deaf1c4edb832fc853f61556d0ab761d2e3/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/Guardrails/blob/2d427deaf1c4edb832fc853f61556d0ab761d2e3/README.md#L176"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/Guardrails"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "tool-argument-validation",
        "llm-guardrails"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "python check_refund.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/Guardrails",
    "stargazers_count": 7899,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/Guardrails",
    "repo_node_id": "R_kgDOJYVSdg",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
