# PhotonLibOS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/PhotonLibOS](https://github.com/alibaba/PhotonLibOS)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1262 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

为高并发数据读取工具初始化协程和事件循环，调度异步网络与文件操作。

### 环境要求

示例环境为 C++, PhotonLibOS。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/PhotonLibOS/blob/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c/README.md)。

### 使用限制

需选择平台可用的事件引擎，在任务结束后调用 fini 清理运行时。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/PhotonLibOS/blob/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c/photon.h#L82)，按示例准备输入和参数。入口为 `photon::init`。
2. 用一个已知输入调用接口，核对返回值，再检查空输入或异常返回。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/PhotonLibOS)于 2026-12-30T14:29:16Z 记录 1262 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/alibaba/PhotonLibOS/commit/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Initialize coroutines and event loops for concurrent network and file access in data tools.

### Requirements

The example uses C++, PhotonLibOS. See the [project guide at the reviewed revision](https://github.com/alibaba/PhotonLibOS/blob/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c/README.md) for setup details.

### Limitations

Choose an event engine supported by the platform and call fini after work completes.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/PhotonLibOS/blob/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c/photon.h#L82) to prepare the inputs and arguments for `photon::init`.
2. Call the interface with a known input and check the return value, then test an empty input or error response.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/PhotonLibOS) snapshot at 2026-12-30T14:29:16Z recorded 1262 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/alibaba/PhotonLibOS/commit/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "photonlibos",
    "name": "PhotonLibOS",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/PhotonLibOS",
    "repo_node_id": "R_kgDOHdKNWQ",
    "category": "development",
    "summary": {
      "zh-CN": "为高并发数据读取工具初始化协程和事件循环，调度异步网络与文件操作。",
      "en": "Initialize coroutines and event loops for concurrent network and file access in data tools."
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
        "zh-CN": "为高并发数据读取工具初始化协程和事件循环，调度异步网络与文件操作。",
        "en": "Initialize coroutines and event loops for concurrent network and file access in data tools."
      },
      "source_url": "https://github.com/alibaba/PhotonLibOS/blob/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c/photon.h#L82"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/PhotonLibOS/commit/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c",
        "occurred_at": "2026-12-29T13:33:27Z",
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
        "url": "https://github.com/alibaba/PhotonLibOS/blob/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/PhotonLibOS/blob/2727c8e168aa324d80a8c1b2d532fcbf58a3cf9c/photon.h#L82"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/PhotonLibOS"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "coroutine-runtime",
        "async-io"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "linux",
        "macos"
      ],
      "callable_entrypoint": "photon::init",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/PhotonLibOS",
    "stargazers_count": 1262,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/PhotonLibOS",
    "repo_node_id": "R_kgDOHdKNWQ",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
