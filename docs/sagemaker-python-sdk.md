# sagemaker-python-sdk

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/sagemaker-python-sdk](https://github.com/aws/sagemaker-python-sdk)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2275 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在 Python 中配置云端训练任务，通过 ModelBuilder 准备模型部署。

### 主要功能

- 可从[上游文档](https://github.com/aws/sagemaker-python-sdk/blob/c1df758337aa7941e64eb819cc9fed98cbd0067a/README.rst)了解Python接口。
- **输入与输出**　表格数据 → 模型权重

### 环境要求

示例使用 Python + SageMaker SDK v3。

### 使用限制

v3 使用 ModelTrainer 和 ModelBuilder，旧的 Estimator 和 Predictor 示例需要迁移。

### 开始使用

1. 参照 [`pip install --upgrade sagemaker`](https://github.com/aws/sagemaker-python-sdk/blob/c1df758337aa7941e64eb819cc9fed98cbd0067a/README.rst#L58) 核对所需文件和配置。
2. 配置小规模训练任务，检查生成的模型产物和推理设置，留意云端计费。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/sagemaker-python-sdk) 在 2026-12-30T14:29:18Z 记录了 2275 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T20:08:57Z · commit](https://github.com/aws/sagemaker-python-sdk/commit/c1df758337aa7941e64eb819cc9fed98cbd0067a)。

本次为文档复核，未安装或运行上游项目。

## English

Configure SageMaker training jobs in Python and prepare deployment with ModelBuilder.

### Features

- [Upstream reference](https://github.com/aws/sagemaker-python-sdk/blob/c1df758337aa7941e64eb819cc9fed98cbd0067a/README.rst) · Python SDK
- **Inputs and outputs**　tables → weights

### Requirements

The example uses Python + SageMaker SDK v3.

### Limitations

Version 3 uses ModelTrainer and ModelBuilder. Migrate examples using Estimator or Predictor.

### Getting started

1. Open the upstream instructions at [`pip install --upgrade sagemaker`](https://github.com/aws/sagemaker-python-sdk/blob/c1df758337aa7941e64eb819cc9fed98cbd0067a/README.rst#L58) and check the settings for that revision.
2. Configure a small job, inspect model artifacts and inference settings and monitor cloud costs.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/sagemaker-python-sdk) recorded 2275 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T20:08:57Z](https://github.com/aws/sagemaker-python-sdk/commit/c1df758337aa7941e64eb819cc9fed98cbd0067a).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sagemaker-python-sdk",
    "name": "sagemaker-python-sdk",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/sagemaker-python-sdk",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTA2MjE4OTU=",
    "category": "ai",
    "summary": {
      "zh-CN": "在 Python 中配置云端训练任务，通过 ModelBuilder 准备模型部署。",
      "en": "Configure SageMaker training jobs in Python and prepare deployment with ModelBuilder."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 Python 中配置云端训练任务，通过 ModelBuilder 准备模型部署。上游示例或接入说明见 pip install --upgrade sagemaker。",
        "en": "Configure SageMaker training jobs in Python and prepare deployment with ModelBuilder. See pip install --upgrade sagemaker in the upstream reference."
      },
      "source_url": "https://github.com/aws/sagemaker-python-sdk/blob/c1df758337aa7941e64eb819cc9fed98cbd0067a/README.rst#L58"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/sagemaker-python-sdk/commit/c1df758337aa7941e64eb819cc9fed98cbd0067a",
        "occurred_at": "2026-12-28T20:08:57Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/aws/sagemaker-python-sdk/blob/c1df758337aa7941e64eb819cc9fed98cbd0067a/README.rst"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/sagemaker-python-sdk/blob/c1df758337aa7941e64eb819cc9fed98cbd0067a/README.rst#L58"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/sagemaker-python-sdk"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "configure-sagemaker-training-jobs-python-prepare-deployment-modelbuilder",
        "model-training"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [
        "online-service-dependent"
      ],
      "callable_entrypoint": "pip install --upgrade sagemaker"
    }
  },
  "snapshot": {
    "full_name": "aws/sagemaker-python-sdk",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTA2MjE4OTU=",
    "stargazers_count": 2275,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/sagemaker-python-sdk"
  }
}
```

</details>
