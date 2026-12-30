# aws-lambda-runtime-interface-emulator

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-lambda-runtime-interface-emulator](https://github.com/aws/aws-lambda-runtime-interface-emulator)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1151 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在本地容器模拟 Lambda 调用，把 HTTP 请求转换为 JSON 事件并检查响应。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-lambda-runtime-interface-emulator/blob/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb/README.md)了解Docker服务、HTTP接口。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Docker + Lambda Runtime Interface Emulator。

### 使用限制

模拟器覆盖运行时调用接口，云端编排和权限仍需单独验证。

### 开始使用

1. 参照 [`localhost:9000/2015-03-31/functions/function/invocations`](https://github.com/aws/aws-lambda-runtime-interface-emulator/blob/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb/README.md#L65) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-lambda-runtime-interface-emulator) 在 2026-12-30T14:29:18Z 记录了 1151 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-30T18:36:30Z · commit](https://github.com/aws/aws-lambda-runtime-interface-emulator/commit/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb)。

本次为文档复核，未安装或运行上游项目。

## English

Emulate Lambda invocations locally and convert HTTP requests into JSON events.

### Features

- [Upstream reference](https://github.com/aws/aws-lambda-runtime-interface-emulator/blob/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb/README.md) · Docker service, HTTP API
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Docker + Lambda Runtime Interface Emulator.

### Limitations

The emulator covers runtime invocation. Verify cloud orchestration and permissions separately.

### Getting started

1. Open the upstream instructions at [`localhost:9000/2015-03-31/functions/function/invocations`](https://github.com/aws/aws-lambda-runtime-interface-emulator/blob/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb/README.md#L65) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-lambda-runtime-interface-emulator) recorded 1151 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-30T18:36:30Z](https://github.com/aws/aws-lambda-runtime-interface-emulator/commit/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb).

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
    "id": "aws-lambda-runtime-interface-emulator",
    "name": "aws-lambda-runtime-interface-emulator",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-lambda-runtime-interface-emulator",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTU3NjMyODA=",
    "category": "development",
    "summary": {
      "zh-CN": "在本地容器模拟 Lambda 调用，把 HTTP 请求转换为 JSON 事件并检查响应。",
      "en": "Emulate Lambda invocations locally and convert HTTP requests into JSON events."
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
        "zh-CN": "在本地容器模拟 Lambda 调用，把 HTTP 请求转换为 JSON 事件并检查响应。上游示例或接入说明见 localhost:9000/2015-03-31/functions/function/invocations。",
        "en": "Emulate Lambda invocations locally and convert HTTP requests into JSON events. See localhost:9000/2015-03-31/functions/function/invocations in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-lambda-runtime-interface-emulator/blob/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb/README.md#L65"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-lambda-runtime-interface-emulator/commit/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb",
        "occurred_at": "2026-10-30T18:36:30Z",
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
        "url": "https://github.com/aws/aws-lambda-runtime-interface-emulator/blob/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-lambda-runtime-interface-emulator/blob/d71cae7ddcf3b96ab5ba620fdda2ae7f225438fb/README.md#L65"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-lambda-runtime-interface-emulator"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "docker-service",
        "http-api"
      ],
      "capabilities": [
        "emulate-lambda-invocations-locally-convert-http-requests-json-events",
        "automated-testing"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "docker"
      ],
      "constraints": [
        "requires-docker"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/aws-lambda-runtime-interface-emulator",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTU3NjMyODA=",
    "stargazers_count": 1151,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-lambda-runtime-interface-emulator"
  }
}
```

</details>
