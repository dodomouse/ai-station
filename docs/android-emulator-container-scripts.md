# android-emulator-container-scripts

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/android-emulator-container-scripts](https://github.com/google/android-emulator-container-scripts)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 2123 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

用容器启动 Android 模拟器，为自动化测试提供独立设备环境。

### 主要功能

- 可从[上游文档](https://github.com/google/android-emulator-container-scripts/blob/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6/README.md)了解Docker服务、命令行。
- **输入与输出**　JSON/YAML → 桌面画面

### 环境要求

示例使用 Linux + KVM + Docker。

### 使用限制

操作受目标环境和账户权限限制，变更配置前先在隔离环境核对影响范围。

### 开始使用

1. 参照 [`docker run`](https://github.com/google/android-emulator-container-scripts/blob/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6/README.md#L54) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/android-emulator-container-scripts) 在 2026-12-30T14:30:46Z 记录了 2123 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-06T02:44:03Z · commit](https://github.com/google/android-emulator-container-scripts/commit/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6)。

本次为文档复核，未安装或运行上游项目。

## English

Start Android emulators in containers and provision isolated mobile test environments.

### Features

- [Upstream reference](https://github.com/google/android-emulator-container-scripts/blob/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6/README.md) · Docker service, CLI
- **Inputs and outputs**　JSON/YAML → screenshots

### Requirements

The example uses Linux + KVM + Docker.

### Limitations

The target environment and account permissions limit operations. Check the scope in isolation before making changes.

### Getting started

1. Open the upstream instructions at [`docker run`](https://github.com/google/android-emulator-container-scripts/blob/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6/README.md#L54) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/android-emulator-container-scripts) recorded 2123 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-06T02:44:03Z](https://github.com/google/android-emulator-container-scripts/commit/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "android-emulator-container-scripts",
    "name": "android-emulator-container-scripts",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/android-emulator-container-scripts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDIzNjYwOTU=",
    "category": "operations",
    "summary": {
      "zh-CN": "用容器启动 Android 模拟器，为自动化测试提供独立设备环境。",
      "en": "Start Android emulators in containers and provision isolated mobile test environments."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用容器启动 Android 模拟器，为自动化测试提供独立设备环境。上游示例或接入说明见 docker run。",
        "en": "Start Android emulators in containers and provision isolated mobile test environments. See docker run in the upstream reference."
      },
      "source_url": "https://github.com/google/android-emulator-container-scripts/blob/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6/README.md#L54"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/android-emulator-container-scripts/commit/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6",
        "occurred_at": "2026-10-06T02:44:03Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/android-emulator-container-scripts/blob/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/android-emulator-container-scripts/blob/0aa7b0dc0556a8fa1827bf5c8a2f2a04e5301fb6/README.md#L54"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/android-emulator-container-scripts"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "docker-service",
        "cli"
      ],
      "capabilities": [
        "start-android-emulators-containers-provision-isolated-mobile-test-environme",
        "environment-automation"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "desktop-screen"
      ],
      "platforms": [
        "linux",
        "docker"
      ],
      "constraints": [
        "requires-docker"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/android-emulator-container-scripts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDIzNjYwOTU=",
    "stargazers_count": 2123,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/android-emulator-container-scripts"
  }
}
```

</details>
