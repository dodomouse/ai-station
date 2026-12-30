# sonic

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[bytedance/sonic](https://github.com/bytedance/sonic)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 9689 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

在 Go 工具中把模型返回的 JSON 解码到结构体，也能序列化请求和读取指定字段。

### 环境要求

示例环境为 Go 1.18–1.27, AMD64 / ARM64。安装与配置参见[对应版本的项目说明](https://github.com/bytedance/sonic/blob/16018b245622806472e55d496666794cf105d615/README.md)。

### 使用限制

ARM64 需要 Go 1.20 以上，默认配置不支持 Go 1.24.0。

### 开始使用

1. 打开[上游用法](https://github.com/bytedance/sonic/blob/16018b245622806472e55d496666794cf105d615/README.md#L119)，按示例准备输入和参数。入口为 `sonic.Unmarshal`。
2. 用一个已知输入调用接口，核对返回值，再检查空输入或异常返回。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/bytedance/sonic)于 2026-12-30T14:29:12Z 记录 9689 Star，达到 1,000 Star 的收录门槛。[2026-12-27 的提交](https://github.com/bytedance/sonic/commit/16018b245622806472e55d496666794cf105d615)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Decode JSON model responses into Go structs, serialize requests and read individual fields.

### Requirements

The example uses Go 1.18–1.27, AMD64 / ARM64. See the [project guide at the reviewed revision](https://github.com/bytedance/sonic/blob/16018b245622806472e55d496666794cf105d615/README.md) for setup details.

### Limitations

ARM64 needs Go 1.20 or later. Go 1.24.0 is unsupported under the default build settings.

### Getting started

1. Follow the [upstream example](https://github.com/bytedance/sonic/blob/16018b245622806472e55d496666794cf105d615/README.md#L119) to prepare the inputs and arguments for `sonic.Unmarshal`.
2. Call the interface with a known input and check the return value, then test an empty input or error response.

### Review and sources

The [GitHub API](https://api.github.com/repos/bytedance/sonic) snapshot at 2026-12-30T14:29:12Z recorded 9689 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-27](https://github.com/bytedance/sonic/commit/16018b245622806472e55d496666794cf105d615) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "sonic",
    "name": "sonic",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "bytedance/sonic",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzA1NTcxOTg=",
    "category": "development",
    "summary": {
      "zh-CN": "在 Go 工具中把模型返回的 JSON 解码到结构体，也能序列化请求和读取指定字段。",
      "en": "Decode JSON model responses into Go structs, serialize requests and read individual fields."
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
        "zh-CN": "在 Go 工具中把模型返回的 JSON 解码到结构体，也能序列化请求和读取指定字段。",
        "en": "Decode JSON model responses into Go structs, serialize requests and read individual fields."
      },
      "source_url": "https://github.com/bytedance/sonic/blob/16018b245622806472e55d496666794cf105d615/README.md#L119"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/bytedance/sonic/commit/16018b245622806472e55d496666794cf105d615",
        "occurred_at": "2026-12-27T15:02:32Z",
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
        "url": "https://github.com/bytedance/sonic/blob/16018b245622806472e55d496666794cf105d615/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/bytedance/sonic/blob/16018b245622806472e55d496666794cf105d615/README.md#L119"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/bytedance/sonic"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "json-decoding",
        "json-serialization"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "sonic.Unmarshal",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "bytedance/sonic",
    "stargazers_count": 9689,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/bytedance/sonic",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzA1NTcxOTg=",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
