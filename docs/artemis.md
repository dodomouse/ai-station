# artemis

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/artemis](https://github.com/google/artemis)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 19928 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

把自然语言指令转成手机操作，在 Android 跨应用执行测试。

### 主要功能

- 可从[上游文档](https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md)了解命令行。
- **输入与输出**　自然语言指令 → 桌面画面

### 环境要求

示例使用 Android + ARTEMIS。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`./start.sh`](https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md#L89) 核对所需文件和配置。
2. 在测试设备上指定一个可撤销任务，比对每一步界面状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/artemis) 在 2026-12-30T14:29:23Z 记录了 19928 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T18:29:38Z · issue](https://github.com/google/artemis/issues/271)。

本次为文档复核，未安装或运行上游项目。

## English

Translate natural language into phone actions and run cross-app Android tests.

### Features

- [Upstream reference](https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md) · CLI
- **Inputs and outputs**　prompts → screenshots

### Requirements

The example uses Android + ARTEMIS.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`./start.sh`](https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md#L89) and check the settings for that revision.
2. Run a reversible task on a test device and inspect intermediate screen states.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/artemis) recorded 19928 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-28T18:29:38Z](https://github.com/google/artemis/issues/271).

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
    "id": "artemis",
    "name": "artemis",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/artemis",
    "repo_node_id": "R_kgDOT3oQWg",
    "category": "automation",
    "summary": {
      "zh-CN": "把自然语言指令转成手机操作，在 Android 跨应用执行测试。",
      "en": "Translate natural language into phone actions and run cross-app Android tests."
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
        "zh-CN": "把自然语言指令转成手机操作，在 Android 跨应用执行测试。上游示例或接入说明见 ./start.sh。",
        "en": "Translate natural language into phone actions and run cross-app Android tests. See ./start.sh in the upstream reference."
      },
      "source_url": "https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md#L89"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/google/artemis/issues/271",
        "occurred_at": "2026-12-28T18:29:38Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md#L89"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/artemis"
      }
    ],
    "ai_profile": {
      "subdomain": "desktop-mobile-automation",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "translate-natural-language-phone-actions-run-cross-app-android-tests",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "desktop-screen"
      ],
      "platforms": [
        "android"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/artemis",
    "repo_node_id": "R_kgDOT3oQWg",
    "stargazers_count": 19928,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/artemis"
  }
}
```

</details>
