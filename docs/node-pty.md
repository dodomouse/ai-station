# node-pty

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/node-pty](https://github.com/microsoft/node-pty)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 终端与 Shell / Terminal and shell |
| 状态 / Status | 已收录 / Included |
| Star | 2076 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

在 Node.js 程序中启动伪终端，收发交互式进程的输入输出。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/node-pty/blob/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da/README.md)了解JS/TS接口。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Node.js + node-pty。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`forkpty(3)`](https://github.com/microsoft/node-pty/blob/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da/README.md#L5) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/node-pty) 在 2026-12-30T14:30:51Z 记录了 2076 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-11T00:40:39Z · commit](https://github.com/microsoft/node-pty/commit/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da)。

本次为文档复核，未安装或运行上游项目。

## English

Spawn pseudoterminals in Node.js and exchange input and output with interactive processes.

### Features

- [Upstream reference](https://github.com/microsoft/node-pty/blob/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da/README.md) · JS/TS SDK
- **Inputs and outputs**　text → text

### Requirements

The example uses Node.js + node-pty.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`forkpty(3)`](https://github.com/microsoft/node-pty/blob/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da/README.md#L5) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/node-pty) recorded 2076 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-11T00:40:39Z](https://github.com/microsoft/node-pty/commit/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "node-pty",
    "name": "node-pty",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/node-pty",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTMyMTE5Mg==",
    "category": "terminal",
    "summary": {
      "zh-CN": "在 Node.js 程序中启动伪终端，收发交互式进程的输入输出。",
      "en": "Spawn pseudoterminals in Node.js and exchange input and output with interactive processes."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 Node.js 程序中启动伪终端，收发交互式进程的输入输出。上游示例或接入说明见 forkpty(3)。",
        "en": "Spawn pseudoterminals in Node.js and exchange input and output with interactive processes. See forkpty(3) in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/node-pty/blob/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da/README.md#L5"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/node-pty/commit/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da",
        "occurred_at": "2026-12-11T00:40:39Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/node-pty/blob/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/node-pty/blob/5727cd4fa21a94f6fd73a8e7e22b21bfce83d2da/README.md#L5"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/node-pty"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "spawn-pseudoterminals-node-js-exchange-input-output-interactive-processes",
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
    "full_name": "microsoft/node-pty",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTMyMTE5Mg==",
    "stargazers_count": 2076,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/node-pty"
  }
}
```

</details>
