# mattergen

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/mattergen](https://github.com/microsoft/mattergen)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1881 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

按目标材料性质生成无机晶体候选结构，供后续计算筛选。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/mattergen/blob/2a562b60d1f9d09ca23bad17fc91d8cc062fecec/README.md)了解Python接口。
- **输入与输出**　模型权重 → 三维场景

### 环境要求

示例使用 Linux + PyTorch + MatterGen。

### 使用限制

模型输出是候选结构，需要另做稳定性与性质验证。

### 开始使用

1. 参照 [`mattergen-generate`](https://github.com/microsoft/mattergen/blob/2a562b60d1f9d09ca23bad17fc91d8cc062fecec/README.md#L104) 核对所需文件和配置。
2. 生成小批候选结构，核对元素组成和结构文件后再安排验证。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/mattergen) 在 2026-12-30T14:30:51Z 记录了 1881 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-16T13:18:00Z · commit](https://github.com/microsoft/mattergen/commit/2a562b60d1f9d09ca23bad17fc91d8cc062fecec)。

本次为文档复核，未安装或运行上游项目。

## English

Generate inorganic crystal structures conditioned on target properties for computational screening.

### Features

- [Upstream reference](https://github.com/microsoft/mattergen/blob/2a562b60d1f9d09ca23bad17fc91d8cc062fecec/README.md) · Python SDK
- **Inputs and outputs**　weights → 3D scenes

### Requirements

The example uses Linux + PyTorch + MatterGen.

### Limitations

Generated candidates require separate checks for stability and material properties.

### Getting started

1. Open the upstream instructions at [`mattergen-generate`](https://github.com/microsoft/mattergen/blob/2a562b60d1f9d09ca23bad17fc91d8cc062fecec/README.md#L104) and check the settings for that revision.
2. Generate a small batch and inspect composition and structure files before validation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/mattergen) recorded 1881 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-16T13:18:00Z](https://github.com/microsoft/mattergen/commit/2a562b60d1f9d09ca23bad17fc91d8cc062fecec).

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
    "id": "mattergen",
    "name": "mattergen",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/mattergen",
    "repo_node_id": "R_kgDONVhwow",
    "category": "ai",
    "summary": {
      "zh-CN": "按目标材料性质生成无机晶体候选结构，供后续计算筛选。",
      "en": "Generate inorganic crystal structures conditioned on target properties for computational screening."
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
        "zh-CN": "按目标材料性质生成无机晶体候选结构，供后续计算筛选。上游示例或接入说明见 mattergen-generate。",
        "en": "Generate inorganic crystal structures conditioned on target properties for computational screening. See mattergen-generate in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/mattergen/blob/2a562b60d1f9d09ca23bad17fc91d8cc062fecec/README.md#L104"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/mattergen/commit/2a562b60d1f9d09ca23bad17fc91d8cc062fecec",
        "occurred_at": "2026-12-16T13:18:00Z",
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
        "url": "https://github.com/microsoft/mattergen/blob/2a562b60d1f9d09ca23bad17fc91d8cc062fecec/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/mattergen/blob/2a562b60d1f9d09ca23bad17fc91d8cc062fecec/README.md#L104"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/mattergen"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "generate-inorganic-crystal-structures-conditioned-target-properties-computa",
        "predictive-modeling"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/mattergen",
    "repo_node_id": "R_kgDONVhwow",
    "stargazers_count": 1881,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/mattergen"
  }
}
```

</details>
