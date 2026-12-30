# evalscope

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[modelscope/evalscope](https://github.com/modelscope/evalscope)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3883 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

按数据集批量评测模型回答，比较任务分数并测试推理服务性能。

### 环境要求

示例环境为 Python, evalscope。安装与配置参见[对应版本的项目说明](https://github.com/modelscope/evalscope/blob/9b617b621d68828bd308206d2f5ab9f5ab81c414/README.md)。

### 使用限制

模型服务与性能测试使用不同扩展依赖，调用远程模型还需配置访问凭证。

### 开始使用

1. 打开[上游用法](https://github.com/modelscope/evalscope/blob/9b617b621d68828bd308206d2f5ab9f5ab81c414/README.md#L191)，按示例准备输入和参数。入口为 `evalscope eval`。
2. 选一个有参考答案的样本，保存逐项判定及分数，再检查汇总结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/modelscope/evalscope)于 2026-12-30T14:29:16Z 记录 3883 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/modelscope/evalscope/commit/9b617b621d68828bd308206d2f5ab9f5ab81c414)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Benchmark model answers on datasets, compare task scores and measure inference service performance.

### Requirements

The example uses Python, evalscope. See the [project guide at the reviewed revision](https://github.com/modelscope/evalscope/blob/9b617b621d68828bd308206d2f5ab9f5ab81c414/README.md) for setup details.

### Limitations

Service and performance modes use separate extras. Configure credentials for hosted models.

### Getting started

1. Follow the [upstream example](https://github.com/modelscope/evalscope/blob/9b617b621d68828bd308206d2f5ab9f5ab81c414/README.md#L191) to prepare the inputs and arguments for `evalscope eval`.
2. Start with a labeled case. Inspect its individual verdict and score before interpreting an aggregate.

### Review and sources

The [GitHub API](https://api.github.com/repos/modelscope/evalscope) snapshot at 2026-12-30T14:29:16Z recorded 3883 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/modelscope/evalscope/commit/9b617b621d68828bd308206d2f5ab9f5ab81c414) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "evalscope",
    "name": "evalscope",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "modelscope/evalscope",
    "repo_node_id": "R_kgDOK2x4Dg",
    "category": "ai",
    "summary": {
      "zh-CN": "按数据集批量评测模型回答，比较任务分数并测试推理服务性能。",
      "en": "Benchmark model answers on datasets, compare task scores and measure inference service performance."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按数据集批量评测模型回答，比较任务分数并测试推理服务性能。",
        "en": "Benchmark model answers on datasets, compare task scores and measure inference service performance."
      },
      "source_url": "https://github.com/modelscope/evalscope/blob/9b617b621d68828bd308206d2f5ab9f5ab81c414/README.md#L191"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/modelscope/evalscope/commit/9b617b621d68828bd308206d2f5ab9f5ab81c414",
        "occurred_at": "2026-12-29T07:41:42Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/modelscope/evalscope/blob/9b617b621d68828bd308206d2f5ab9f5ab81c414/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/modelscope/evalscope/blob/9b617b621d68828bd308206d2f5ab9f5ab81c414/README.md#L191"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/modelscope/evalscope"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "benchmark-evaluation",
        "inference-load-testing"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "evalscope eval",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "modelscope/evalscope",
    "stargazers_count": 3883,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/modelscope/evalscope",
    "repo_node_id": "R_kgDOK2x4Dg",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
