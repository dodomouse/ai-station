# amazon-q-developer-cli

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/amazon-q-developer-cli](https://github.com/aws/amazon-q-developer-cli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1984 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在终端启动 Amazon Q 编程会话，根据项目上下文生成代码改动。

### 主要功能

- 可从[上游文档](https://github.com/aws/amazon-q-developer-cli/blob/15cc8f3cd18c4272925ce1c7053268eedff1ea0a/README.md)了解命令行。
- **输入与输出**　自然语言指令 → 源代码

### 环境要求

示例使用 Rust + Cargo。

### 使用限制

此开源版本只接收关键安全修复。后续 Kiro CLI 是单独的闭源产品。

### 开始使用

1. 参照 [`cargo run --bin chat_cli`](https://github.com/aws/amazon-q-developer-cli/blob/15cc8f3cd18c4272925ce1c7053268eedff1ea0a/README.md#L45) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/amazon-q-developer-cli) 在 2026-12-30T14:29:18Z 记录了 1984 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-16T03:33:46Z · issue](https://github.com/aws/amazon-q-developer-cli/issues/3939)。

本次为文档复核，未安装或运行上游项目。

## English

Start Amazon Q terminal sessions and generate changes from project context.

### Features

- [Upstream reference](https://github.com/aws/amazon-q-developer-cli/blob/15cc8f3cd18c4272925ce1c7053268eedff1ea0a/README.md) · CLI
- **Inputs and outputs**　prompts → code

### Requirements

The example uses Rust + Cargo.

### Limitations

This open-source edition receives only critical security fixes. The successor Kiro CLI is closed source.

### Getting started

1. Open the upstream instructions at [`cargo run --bin chat_cli`](https://github.com/aws/amazon-q-developer-cli/blob/15cc8f3cd18c4272925ce1c7053268eedff1ea0a/README.md#L45) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/amazon-q-developer-cli) recorded 1984 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-16T03:33:46Z](https://github.com/aws/amazon-q-developer-cli/issues/3939).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "amazon-q-developer-cli",
    "name": "amazon-q-developer-cli",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/amazon-q-developer-cli",
    "repo_node_id": "R_kgDOM2AfTA",
    "category": "ai",
    "summary": {
      "zh-CN": "在终端启动 Amazon Q 编程会话，根据项目上下文生成代码改动。",
      "en": "Start Amazon Q terminal sessions and generate changes from project context."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在终端启动 Amazon Q 编程会话，根据项目上下文生成代码改动。上游示例或接入说明见 cargo run --bin chat_cli。",
        "en": "Start Amazon Q terminal sessions and generate changes from project context. See cargo run --bin chat_cli in the upstream reference."
      },
      "source_url": "https://github.com/aws/amazon-q-developer-cli/blob/15cc8f3cd18c4272925ce1c7053268eedff1ea0a/README.md#L45"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/aws/amazon-q-developer-cli/issues/3939",
        "occurred_at": "2026-12-16T03:33:46Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/aws/amazon-q-developer-cli/blob/15cc8f3cd18c4272925ce1c7053268eedff1ea0a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/amazon-q-developer-cli/blob/15cc8f3cd18c4272925ce1c7053268eedff1ea0a/README.md#L45"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/amazon-q-developer-cli"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "start-amazon-q-terminal-sessions-generate-changes-project-context",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "linux",
        "macos"
      ],
      "constraints": [],
      "callable_entrypoint": "cargo run --bin chat_cli"
    }
  },
  "snapshot": {
    "full_name": "aws/amazon-q-developer-cli",
    "repo_node_id": "R_kgDOM2AfTA",
    "stargazers_count": 1984,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/amazon-q-developer-cli"
  }
}
```

</details>
