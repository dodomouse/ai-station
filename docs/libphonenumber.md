# libphonenumber

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/libphonenumber](https://github.com/google/libphonenumber)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 18442 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

按地区规则解析和验证电话号码，转换成统一显示格式。

### 主要功能

- 可从[上游文档](https://github.com/google/libphonenumber/blob/e5af21d639c405f4095bc58f7d1786e9881a696a/README.md)了解JS/TS接口、C/C++接口、技术资料。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Java + libphonenumber。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`phoneUtil.parse(swissNumberStr, "CH")`](https://github.com/google/libphonenumber/blob/e5af21d639c405f4095bc58f7d1786e9881a696a/README.md#L139) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/libphonenumber) 在 2026-12-30T14:29:23Z 记录了 18442 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:12:13Z · commit](https://github.com/google/libphonenumber/commit/e5af21d639c405f4095bc58f7d1786e9881a696a)。

本次为文档复核，未安装或运行上游项目。

## English

Parse and validate phone numbers by region and normalize formatting.

### Features

- [Upstream reference](https://github.com/google/libphonenumber/blob/e5af21d639c405f4095bc58f7d1786e9881a696a/README.md) · JS/TS SDK, C/C++ SDK, documentation
- **Inputs and outputs**　text → text

### Requirements

The example uses Java + libphonenumber.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`phoneUtil.parse(swissNumberStr, "CH")`](https://github.com/google/libphonenumber/blob/e5af21d639c405f4095bc58f7d1786e9881a696a/README.md#L139) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/libphonenumber) recorded 18442 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:12:13Z](https://github.com/google/libphonenumber/commit/e5af21d639c405f4095bc58f7d1786e9881a696a).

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
    "id": "libphonenumber",
    "name": "libphonenumber",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/libphonenumber",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzUwMDI0Mw==",
    "category": "development",
    "summary": {
      "zh-CN": "按地区规则解析和验证电话号码，转换成统一显示格式。",
      "en": "Parse and validate phone numbers by region and normalize formatting."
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
        "zh-CN": "按地区规则解析和验证电话号码，转换成统一显示格式。上游示例或接入说明见 phoneUtil.parse(swissNumberStr, \"CH\")。",
        "en": "Parse and validate phone numbers by region and normalize formatting. See phoneUtil.parse(swissNumberStr, \"CH\") in the upstream reference."
      },
      "source_url": "https://github.com/google/libphonenumber/blob/e5af21d639c405f4095bc58f7d1786e9881a696a/README.md#L139"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/libphonenumber/commit/e5af21d639c405f4095bc58f7d1786e9881a696a",
        "occurred_at": "2026-12-30T13:12:13Z",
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
        "url": "https://github.com/google/libphonenumber/blob/e5af21d639c405f4095bc58f7d1786e9881a696a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/libphonenumber/blob/e5af21d639c405f4095bc58f7d1786e9881a696a/README.md#L139"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/libphonenumber"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk",
        "c-cpp-sdk",
        "documentation-book"
      ],
      "capabilities": [
        "parse-validate-phone-numbers-by-region-normalize-formatting",
        "software-integration"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/libphonenumber",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzUwMDI0Mw==",
    "stargazers_count": 18442,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/libphonenumber"
  }
}
```

</details>
