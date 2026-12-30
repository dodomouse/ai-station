# cadvisor

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/cadvisor](https://github.com/google/cadvisor)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 19627 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

采集容器 CPU 与内存用量，在本地界面检查资源趋势。

### 主要功能

- 可从[上游文档](https://github.com/google/cadvisor/blob/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa/README.md)了解Docker服务、Web界面。
- **输入与输出**　JSON/YAML → 运行指标

### 环境要求

示例使用 Docker + cAdvisor。

### 使用限制

操作受目标环境和账户权限限制，变更配置前先在隔离环境核对影响范围。

### 开始使用

1. 参照 [`http://localhost:8080`](https://github.com/google/cadvisor/blob/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa/README.md#L29) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/cadvisor) 在 2026-12-30T14:29:23Z 记录了 19627 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-24T14:27:49Z · commit](https://github.com/google/cadvisor/commit/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa)。

本次为文档复核，未安装或运行上游项目。

## English

Collect container CPU and memory usage and inspect local resource trends.

### Features

- [Upstream reference](https://github.com/google/cadvisor/blob/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa/README.md) · Docker service, web UI
- **Inputs and outputs**　JSON/YAML → metrics

### Requirements

The example uses Docker + cAdvisor.

### Limitations

The target environment and account permissions limit operations. Check the scope in isolation before making changes.

### Getting started

1. Open the upstream instructions at [`http://localhost:8080`](https://github.com/google/cadvisor/blob/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa/README.md#L29) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/cadvisor) recorded 19627 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-24T14:27:49Z](https://github.com/google/cadvisor/commit/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa).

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
    "id": "cadvisor",
    "name": "cadvisor",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/cadvisor",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDY1MzkzNA==",
    "category": "operations",
    "summary": {
      "zh-CN": "采集容器 CPU 与内存用量，在本地界面检查资源趋势。",
      "en": "Collect container CPU and memory usage and inspect local resource trends."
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
        "zh-CN": "采集容器 CPU 与内存用量，在本地界面检查资源趋势。上游示例或接入说明见 http://localhost:8080。",
        "en": "Collect container CPU and memory usage and inspect local resource trends. See http://localhost:8080 in the upstream reference."
      },
      "source_url": "https://github.com/google/cadvisor/blob/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa/README.md#L29"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/cadvisor/commit/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa",
        "occurred_at": "2026-12-24T14:27:49Z",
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
        "url": "https://github.com/google/cadvisor/blob/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/cadvisor/blob/e7ac1ef01ef00f37ada9ee6ca523bc7ce41ea6aa/README.md#L29"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/cadvisor"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "docker-service",
        "web-ui"
      ],
      "capabilities": [
        "collect-container-cpu-memory-usage-inspect-local-resource-trends",
        "environment-automation"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "docker"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/cadvisor",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDY1MzkzNA==",
    "stargazers_count": 19627,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/cadvisor"
  }
}
```

</details>
