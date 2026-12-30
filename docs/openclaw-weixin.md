# openclaw-weixin

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/openclaw-weixin](https://github.com/Tencent/openclaw-weixin)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1141 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

把微信消息接入 OpenClaw 网关，让智能体在聊天会话中收发文本和媒体。

### 环境要求

示例环境为 Node.js, OpenClaw, Weixin。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/openclaw-weixin/blob/2560efe620427de3c3ceb4a6a4487fe0bab58ea0/README.md)。

### 使用限制

安装后仍需启用插件、重启网关并完成账号绑定，上游建议 OpenClaw 2026.5.12 或更高版本。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/openclaw-weixin/blob/2560efe620427de3c3ceb4a6a4487fe0bab58ea0/README.md#L43)，按示例准备输入和参数。入口为 `npx -y @tencent-weixin/openclaw-weixin-cli install`。
2. 发送一条测试消息，再追问一次，核对回复与会话上下文。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/openclaw-weixin)于 2026-12-30T14:29:14Z 记录 1141 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/Tencent/openclaw-weixin/commit/2560efe620427de3c3ceb4a6a4487fe0bab58ea0)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Connect Weixin to the OpenClaw gateway so agents can exchange text and media in a chat session.

### Requirements

The example uses Node.js, OpenClaw, Weixin. See the [project guide at the reviewed revision](https://github.com/Tencent/openclaw-weixin/blob/2560efe620427de3c3ceb4a6a4487fe0bab58ea0/README.md) for setup details.

### Limitations

Enable the plugin, restart the gateway and link the account after installation. Upstream recommends OpenClaw 2026.5.12 or newer.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/openclaw-weixin/blob/2560efe620427de3c3ceb4a6a4487fe0bab58ea0/README.md#L43) to prepare the inputs and arguments for `npx -y @tencent-weixin/openclaw-weixin-cli install`.
2. Send a test message and a follow-up, then check the reply against the session context.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/openclaw-weixin) snapshot at 2026-12-30T14:29:14Z recorded 1141 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/Tencent/openclaw-weixin/commit/2560efe620427de3c3ceb4a6a4487fe0bab58ea0) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "openclaw-weixin",
    "name": "openclaw-weixin",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/openclaw-weixin",
    "repo_node_id": "R_kgDORyPHBw",
    "category": "ai",
    "summary": {
      "zh-CN": "把微信消息接入 OpenClaw 网关，让智能体在聊天会话中收发文本和媒体。",
      "en": "Connect Weixin to the OpenClaw gateway so agents can exchange text and media in a chat session."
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
        "zh-CN": "把微信消息接入 OpenClaw 网关，让智能体在聊天会话中收发文本和媒体。",
        "en": "Connect Weixin to the OpenClaw gateway so agents can exchange text and media in a chat session."
      },
      "source_url": "https://github.com/Tencent/openclaw-weixin/blob/2560efe620427de3c3ceb4a6a4487fe0bab58ea0/README.md#L43"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/openclaw-weixin/commit/2560efe620427de3c3ceb4a6a4487fe0bab58ea0",
        "occurred_at": "2026-12-29T14:06:43Z",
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
        "url": "https://github.com/Tencent/openclaw-weixin/blob/2560efe620427de3c3ceb4a6a4487fe0bab58ea0/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/openclaw-weixin/blob/2560efe620427de3c3ceb4a6a4487fe0bab58ea0/README.md#L43"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/openclaw-weixin"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "messaging-channel",
        "weixin-agent-bridge"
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
      "callable_entrypoint": "npx -y @tencent-weixin/openclaw-weixin-cli install",
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent/openclaw-weixin",
    "stargazers_count": 1141,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/openclaw-weixin",
    "repo_node_id": "R_kgDORyPHBw",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
