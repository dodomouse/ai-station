# pyright

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/pyright](https://github.com/microsoft/pyright)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 15795 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

静态检查 Python 源码，定位类型不匹配和不合法的调用。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/pyright/blob/c952004ff3de3caeebb5d9a46666633f94545551/README.md)了解命令行、Web界面。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 浏览器中的 Pyright。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`Pyright Playground`](https://github.com/microsoft/pyright/blob/c952004ff3de3caeebb5d9a46666633f94545551/README.md#L10) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/pyright) 在 2026-12-30T14:29:26Z 记录了 15795 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-10T22:39:54Z · commit](https://github.com/microsoft/pyright/commit/c952004ff3de3caeebb5d9a46666633f94545551)。

本次为文档复核，未安装或运行上游项目。

## English

Analyze Python statically and locate type mismatches and invalid calls.

### Features

- [Upstream reference](https://github.com/microsoft/pyright/blob/c952004ff3de3caeebb5d9a46666633f94545551/README.md) · CLI, web UI
- **Inputs and outputs**　code → text

### Requirements

The example uses Pyright in a browser.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`Pyright Playground`](https://github.com/microsoft/pyright/blob/c952004ff3de3caeebb5d9a46666633f94545551/README.md#L10) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/pyright) recorded 15795 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-10T22:39:54Z](https://github.com/microsoft/pyright/commit/c952004ff3de3caeebb5d9a46666633f94545551).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pyright",
    "name": "pyright",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/pyright",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzUxMjk3ODg=",
    "category": "development",
    "summary": {
      "zh-CN": "静态检查 Python 源码，定位类型不匹配和不合法的调用。",
      "en": "Analyze Python statically and locate type mismatches and invalid calls."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "静态检查 Python 源码，定位类型不匹配和不合法的调用。上游示例或接入说明见 Pyright Playground。",
        "en": "Analyze Python statically and locate type mismatches and invalid calls. See Pyright Playground in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/pyright/blob/c952004ff3de3caeebb5d9a46666633f94545551/README.md#L10"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/pyright/commit/c952004ff3de3caeebb5d9a46666633f94545551",
        "occurred_at": "2026-12-10T22:39:54Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/pyright/blob/c952004ff3de3caeebb5d9a46666633f94545551/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/pyright/blob/c952004ff3de3caeebb5d9a46666633f94545551/README.md#L10"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/pyright"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "analyze-python-statically-locate-type-mismatches-invalid-calls",
        "automated-testing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/pyright",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzUxMjk3ODg=",
    "stargazers_count": 15795,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/pyright"
  }
}
```

</details>
