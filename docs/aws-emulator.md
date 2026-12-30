# aws-emulator

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-emulator](https://github.com/aws/aws-emulator)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 11180 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

启动本地 AWS API 模拟端点，为 SDK 集成测试隔离资源状态。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-emulator/blob/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e/README.md)了解命令行、HTTP接口、Rust库。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Linux 或 Docker。

### 使用限制

源码构建面向 Linux，在 macOS 或 Windows 上游建议使用 Docker。默认启用遥测。

### 开始使用

1. 参照 [`cargo build -p aws-emulator-router`](https://github.com/aws/aws-emulator/blob/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e/README.md#L49) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-emulator) 在 2026-12-30T14:29:18Z 记录了 11180 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T03:36:44Z · commit](https://github.com/aws/aws-emulator/commit/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e)。

本次为文档复核，未安装或运行上游项目。

## English

Start local AWS API endpoints and isolate state in SDK integration tests.

### Features

- [Upstream reference](https://github.com/aws/aws-emulator/blob/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e/README.md) · CLI, HTTP API, Rust crate
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Linux or Docker.

### Limitations

Source builds target Linux. Upstream recommends Docker on macOS and Windows. Telemetry defaults to on.

### Getting started

1. Open the upstream instructions at [`cargo build -p aws-emulator-router`](https://github.com/aws/aws-emulator/blob/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e/README.md#L49) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-emulator) recorded 11180 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T03:36:44Z](https://github.com/aws/aws-emulator/commit/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e).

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
    "id": "aws-emulator",
    "name": "aws-emulator",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-emulator",
    "repo_node_id": "R_kgDOUXSO7w",
    "category": "development",
    "summary": {
      "zh-CN": "启动本地 AWS API 模拟端点，为 SDK 集成测试隔离资源状态。",
      "en": "Start local AWS API endpoints and isolate state in SDK integration tests."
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
        "zh-CN": "启动本地 AWS API 模拟端点，为 SDK 集成测试隔离资源状态。上游示例或接入说明见 cargo build -p aws-emulator-router。",
        "en": "Start local AWS API endpoints and isolate state in SDK integration tests. See cargo build -p aws-emulator-router in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-emulator/blob/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e/README.md#L49"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-emulator/commit/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e",
        "occurred_at": "2026-12-30T03:36:44Z",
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
        "url": "https://github.com/aws/aws-emulator/blob/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-emulator/blob/91f0f5360c5cb9ecd578e122f5ae585c0f6ed45e/README.md#L49"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-emulator"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli",
        "http-api",
        "rust-crate"
      ],
      "capabilities": [
        "start-local-aws-api-endpoints-isolate-state-sdk-integration-tests",
        "automated-testing"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "docker"
      ],
      "constraints": [],
      "callable_entrypoint": "cargo build -p aws-emulator-router"
    }
  },
  "snapshot": {
    "full_name": "aws/aws-emulator",
    "repo_node_id": "R_kgDOUXSO7w",
    "stargazers_count": 11180,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-emulator"
  }
}
```

</details>
