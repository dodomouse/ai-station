# flowgram.ai

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[bytedance/flowgram.ai](https://github.com/bytedance/flowgram.ai)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 8664 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

搭建可视化工作流编辑器，用节点、端口和连线表示智能体工具的调用关系。

### 环境要求

示例环境为 Node.js, npm。安装与配置参见[对应版本的项目说明](https://github.com/bytedance/flowgram.ai/blob/6b7c2ee0c457ea951b95777a67d316f0fdfb127f/README.md)。

### 使用限制

创建命令只生成工程，还要进入示例目录安装依赖并运行 npm start。

### 开始使用

1. 打开[上游用法](https://github.com/bytedance/flowgram.ai/blob/6b7c2ee0c457ea951b95777a67d316f0fdfb127f/README.md#L67)，按示例准备输入和参数。入口为 `npx @flowgram.ai/create-app@latest`。
2. 从两个节点开始，让前一节点的输出传给后一节点，检查参数映射。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/bytedance/flowgram.ai)于 2026-12-30T14:29:12Z 记录 8664 Star，达到 1,000 Star 的收录门槛。[2026-12-15 的提交](https://github.com/bytedance/flowgram.ai/commit/6b7c2ee0c457ea951b95777a67d316f0fdfb127f)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Build visual workflow editors with nodes, ports and edges to represent agent tool calls.

### Requirements

The example uses Node.js, npm. See the [project guide at the reviewed revision](https://github.com/bytedance/flowgram.ai/blob/6b7c2ee0c457ea951b95777a67d316f0fdfb127f/README.md) for setup details.

### Limitations

Scaffolding only creates the project. Install dependencies and run npm start in the generated directory.

### Getting started

1. Follow the [upstream example](https://github.com/bytedance/flowgram.ai/blob/6b7c2ee0c457ea951b95777a67d316f0fdfb127f/README.md#L67) to prepare the inputs and arguments for `npx @flowgram.ai/create-app@latest`.
2. Start with two nodes. Pass the first output to the second node and check the parameter mapping.

### Review and sources

The [GitHub API](https://api.github.com/repos/bytedance/flowgram.ai) snapshot at 2026-12-30T14:29:12Z recorded 8664 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-15](https://github.com/bytedance/flowgram.ai/commit/6b7c2ee0c457ea951b95777a67d316f0fdfb127f) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "flowgram-ai",
    "name": "flowgram.ai",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "bytedance/flowgram.ai",
    "repo_node_id": "R_kgDON6smvA",
    "category": "automation",
    "summary": {
      "zh-CN": "搭建可视化工作流编辑器，用节点、端口和连线表示智能体工具的调用关系。",
      "en": "Build visual workflow editors with nodes, ports and edges to represent agent tool calls."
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
        "zh-CN": "搭建可视化工作流编辑器，用节点、端口和连线表示智能体工具的调用关系。",
        "en": "Build visual workflow editors with nodes, ports and edges to represent agent tool calls."
      },
      "source_url": "https://github.com/bytedance/flowgram.ai/blob/6b7c2ee0c457ea951b95777a67d316f0fdfb127f/README.md#L67"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/bytedance/flowgram.ai/commit/6b7c2ee0c457ea951b95777a67d316f0fdfb127f",
        "occurred_at": "2026-12-15T04:13:39Z",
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
        "url": "https://github.com/bytedance/flowgram.ai/blob/6b7c2ee0c457ea951b95777a67d316f0fdfb127f/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/bytedance/flowgram.ai/blob/6b7c2ee0c457ea951b95777a67d316f0fdfb127f/README.md#L67"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/bytedance/flowgram.ai"
      }
    ],
    "ai_profile": {
      "subdomain": "workflow-scheduling-iot",
      "interfaces": [
        "js-ts-sdk",
        "cli"
      ],
      "capabilities": [
        "workflow-editor",
        "node-layout"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "npx @flowgram.ai/create-app@latest",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "bytedance/flowgram.ai",
    "stargazers_count": 8664,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/bytedance/flowgram.ai",
    "repo_node_id": "R_kgDON6smvA",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
