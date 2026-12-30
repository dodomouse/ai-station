# recaptcha

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/recaptcha](https://github.com/google/recaptcha)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3589 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在服务端校验 reCAPTCHA 响应，读取验证状态与错误信息。

### 主要功能

- 可从[上游文档](https://github.com/google/recaptcha/blob/89e826739a3cc511f3906e6fdd837949f26101c1/README.md)了解技术资料。
- **输入与输出**　文本 → JSON/YAML

### 环境要求

示例使用 PHP + Composer。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`composer require google/recaptcha "^2.0"`](https://github.com/google/recaptcha/blob/89e826739a3cc511f3906e6fdd837949f26101c1/README.md#L39) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/recaptcha) 在 2026-12-30T14:30:46Z 记录了 3589 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T12:50:23Z · commit](https://github.com/google/recaptcha/commit/89e826739a3cc511f3906e6fdd837949f26101c1)。

本次为文档复核，未安装或运行上游项目。

## English

Validate reCAPTCHA responses on the server and inspect status and errors.

### Features

- [Upstream reference](https://github.com/google/recaptcha/blob/89e826739a3cc511f3906e6fdd837949f26101c1/README.md) · documentation
- **Inputs and outputs**　text → JSON/YAML

### Requirements

The example uses PHP + Composer.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`composer require google/recaptcha "^2.0"`](https://github.com/google/recaptcha/blob/89e826739a3cc511f3906e6fdd837949f26101c1/README.md#L39) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/recaptcha) recorded 3589 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T12:50:23Z](https://github.com/google/recaptcha/commit/89e826739a3cc511f3906e6fdd837949f26101c1).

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
    "id": "recaptcha",
    "name": "recaptcha",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/recaptcha",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDY1MDI5NA==",
    "category": "development",
    "summary": {
      "zh-CN": "在服务端校验 reCAPTCHA 响应，读取验证状态与错误信息。",
      "en": "Validate reCAPTCHA responses on the server and inspect status and errors."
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
        "zh-CN": "在服务端校验 reCAPTCHA 响应，读取验证状态与错误信息。上游示例或接入说明见 composer require google/recaptcha \"^2.0\"。",
        "en": "Validate reCAPTCHA responses on the server and inspect status and errors. See composer require google/recaptcha \"^2.0\" in the upstream reference."
      },
      "source_url": "https://github.com/google/recaptcha/blob/89e826739a3cc511f3906e6fdd837949f26101c1/README.md#L39"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/recaptcha/commit/89e826739a3cc511f3906e6fdd837949f26101c1",
        "occurred_at": "2026-12-29T12:50:23Z",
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
        "url": "https://github.com/google/recaptcha/blob/89e826739a3cc511f3906e6fdd837949f26101c1/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/recaptcha/blob/89e826739a3cc511f3906e6fdd837949f26101c1/README.md#L39"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/recaptcha"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "validate-recaptcha-responses-server-inspect-status-errors",
        "software-integration"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [
        "online-service-dependent"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/recaptcha",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDY1MDI5NA==",
    "stargazers_count": 3589,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/recaptcha"
  }
}
```

</details>
