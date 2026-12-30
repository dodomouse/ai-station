# async_simple

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/async_simple](https://github.com/alibaba/async_simple)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2222 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

将文件读取和统计写成协程，用同步等待接口取得异步字符计数结果。

### 环境要求

示例环境为 C++20, async_simple。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/async_simple/blob/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b/README.md)。

### 使用限制

示例从相对路径读取 file.txt，编译器需要相应的协程支持。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/async_simple/blob/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b/docs/docs.en/GetStarted.md#L46)，按示例准备输入和参数。入口为 `syncAwait`。
2. 在 file.txt 中放入已知数量的 x，核对协程返回的计数。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/async_simple)于 2026-12-30T14:29:16Z 记录 2222 Star，达到 1,000 Star 的收录门槛。[2026-12-28 的提交](https://github.com/alibaba/async_simple/commit/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compose file processing as coroutines and retrieve an asynchronous character count with a synchronous wait.

### Requirements

The example uses C++20, async_simple. See the [project guide at the reviewed revision](https://github.com/alibaba/async_simple/blob/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b/README.md) for setup details.

### Limitations

Provide file.txt in the working directory and use a compiler with coroutine support.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/async_simple/blob/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b/docs/docs.en/GetStarted.md#L46) to prepare the inputs and arguments for `syncAwait`.
2. Put a known number of x characters in file.txt and compare the returned count.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/async_simple) snapshot at 2026-12-30T14:29:16Z recorded 2222 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-28](https://github.com/alibaba/async_simple/commit/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "async-simple",
    "name": "async_simple",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/async_simple",
    "repo_node_id": "R_kgDOG28DBg",
    "category": "development",
    "summary": {
      "zh-CN": "将文件读取和统计写成协程，用同步等待接口取得异步字符计数结果。",
      "en": "Compose file processing as coroutines and retrieve an asynchronous character count with a synchronous wait."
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
        "zh-CN": "将文件读取和统计写成协程，用同步等待接口取得异步字符计数结果。",
        "en": "Compose file processing as coroutines and retrieve an asynchronous character count with a synchronous wait."
      },
      "source_url": "https://github.com/alibaba/async_simple/blob/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b/docs/docs.en/GetStarted.md#L46"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/async_simple/commit/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b",
        "occurred_at": "2026-12-28T06:49:47Z",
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
        "url": "https://github.com/alibaba/async_simple/blob/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/async_simple/blob/8e220b8fae6a6e16bff2ca60a5f7d526360dce5b/docs/docs.en/GetStarted.md#L46"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/async_simple"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "coroutine-execution",
        "async-file-processing"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "syncAwait",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/async_simple",
    "stargazers_count": 2222,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/async_simple",
    "repo_node_id": "R_kgDOG28DBg",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
