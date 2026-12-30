# agentscope-java

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[agentscope-ai/agentscope-java](https://github.com/agentscope-ai/agentscope-java)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6767 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

在 Java 服务中创建智能体，以普通调用或流式事件读取模型回复和工具执行过程。

### 环境要求

示例环境为 JDK 17+, AgentScope Java。安装与配置参见[对应版本的项目说明](https://github.com/agentscope-ai/agentscope-java/blob/a8713fc796eebcecbbcfcb3f81ca65323fcc274e/README.md)。

### 使用限制

按请求创建和关闭智能体，跨会话状态需通过 RuntimeContext 区分。

### 开始使用

1. 打开[上游用法](https://github.com/agentscope-ai/agentscope-java/blob/a8713fc796eebcecbbcfcb3f81ca65323fcc274e/README.md#L152)，按示例准备输入和参数。入口为 `agent.call`。
2. 先给智能体一个只读任务，对照工具调用记录检查最终回答。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/agentscope-ai/agentscope-java)于 2026-12-30T14:29:16Z 记录 6767 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/agentscope-ai/agentscope-java/commit/a8713fc796eebcecbbcfcb3f81ca65323fcc274e)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Embed agents in Java services and consume replies and tool activity through calls or streamed events.

### Requirements

The example uses JDK 17+, AgentScope Java. See the [project guide at the reviewed revision](https://github.com/agentscope-ai/agentscope-java/blob/a8713fc796eebcecbbcfcb3f81ca65323fcc274e/README.md) for setup details.

### Limitations

Create and close an agent per request and use RuntimeContext to distinguish sessions.

### Getting started

1. Follow the [upstream example](https://github.com/agentscope-ai/agentscope-java/blob/a8713fc796eebcecbbcfcb3f81ca65323fcc274e/README.md#L152) to prepare the inputs and arguments for `agent.call`.
2. Start with a read-only task and trace the final answer back to the tool calls.

### Review and sources

The [GitHub API](https://api.github.com/repos/agentscope-ai/agentscope-java) snapshot at 2026-12-30T14:29:16Z recorded 6767 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/agentscope-ai/agentscope-java/commit/a8713fc796eebcecbbcfcb3f81ca65323fcc274e) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "agentscope-java",
    "name": "agentscope-java",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "agentscope-ai/agentscope-java",
    "repo_node_id": "R_kgDOP1FeWw",
    "category": "ai",
    "summary": {
      "zh-CN": "在 Java 服务中创建智能体，以普通调用或流式事件读取模型回复和工具执行过程。",
      "en": "Embed agents in Java services and consume replies and tool activity through calls or streamed events."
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
        "zh-CN": "在 Java 服务中创建智能体，以普通调用或流式事件读取模型回复和工具执行过程。",
        "en": "Embed agents in Java services and consume replies and tool activity through calls or streamed events."
      },
      "source_url": "https://github.com/agentscope-ai/agentscope-java/blob/a8713fc796eebcecbbcfcb3f81ca65323fcc274e/README.md#L152"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/agentscope-ai/agentscope-java/commit/a8713fc796eebcecbbcfcb3f81ca65323fcc274e",
        "occurred_at": "2026-12-30T13:49:20Z",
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
        "url": "https://github.com/agentscope-ai/agentscope-java/blob/a8713fc796eebcecbbcfcb3f81ca65323fcc274e/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/agentscope-ai/agentscope-java/blob/a8713fc796eebcecbbcfcb3f81ca65323fcc274e/README.md#L152"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/agentscope-ai/agentscope-java"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "java-agent-runtime",
        "streaming-events"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "agent.call",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "agentscope-ai/agentscope-java",
    "stargazers_count": 6767,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/agentscope-ai/agentscope-java",
    "repo_node_id": "R_kgDOP1FeWw",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
