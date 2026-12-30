# ADK for Java

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/adk-java](https://github.com/google/adk-java)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1841 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在 Java 中定义语言模型智能体，集成工具与对话逻辑。

### 主要功能

- 可从[上游文档](https://github.com/google/adk-java/blob/b8c168059c5aaf52fd59817b930313f2f850f2bb/README.md)了解技术资料。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Java + Google ADK。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`import com.google.adk.agents.LlmAgent`](https://github.com/google/adk-java/blob/b8c168059c5aaf52fd59817b930313f2f850f2bb/README.md#L81) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/adk-java) 在 2026-12-30T14:30:46Z 记录了 1841 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T12:40:24Z · commit](https://github.com/google/adk-java/commit/b8c168059c5aaf52fd59817b930313f2f850f2bb)。

本次为文档复核，未安装或运行上游项目。

## English

Define language model agents in Java and integrate tools and conversation logic.

### Features

- [Upstream reference](https://github.com/google/adk-java/blob/b8c168059c5aaf52fd59817b930313f2f850f2bb/README.md) · documentation
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Java + Google ADK.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`import com.google.adk.agents.LlmAgent`](https://github.com/google/adk-java/blob/b8c168059c5aaf52fd59817b930313f2f850f2bb/README.md#L81) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/adk-java) recorded 1841 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T12:40:24Z](https://github.com/google/adk-java/commit/b8c168059c5aaf52fd59817b930313f2f850f2bb).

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
    "id": "adk-java",
    "name": "ADK for Java",
    "aliases": {
      "zh-CN": [],
      "en": [
        "adk-java"
      ]
    },
    "repository": "google/adk-java",
    "repo_node_id": "R_kgDOOk6zaQ",
    "category": "ai",
    "summary": {
      "zh-CN": "在 Java 中定义语言模型智能体，集成工具与对话逻辑。",
      "en": "Define language model agents in Java and integrate tools and conversation logic."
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
        "zh-CN": "在 Java 中定义语言模型智能体，集成工具与对话逻辑。上游示例或接入说明见 import com.google.adk.agents.LlmAgent。",
        "en": "Define language model agents in Java and integrate tools and conversation logic. See import com.google.adk.agents.LlmAgent in the upstream reference."
      },
      "source_url": "https://github.com/google/adk-java/blob/b8c168059c5aaf52fd59817b930313f2f850f2bb/README.md#L81"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/adk-java/commit/b8c168059c5aaf52fd59817b930313f2f850f2bb",
        "occurred_at": "2026-12-30T12:40:24Z",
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
        "url": "https://github.com/google/adk-java/blob/b8c168059c5aaf52fd59817b930313f2f850f2bb/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/adk-java/blob/b8c168059c5aaf52fd59817b930313f2f850f2bb/README.md#L81"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/adk-java"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "define-language-model-agents-java-integrate-tools-conversation-logic",
        "agent-workflow-execution"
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
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/adk-java",
    "repo_node_id": "R_kgDOOk6zaQ",
    "stargazers_count": 1841,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/adk-java"
  }
}
```

</details>
