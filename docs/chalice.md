# chalice

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/chalice](https://github.com/aws/chalice)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 11056 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

用 Python 装饰器声明 HTTP 路由，生成可部署的无服务器应用。

### 主要功能

- 可从[上游文档](https://github.com/aws/chalice/blob/ed8eca1de220b3fc27955853a3307b8db3f751c2/README.rst)了解Python接口、命令行。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Python + Chalice。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`chalice new-project helloworld`](https://github.com/aws/chalice/blob/ed8eca1de220b3fc27955853a3307b8db3f751c2/README.rst#L174) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/chalice) 在 2026-12-30T14:29:18Z 记录了 11056 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-28T15:54:06Z · commit](https://github.com/aws/chalice/commit/ed8eca1de220b3fc27955853a3307b8db3f751c2)。

本次为文档复核，未安装或运行上游项目。

## English

Define HTTP routes with Python decorators and scaffold serverless applications.

### Features

- [Upstream reference](https://github.com/aws/chalice/blob/ed8eca1de220b3fc27955853a3307b8db3f751c2/README.rst) · Python SDK, CLI
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Python + Chalice.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`chalice new-project helloworld`](https://github.com/aws/chalice/blob/ed8eca1de220b3fc27955853a3307b8db3f751c2/README.rst#L174) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/chalice) recorded 11056 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-28T15:54:06Z](https://github.com/aws/chalice/commit/ed8eca1de220b3fc27955853a3307b8db3f751c2).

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
    "id": "chalice",
    "name": "chalice",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/chalice",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTg2ODI2Mg==",
    "category": "development",
    "summary": {
      "zh-CN": "用 Python 装饰器声明 HTTP 路由，生成可部署的无服务器应用。",
      "en": "Define HTTP routes with Python decorators and scaffold serverless applications."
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
        "zh-CN": "用 Python 装饰器声明 HTTP 路由，生成可部署的无服务器应用。上游示例或接入说明见 chalice new-project helloworld。",
        "en": "Define HTTP routes with Python decorators and scaffold serverless applications. See chalice new-project helloworld in the upstream reference."
      },
      "source_url": "https://github.com/aws/chalice/blob/ed8eca1de220b3fc27955853a3307b8db3f751c2/README.rst#L174"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/chalice/commit/ed8eca1de220b3fc27955853a3307b8db3f751c2",
        "occurred_at": "2026-10-28T15:54:06Z",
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
        "url": "https://github.com/aws/chalice/blob/ed8eca1de220b3fc27955853a3307b8db3f751c2/README.rst"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/chalice/blob/ed8eca1de220b3fc27955853a3307b8db3f751c2/README.rst#L174"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/chalice"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "define-http-routes-python-decorators-scaffold-serverless-applications",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "chalice new-project helloworld"
    }
  },
  "snapshot": {
    "full_name": "aws/chalice",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTg2ODI2Mg==",
    "stargazers_count": 11056,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/chalice"
  }
}
```

</details>
