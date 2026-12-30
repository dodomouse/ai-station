# xurl

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[xdevplatform/xurl](https://github.com/xdevplatform/xurl)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1434 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:11Z |

## 中文

### 主要功能

从命令行向 X API 发送认证请求，查询账户身份并读取帖子数据。

### 环境要求

示例环境为 xurl, X OAuth 2.0。安装与配置参见[对应版本的项目说明](https://github.com/xdevplatform/xurl/blob/fd307f8effa803f8f9963faffadd552402847908/README.md)。

### 使用限制

需自行注册应用，OAuth 授权成功后仍受应用套餐与端点权限限制。

### 开始使用

1. 打开[上游用法](https://github.com/xdevplatform/xurl/blob/fd307f8effa803f8f9963faffadd552402847908/README.md#L106)，按示例准备输入和参数。入口为 `xurl whoami`。
2. 核对返回的账号标识与当前授权用户是否一致。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/xdevplatform/xurl)于 2026-12-30T14:29:11Z 记录 1434 Star，达到 1,000 Star 的收录门槛。[2026-12-11 的提交](https://github.com/xdevplatform/xurl/commit/fd307f8effa803f8f9963faffadd552402847908)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Query account identity and read posts through authenticated X API calls from the shell.

### Requirements

The example uses xurl, X OAuth 2.0. See the [project guide at the reviewed revision](https://github.com/xdevplatform/xurl/blob/fd307f8effa803f8f9963faffadd552402847908/README.md) for setup details.

### Limitations

Register your own app. API enrollment and endpoint access still apply after OAuth succeeds.

### Getting started

1. Follow the [upstream example](https://github.com/xdevplatform/xurl/blob/fd307f8effa803f8f9963faffadd552402847908/README.md#L106) to prepare the inputs and arguments for `xurl whoami`.
2. Check the account ID against the authorized user.

### Review and sources

The [GitHub API](https://api.github.com/repos/xdevplatform/xurl) snapshot at 2026-12-30T14:29:11Z recorded 1434 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-11](https://github.com/xdevplatform/xurl/commit/fd307f8effa803f8f9963faffadd552402847908) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "xurl",
    "name": "xurl",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "xdevplatform/xurl",
    "repo_node_id": "R_kgDONdpm5A",
    "category": "development",
    "summary": {
      "zh-CN": "从命令行向 X API 发送认证请求，查询账户身份并读取帖子数据。",
      "en": "Query account identity and read posts through authenticated X API calls from the shell."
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
        "zh-CN": "从命令行向 X API 发送认证请求，查询账户身份并读取帖子数据。",
        "en": "Query account identity and read posts through authenticated X API calls from the shell."
      },
      "source_url": "https://github.com/xdevplatform/xurl/blob/fd307f8effa803f8f9963faffadd552402847908/README.md#L106"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/xdevplatform/xurl/commit/fd307f8effa803f8f9963faffadd552402847908",
        "occurred_at": "2026-12-11T03:36:29Z",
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
        "url": "https://github.com/xdevplatform/xurl/blob/fd307f8effa803f8f9963faffadd552402847908/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/xdevplatform/xurl/blob/fd307f8effa803f8f9963faffadd552402847908/README.md#L106"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/xdevplatform/xurl"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "x-api-client",
        "oauth-requests"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "xurl whoami",
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "xdevplatform/xurl",
    "stargazers_count": 1434,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/xdevplatform/xurl",
    "repo_node_id": "R_kgDONdpm5A",
    "last_success_at": "2026-12-30T14:29:11Z"
  }
}
```

</details>
