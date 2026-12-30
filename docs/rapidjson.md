# rapidjson

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/rapidjson](https://github.com/Tencent/rapidjson)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 15168 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

在 C++ 推理服务中解析 JSON 请求，通过 DOM 修改字段，再将结果写入字符串缓冲区。

### 环境要求

示例环境为 C++, rapidjson/document.h。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/rapidjson/blob/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19/readme.md)。

### 使用限制

读取字段前要检查解析状态与字段类型，示例假定输入结构已知。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/rapidjson/blob/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19/readme.md#L119)，按示例准备输入和参数。入口为 `d.Parse(json)`。
2. 用一个已知输入调用接口，核对返回值，再检查空输入或异常返回。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/rapidjson)于 2026-12-30T14:29:14Z 记录 15168 Star，达到 1,000 Star 的收录门槛。[2026-11-03 的提交](https://github.com/Tencent/rapidjson/commit/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Parse JSON requests in C++ inference services, edit DOM fields and serialize the result into a string buffer.

### Requirements

The example uses C++, rapidjson/document.h. See the [project guide at the reviewed revision](https://github.com/Tencent/rapidjson/blob/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19/readme.md) for setup details.

### Limitations

Check parse status and member types before access. The example assumes a known structure.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/rapidjson/blob/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19/readme.md#L119) to prepare the inputs and arguments for `d.Parse(json)`.
2. Call the interface with a known input and check the return value, then test an empty input or error response.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/rapidjson) snapshot at 2026-12-30T14:29:14Z recorded 15168 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-03](https://github.com/Tencent/rapidjson/commit/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rapidjson",
    "name": "rapidjson",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/rapidjson",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzM5MTk3Mw==",
    "category": "development",
    "summary": {
      "zh-CN": "在 C++ 推理服务中解析 JSON 请求，通过 DOM 修改字段，再将结果写入字符串缓冲区。",
      "en": "Parse JSON requests in C++ inference services, edit DOM fields and serialize the result into a string buffer."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 C++ 推理服务中解析 JSON 请求，通过 DOM 修改字段，再将结果写入字符串缓冲区。",
        "en": "Parse JSON requests in C++ inference services, edit DOM fields and serialize the result into a string buffer."
      },
      "source_url": "https://github.com/Tencent/rapidjson/blob/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19/readme.md#L119"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/rapidjson/commit/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19",
        "occurred_at": "2026-11-03T22:50:56Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent/rapidjson/blob/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19/readme.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/rapidjson/blob/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19/readme.md#L119"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/rapidjson"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "json-parsing",
        "json-generation"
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
      "callable_entrypoint": "d.Parse(json)",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/rapidjson",
    "stargazers_count": 15168,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/rapidjson",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzM5MTk3Mw==",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
