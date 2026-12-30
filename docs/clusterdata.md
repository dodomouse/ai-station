# clusterdata

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/clusterdata](https://github.com/alibaba/clusterdata)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2303 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

分析匿名推理集群负载，比较在线服务与离线任务的 GPU 资源分配。

### 环境要求

示例环境为 CSV。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/clusterdata/blob/3858992ca41bf92082e6d6522ddf0bebd14e838b/README.md)。

### 使用限制

整体研究跨度为六个月，app_metrics.csv 只提供一周的逐小时应用样本。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/clusterdata/blob/3858992ca41bf92082e6d6522ddf0bebd14e838b/cluster-trace-v2026-maas/README.md#L49)，按示例准备输入和参数。入口为 `app_metrics.csv`。
2. 按应用与小时汇总 GPU 指标，核对时间覆盖范围。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/clusterdata)于 2026-12-30T14:29:16Z 记录 2303 Star，达到 1,000 Star 的收录门槛。[2026-10-13 的提交](https://github.com/alibaba/clusterdata/commit/3858992ca41bf92082e6d6522ddf0bebd14e838b)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Analyze anonymized inference traces to compare GPU allocation for online services and offline jobs.

### Requirements

The example uses CSV. See the [project guide at the reviewed revision](https://github.com/alibaba/clusterdata/blob/3858992ca41bf92082e6d6522ddf0bebd14e838b/README.md) for setup details.

### Limitations

The study spans six months but app_metrics.csv covers one week of hourly application cases.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/clusterdata/blob/3858992ca41bf92082e6d6522ddf0bebd14e838b/cluster-trace-v2026-maas/README.md#L49) to prepare the inputs and arguments for `app_metrics.csv`.
2. Aggregate GPU metrics by application and hour and check time coverage.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/clusterdata) snapshot at 2026-12-30T14:29:16Z recorded 2303 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-13](https://github.com/alibaba/clusterdata/commit/3858992ca41bf92082e6d6522ddf0bebd14e838b) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "clusterdata",
    "name": "clusterdata",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/clusterdata",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDI0Mjg1Mzc=",
    "category": "data",
    "summary": {
      "zh-CN": "分析匿名推理集群负载，比较在线服务与离线任务的 GPU 资源分配。",
      "en": "Analyze anonymized inference traces to compare GPU allocation for online services and offline jobs."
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
        "zh-CN": "分析匿名推理集群负载，比较在线服务与离线任务的 GPU 资源分配。",
        "en": "Analyze anonymized inference traces to compare GPU allocation for online services and offline jobs."
      },
      "source_url": "https://github.com/alibaba/clusterdata/blob/3858992ca41bf92082e6d6522ddf0bebd14e838b/cluster-trace-v2026-maas/README.md#L49"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/clusterdata/commit/3858992ca41bf92082e6d6522ddf0bebd14e838b",
        "occurred_at": "2026-10-13T09:47:22Z",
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
        "url": "https://github.com/alibaba/clusterdata/blob/3858992ca41bf92082e6d6522ddf0bebd14e838b/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/clusterdata/blob/3858992ca41bf92082e6d6522ddf0bebd14e838b/cluster-trace-v2026-maas/README.md#L49"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/clusterdata"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "inference-traces",
        "gpu-scheduling-analysis"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "app_metrics.csv",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/clusterdata",
    "stargazers_count": 2303,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/clusterdata",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDI0Mjg1Mzc=",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
