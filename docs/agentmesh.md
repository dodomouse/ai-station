# agentmesh

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/agentmesh](https://github.com/google/agentmesh)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2017 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

给智能体建立私有网络，发布和发现其他节点提供的工具与模型。

### 主要功能

- 可从[上游文档](https://github.com/google/agentmesh/blob/515f5e0c0106388af2cc352acefb1e552c955e37/README.md)了解命令行。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 macOS + Homebrew。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`brew install agentmesh`](https://github.com/google/agentmesh/blob/515f5e0c0106388af2cc352acefb1e552c955e37/README.md#L42) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/agentmesh) 在 2026-12-30T14:30:46Z 记录了 2017 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T11:56:26Z · commit](https://github.com/google/agentmesh/commit/515f5e0c0106388af2cc352acefb1e552c955e37)。

本次为文档复核，未安装或运行上游项目。

## English

Network agents privately and discover tools and models published by peers.

### Features

- [Upstream reference](https://github.com/google/agentmesh/blob/515f5e0c0106388af2cc352acefb1e552c955e37/README.md) · CLI
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses macOS + Homebrew.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`brew install agentmesh`](https://github.com/google/agentmesh/blob/515f5e0c0106388af2cc352acefb1e552c955e37/README.md#L42) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/agentmesh) recorded 2017 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T11:56:26Z](https://github.com/google/agentmesh/commit/515f5e0c0106388af2cc352acefb1e552c955e37).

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
    "id": "agentmesh",
    "name": "agentmesh",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/agentmesh",
    "repo_node_id": "R_kgDOSIvpyg",
    "category": "ai",
    "summary": {
      "zh-CN": "给智能体建立私有网络，发布和发现其他节点提供的工具与模型。",
      "en": "Network agents privately and discover tools and models published by peers."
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
        "zh-CN": "给智能体建立私有网络，发布和发现其他节点提供的工具与模型。上游示例或接入说明见 brew install agentmesh。",
        "en": "Network agents privately and discover tools and models published by peers. See brew install agentmesh in the upstream reference."
      },
      "source_url": "https://github.com/google/agentmesh/blob/515f5e0c0106388af2cc352acefb1e552c955e37/README.md#L42"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/agentmesh/commit/515f5e0c0106388af2cc352acefb1e552c955e37",
        "occurred_at": "2026-12-30T11:56:26Z",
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
        "url": "https://github.com/google/agentmesh/blob/515f5e0c0106388af2cc352acefb1e552c955e37/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/agentmesh/blob/515f5e0c0106388af2cc352acefb1e552c955e37/README.md#L42"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/agentmesh"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "network-agents-privately-discover-tools-models-published-by-peers",
        "agent-workflow-execution"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "macos"
      ],
      "constraints": [],
      "callable_entrypoint": "brew install agentmesh"
    }
  },
  "snapshot": {
    "full_name": "google/agentmesh",
    "repo_node_id": "R_kgDOSIvpyg",
    "stargazers_count": 2017,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/agentmesh"
  }
}
```

</details>
