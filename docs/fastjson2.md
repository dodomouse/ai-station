# fastjson2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/fastjson2](https://github.com/alibaba/fastjson2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4441 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

在 Java 应用中把模型的 JSON 响应映射为类型化对象，再序列化为请求文本。

### 环境要求

示例环境为 Java, com.alibaba.fastjson2。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/fastjson2/blob/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92/README.md)。

### 使用限制

2.x 使用 com.alibaba.fastjson2 包名，迁移旧项目时应同步修改依赖与导入。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/fastjson2/blob/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92/README.md#L76)，按示例准备输入和参数。入口为 `JSON.parseObject`。
2. 用一个已知输入调用接口，核对返回值，再检查空输入或异常返回。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/fastjson2)于 2026-12-30T14:29:16Z 记录 4441 Star，达到 1,000 Star 的收录门槛。[2026-12-22 的提交](https://github.com/alibaba/fastjson2/commit/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Map JSON responses to typed Java objects and serialize objects back into request payloads.

### Requirements

The example uses Java, com.alibaba.fastjson2. See the [project guide at the reviewed revision](https://github.com/alibaba/fastjson2/blob/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92/README.md) for setup details.

### Limitations

Version 2 uses com.alibaba.fastjson2. Update both dependencies and imports when migrating.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/fastjson2/blob/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92/README.md#L76) to prepare the inputs and arguments for `JSON.parseObject`.
2. Call the interface with a known input and check the return value, then test an empty input or error response.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/fastjson2) snapshot at 2026-12-30T14:29:16Z recorded 4441 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-22](https://github.com/alibaba/fastjson2/commit/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "fastjson2",
    "name": "fastjson2",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/fastjson2",
    "repo_node_id": "R_kgDOHME8FQ",
    "category": "development",
    "summary": {
      "zh-CN": "在 Java 应用中把模型的 JSON 响应映射为类型化对象，再序列化为请求文本。",
      "en": "Map JSON responses to typed Java objects and serialize objects back into request payloads."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 Java 应用中把模型的 JSON 响应映射为类型化对象，再序列化为请求文本。",
        "en": "Map JSON responses to typed Java objects and serialize objects back into request payloads."
      },
      "source_url": "https://github.com/alibaba/fastjson2/blob/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92/README.md#L76"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/fastjson2/commit/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92",
        "occurred_at": "2026-12-22T08:23:38Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/alibaba/fastjson2/blob/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/fastjson2/blob/fa8dde2cfc4ece58c05c272d138b1b6b3d97aa92/README.md#L76"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/fastjson2"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "json-parsing",
        "object-serialization"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "JSON.parseObject",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/fastjson2",
    "stargazers_count": 4441,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/fastjson2",
    "repo_node_id": "R_kgDOHME8FQ",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
