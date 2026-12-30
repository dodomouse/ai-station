# stdexec

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/stdexec](https://github.com/NVIDIA/stdexec)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2524 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用发送器组合多个异步任务，在调度器上并发执行并等待全部结果。

### 环境要求

示例环境为 C++20, STDEXEC::stdexec。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/stdexec/blob/0a7b8bafc95324060417811edca84be4d630f941/README.md)。

### 使用限制

示例中的任务需要指定调度器并启动执行，构造发送器本身不会运行任务。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/stdexec/blob/0a7b8bafc95324060417811edca84be4d630f941/README.md#L49)，按示例准备输入和参数。入口为 `ex::when_all`。
2. 给三个发送器传入不同初值，检查所有分支是否都完成。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/stdexec)于 2026-12-30T14:29:20Z 记录 2524 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/stdexec/commit/0a7b8bafc95324060417811edca84be4d630f941)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compose asynchronous senders and join work running concurrently on a scheduler.

### Requirements

The example uses C++20, STDEXEC::stdexec. See the [project guide at the reviewed revision](https://github.com/NVIDIA/stdexec/blob/0a7b8bafc95324060417811edca84be4d630f941/README.md) for setup details.

### Limitations

Choose a scheduler and start execution. Constructing a sender alone does not run the task.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/stdexec/blob/0a7b8bafc95324060417811edca84be4d630f941/README.md#L49) to prepare the inputs and arguments for `ex::when_all`.
2. Give three senders different initial values and check completion of all branches.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/stdexec) snapshot at 2026-12-30T14:29:20Z recorded 2524 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/stdexec/commit/0a7b8bafc95324060417811edca84be4d630f941) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "stdexec",
    "name": "stdexec",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/stdexec",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNjYxODg0MTk=",
    "category": "development",
    "summary": {
      "zh-CN": "用发送器组合多个异步任务，在调度器上并发执行并等待全部结果。",
      "en": "Compose asynchronous senders and join work running concurrently on a scheduler."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用发送器组合多个异步任务，在调度器上并发执行并等待全部结果。",
        "en": "Compose asynchronous senders and join work running concurrently on a scheduler."
      },
      "source_url": "https://github.com/NVIDIA/stdexec/blob/0a7b8bafc95324060417811edca84be4d630f941/README.md#L49"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/stdexec/commit/0a7b8bafc95324060417811edca84be4d630f941",
        "occurred_at": "2026-12-30T02:46:39Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVIDIA/stdexec/blob/0a7b8bafc95324060417811edca84be4d630f941/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/stdexec/blob/0a7b8bafc95324060417811edca84be4d630f941/README.md#L49"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/stdexec"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "asynchronous-execution",
        "task-composition"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "ex::when_all",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/stdexec",
    "stargazers_count": 2524,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/stdexec",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNjYxODg0MTk=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
