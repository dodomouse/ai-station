# amazon-sagemaker-examples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/amazon-sagemaker-examples](https://github.com/aws/amazon-sagemaker-examples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 11042 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

通过笔记本练习 SageMaker 训练与部署，检查模型和推理端点。

### 主要功能

- 可从[上游文档](https://github.com/aws/amazon-sagemaker-examples/blob/3010b7cd9924559c004828f1c6823ac8a15d14f6/README.md)了解技术资料。
- **输入与输出**　表格数据 → 模型权重

### 环境要求

示例使用 Jupyter + Amazon SageMaker。

### 使用限制

云端训练和托管可能产生费用，运行后检查并释放实验资源。

### 开始使用

1. 参照 [`ModelTrainer`](https://github.com/aws/amazon-sagemaker-examples/blob/3010b7cd9924559c004828f1c6823ac8a15d14f6/README.md#L60) 核对所需文件和配置。
2. 选一课，完成练习并对照参考实现。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/amazon-sagemaker-examples) 在 2026-12-30T14:29:18Z 记录了 11042 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T22:53:14Z · commit](https://github.com/aws/amazon-sagemaker-examples/commit/3010b7cd9924559c004828f1c6823ac8a15d14f6)。

本次为文档复核，未安装或运行上游项目。

## English

Practice SageMaker training and deployment in notebooks and inspect model endpoints.

### Features

- [Upstream reference](https://github.com/aws/amazon-sagemaker-examples/blob/3010b7cd9924559c004828f1c6823ac8a15d14f6/README.md) · documentation
- **Inputs and outputs**　tables → weights

### Requirements

The example uses Jupyter + Amazon SageMaker.

### Limitations

Training and hosted endpoints may incur charges. Release experiment resources after use.

### Getting started

1. Open the upstream instructions at [`ModelTrainer`](https://github.com/aws/amazon-sagemaker-examples/blob/3010b7cd9924559c004828f1c6823ac8a15d14f6/README.md#L60) and check the settings for that revision.
2. Complete one exercise and compare your solution with its reference.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/amazon-sagemaker-examples) recorded 11042 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T22:53:14Z](https://github.com/aws/amazon-sagemaker-examples/commit/3010b7cd9924559c004828f1c6823ac8a15d14f6).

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
    "id": "amazon-sagemaker-examples",
    "name": "amazon-sagemaker-examples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/amazon-sagemaker-examples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDc5Mzc4MTU=",
    "category": "knowledge",
    "summary": {
      "zh-CN": "通过笔记本练习 SageMaker 训练与部署，检查模型和推理端点。",
      "en": "Practice SageMaker training and deployment in notebooks and inspect model endpoints."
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
        "zh-CN": "通过笔记本练习 SageMaker 训练与部署，检查模型和推理端点。上游示例或接入说明见 ModelTrainer。",
        "en": "Practice SageMaker training and deployment in notebooks and inspect model endpoints. See ModelTrainer in the upstream reference."
      },
      "source_url": "https://github.com/aws/amazon-sagemaker-examples/blob/3010b7cd9924559c004828f1c6823ac8a15d14f6/README.md#L60"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/amazon-sagemaker-examples/commit/3010b7cd9924559c004828f1c6823ac8a15d14f6",
        "occurred_at": "2026-12-29T22:53:14Z",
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
        "url": "https://github.com/aws/amazon-sagemaker-examples/blob/3010b7cd9924559c004828f1c6823ac8a15d14f6/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/amazon-sagemaker-examples/blob/3010b7cd9924559c004828f1c6823ac8a15d14f6/README.md#L60"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/amazon-sagemaker-examples"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "practice-sagemaker-training-deployment-notebooks-inspect-model-endpoints",
        "guided-programming-exercises"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/amazon-sagemaker-examples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDc5Mzc4MTU=",
    "stargazers_count": 11042,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/amazon-sagemaker-examples"
  }
}
```

</details>
