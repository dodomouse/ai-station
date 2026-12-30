# Qwen-MM-Plugins

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[QwenLM/Qwen-MM-Plugins](https://github.com/QwenLM/Qwen-MM-Plugins)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3261 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

为智能体安装多模态技能，把教程视频整理成带插图的 PDF 笔记。

### 环境要求

示例环境为 Qwen-MM-Plugins, DashScope。安装与配置参见[对应版本的项目说明](https://github.com/QwenLM/Qwen-MM-Plugins/blob/c7f2c01b77dffe99368eb521deb932624186d9aa/README.md)。

### 使用限制

此技能需要 DashScope 访问权限及可读取的视频路径，各插件单独安装。

### 开始使用

1. 打开[上游用法](https://github.com/QwenLM/Qwen-MM-Plugins/blob/c7f2c01b77dffe99368eb521deb932624186d9aa/README.md#L25)，按示例准备输入和参数。入口为 `omni-video2note`。
2. 选择一段短教程，检查导出的 PDF 中截图与操作步骤是否对应。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/QwenLM/Qwen-MM-Plugins)于 2026-12-30T14:29:16Z 记录 3261 Star，达到 1,000 Star 的收录门槛。[2026-12-08 的提交](https://github.com/QwenLM/Qwen-MM-Plugins/commit/c7f2c01b77dffe99368eb521deb932624186d9aa)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Extend an agent with multimodal skills to convert tutorial videos into illustrated PDF notes.

### Requirements

The example uses Qwen-MM-Plugins, DashScope. See the [project guide at the reviewed revision](https://github.com/QwenLM/Qwen-MM-Plugins/blob/c7f2c01b77dffe99368eb521deb932624186d9aa/README.md) for setup details.

### Limitations

This skill needs DashScope access and a readable video path. Install each plugin separately.

### Getting started

1. Follow the [upstream example](https://github.com/QwenLM/Qwen-MM-Plugins/blob/c7f2c01b77dffe99368eb521deb932624186d9aa/README.md#L25) to prepare the inputs and arguments for `omni-video2note`.
2. Use a short tutorial and check that screenshots in the PDF match the written steps.

### Review and sources

The [GitHub API](https://api.github.com/repos/QwenLM/Qwen-MM-Plugins) snapshot at 2026-12-30T14:29:16Z recorded 3261 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-08](https://github.com/QwenLM/Qwen-MM-Plugins/commit/c7f2c01b77dffe99368eb521deb932624186d9aa) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "qwen-mm-plugins",
    "name": "Qwen-MM-Plugins",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "QwenLM/Qwen-MM-Plugins",
    "repo_node_id": "R_kgDOTm9-Lw",
    "category": "ai",
    "summary": {
      "zh-CN": "为智能体安装多模态技能，把教程视频整理成带插图的 PDF 笔记。",
      "en": "Extend an agent with multimodal skills to convert tutorial videos into illustrated PDF notes."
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
        "zh-CN": "为智能体安装多模态技能，把教程视频整理成带插图的 PDF 笔记。",
        "en": "Extend an agent with multimodal skills to convert tutorial videos into illustrated PDF notes."
      },
      "source_url": "https://github.com/QwenLM/Qwen-MM-Plugins/blob/c7f2c01b77dffe99368eb521deb932624186d9aa/README.md#L25"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/QwenLM/Qwen-MM-Plugins/commit/c7f2c01b77dffe99368eb521deb932624186d9aa",
        "occurred_at": "2026-12-08T10:09:49Z",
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
        "url": "https://github.com/QwenLM/Qwen-MM-Plugins/blob/c7f2c01b77dffe99368eb521deb932624186d9aa/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/QwenLM/Qwen-MM-Plugins/blob/c7f2c01b77dffe99368eb521deb932624186d9aa/README.md#L25"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/QwenLM/Qwen-MM-Plugins"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "mcp-server"
      ],
      "capabilities": [
        "video-understanding",
        "illustrated-notes"
      ],
      "inputs": [
        "video"
      ],
      "outputs": [
        "pdf-document"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "omni-video2note",
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "QwenLM/Qwen-MM-Plugins",
    "stargazers_count": 3261,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/QwenLM/Qwen-MM-Plugins",
    "repo_node_id": "R_kgDOTm9-Lw",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
