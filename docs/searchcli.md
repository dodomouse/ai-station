# SearchCLI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[volcengine/SearchCLI](https://github.com/volcengine/SearchCLI)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1203 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

从 JSONL 样本推断数据集结构，配置火山引擎搜索与推荐应用并检查服务状态。

### 环境要求

示例环境为 Bash, SearchCLI (vs)。安装与配置参见[对应版本的项目说明](https://github.com/volcengine/SearchCLI/blob/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c/README.md)。

### 使用限制

先登录并上传样本，推断命令需要上传返回的文件标识。

### 开始使用

1. 打开[上游用法](https://github.com/volcengine/SearchCLI/blob/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c/README.md#L109)，按示例准备输入和参数。入口为 `vs dataset infer-schema`。
2. 用 vs dataset infer-result 读取任务结果，核对字段类型和原始商品记录。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/volcengine/SearchCLI)于 2026-12-30T14:29:12Z 记录 1203 Star，达到 1,000 Star 的收录门槛。[2026-12-07 的提交](https://github.com/volcengine/SearchCLI/commit/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Infer dataset schemas from JSONL samples and configure and inspect Volcengine search and recommendation apps.

### Requirements

The example uses Bash, SearchCLI (vs). See the [project guide at the reviewed revision](https://github.com/volcengine/SearchCLI/blob/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c/README.md) for setup details.

### Limitations

Authenticate and upload the sample first. Schema inference needs the returned file key.

### Getting started

1. Follow the [upstream example](https://github.com/volcengine/SearchCLI/blob/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c/README.md#L109) to prepare the inputs and arguments for `vs dataset infer-schema`.
2. Fetch the job with vs dataset infer-result and compare field types with the original item record.

### Review and sources

The [GitHub API](https://api.github.com/repos/volcengine/SearchCLI) snapshot at 2026-12-30T14:29:12Z recorded 1203 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-07](https://github.com/volcengine/SearchCLI/commit/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "searchcli",
    "name": "SearchCLI",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "volcengine/SearchCLI",
    "repo_node_id": "R_kgDOSXk55A",
    "category": "data",
    "summary": {
      "zh-CN": "从 JSONL 样本推断数据集结构，配置火山引擎搜索与推荐应用并检查服务状态。",
      "en": "Infer dataset schemas from JSONL samples and configure and inspect Volcengine search and recommendation apps."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从 JSONL 样本推断数据集结构，配置火山引擎搜索与推荐应用并检查服务状态。",
        "en": "Infer dataset schemas from JSONL samples and configure and inspect Volcengine search and recommendation apps."
      },
      "source_url": "https://github.com/volcengine/SearchCLI/blob/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c/README.md#L109"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/volcengine/SearchCLI/commit/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c",
        "occurred_at": "2026-12-07T05:23:20Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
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
        "url": "https://github.com/volcengine/SearchCLI/blob/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/volcengine/SearchCLI/blob/9f2070fce9ed19fbc9f0cfe120141743a2ce3a7c/README.md#L109"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/volcengine/SearchCLI"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "dataset-schema-inference",
        "search-configuration"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "vs dataset infer-schema",
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "volcengine/SearchCLI",
    "stargazers_count": 1203,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/volcengine/SearchCLI",
    "repo_node_id": "R_kgDOSXk55A",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
