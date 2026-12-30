# alphafold3

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/alphafold3](https://github.com/google-deepmind/alphafold3)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 8932 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

根据结构化输入预测分子复合物的三维结构，查看模型置信度。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/alphafold3/blob/d620e0a7b89320a23c5a80937e549748982efde3/README.md)了解Python接口。
- **输入与输出**　JSON/YAML → 三维场景

### 环境要求

示例使用 Linux + Docker + NVIDIA GPU。

### 使用限制

推理需要 GPU 和单独获准的模型参数，权重受上游使用条款约束。

### 开始使用

1. 参照 [`fold_input.json`](https://github.com/google-deepmind/alphafold3/blob/d620e0a7b89320a23c5a80937e549748982efde3/README.md#L56) 核对所需文件和配置。
2. 从一个样例批次开始，检查结果的形状、单位和取值范围。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/alphafold3) 在 2026-12-30T14:29:23Z 记录了 8932 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T21:10:04Z · commit](https://github.com/google-deepmind/alphafold3/commit/d620e0a7b89320a23c5a80937e549748982efde3)。

本次为文档复核，未安装或运行上游项目。

## English

Predict three-dimensional complex structures from structured inputs and inspect confidence estimates.

### Features

- [Upstream reference](https://github.com/google-deepmind/alphafold3/blob/d620e0a7b89320a23c5a80937e549748982efde3/README.md) · Python SDK
- **Inputs and outputs**　JSON/YAML → 3D scenes

### Requirements

The example uses Linux + Docker + NVIDIA GPU.

### Limitations

Inference requires a GPU and separately authorized model parameters subject to upstream terms.

### Getting started

1. Open the upstream instructions at [`fold_input.json`](https://github.com/google-deepmind/alphafold3/blob/d620e0a7b89320a23c5a80937e549748982efde3/README.md#L56) and check the settings for that revision.
2. Inspect the shape, units and range of results from a sample batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/alphafold3) recorded 8932 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T21:10:04Z](https://github.com/google-deepmind/alphafold3/commit/d620e0a7b89320a23c5a80937e549748982efde3).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "alphafold3",
    "name": "alphafold3",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/alphafold3",
    "repo_node_id": "R_kgDONNkFPg",
    "category": "ai",
    "summary": {
      "zh-CN": "根据结构化输入预测分子复合物的三维结构，查看模型置信度。",
      "en": "Predict three-dimensional complex structures from structured inputs and inspect confidence estimates."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "根据结构化输入预测分子复合物的三维结构，查看模型置信度。上游示例或接入说明见 fold_input.json。",
        "en": "Predict three-dimensional complex structures from structured inputs and inspect confidence estimates. See fold_input.json in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/alphafold3/blob/d620e0a7b89320a23c5a80937e549748982efde3/README.md#L56"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/alphafold3/commit/d620e0a7b89320a23c5a80937e549748982efde3",
        "occurred_at": "2026-12-29T21:10:04Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google-deepmind/alphafold3/blob/d620e0a7b89320a23c5a80937e549748982efde3/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/alphafold3/blob/d620e0a7b89320a23c5a80937e549748982efde3/README.md#L56"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/alphafold3"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "predict-three-dimensional-complex-structures-structured-inputs-inspect-conf",
        "predictive-modeling"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "linux",
        "cuda-gpu",
        "docker"
      ],
      "constraints": [
        "requires-gpu",
        "requires-docker"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/alphafold3",
    "repo_node_id": "R_kgDONNkFPg",
    "stargazers_count": 8932,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-deepmind/alphafold3"
  }
}
```

</details>
