# skill-recorder

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/skill-recorder](https://github.com/microsoft/skill-recorder)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6066 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

录制屏幕操作并分析步骤，将工作流程整理成可编辑的技能文件。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/skill-recorder/blob/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8/README.md)了解桌面应用。
- **输入与输出**　视频 → Markdown

### 环境要求

示例使用 macOS 或 Windows 11 与 Copilot SDK。

### 使用限制

录屏和导入文件可能包含敏感信息，较大的导入也会增加内存占用。

### 开始使用

1. 参照 [`SKILL.md`](https://github.com/microsoft/skill-recorder/blob/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8/README.md#L18) 核对所需文件和配置。
2. 用不含敏感信息的演示录屏创建技能，导出前检查生成的步骤和前置信息。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/skill-recorder) 在 2026-12-30T14:29:26Z 记录了 6066 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-23T08:17:57Z · commit](https://github.com/microsoft/skill-recorder/commit/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8)。

本次为文档复核，未安装或运行上游项目。

## English

Record on-screen actions and turn demonstrated workflows into editable skill files.

### Features

- [Upstream reference](https://github.com/microsoft/skill-recorder/blob/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8/README.md) · desktop app
- **Inputs and outputs**　video → Markdown

### Requirements

The example uses macOS or Windows 11 with Copilot SDK.

### Limitations

Recordings may contain sensitive data. Large imports also increase memory use.

### Getting started

1. Open the upstream instructions at [`SKILL.md`](https://github.com/microsoft/skill-recorder/blob/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8/README.md#L18) and check the settings for that revision.
2. Create a skill from a nonsensitive recording and review steps and front matter before export.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/skill-recorder) recorded 6066 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-23T08:17:57Z](https://github.com/microsoft/skill-recorder/commit/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "skill-recorder",
    "name": "skill-recorder",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/skill-recorder",
    "repo_node_id": "R_kgDOTndUqw",
    "category": "ai",
    "summary": {
      "zh-CN": "录制屏幕操作并分析步骤，将工作流程整理成可编辑的技能文件。",
      "en": "Record on-screen actions and turn demonstrated workflows into editable skill files."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "录制屏幕操作并分析步骤，将工作流程整理成可编辑的技能文件。上游示例或接入说明见 SKILL.md。",
        "en": "Record on-screen actions and turn demonstrated workflows into editable skill files. See SKILL.md in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/skill-recorder/blob/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8/README.md#L18"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/skill-recorder/commit/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8",
        "occurred_at": "2026-11-23T08:17:57Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/skill-recorder/blob/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/skill-recorder/blob/f4f9e2b6ac58f71da8e2bbd9fde34e65390a7ae8/README.md#L18"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/skill-recorder"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "desktop-app"
      ],
      "capabilities": [
        "record-screen-actions-turn-demonstrated-workflows-editable-skill-files",
        "agent-skill-integration"
      ],
      "inputs": [
        "video"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "macos",
        "windows"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/skill-recorder",
    "repo_node_id": "R_kgDOTndUqw",
    "stargazers_count": 6066,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/skill-recorder"
  }
}
```

</details>
