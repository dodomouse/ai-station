# Brainmaxxing

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[poteto/brainmaxxing](https://github.com/poteto/brainmaxxing)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1303 |
| 评估时间 / Evaluated at | 2026-12-31T05:59:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:56:12Z |

## 中文

### 主要功能

将 Claude Code 会话中的纠错记录和工程经验保存为 Markdown 笔记，供后续会话、任务规划和代码评审查阅。

`/reflect` 从当前对话提取值得保留的内容，`/meditate` 检查冲突和过期笔记。启动钩子加载 `brain/index.md`，也可以用 Obsidian 浏览整个目录。

### 环境与限制

需要 Claude Code，附带的钩子使用 Bash。`/ruminate` 会读取过往会话，运行前应确认历史数据范围。共享笔记前检查是否包含密钥、私人信息或只适用于单个任务的决定。

### 开始使用

按 [README](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/README.md) 将 `brain/`、`.agents/skills/` 和 `.claude/hooks/` 合入项目。合并 [钩子配置](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.claude/settings.json) 和 `CLAUDE.md`，保留原有规则。纠正一次项目命令后运行 `/reflect`，检查新笔记和 `brain/index.md`，再在新会话核对能否找回该命令。

[示例与用法](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/reflect/SKILL.md) · [README](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/README.md)

### 收录与来源

发现来源为[@libhhv 的帖子](https://x.com/libhhv/status/2137916304212574469)。[GitHub API](https://api.github.com/repos/poteto/brainmaxxing) 在 2026-12-31T05:56:12Z 记录了 1,303 Star，达到 1,000 Star 门槛。[2026-12-28 · PR](https://github.com/poteto/brainmaxxing/pull/1)在近三个日历月内。PR #1 提议修复会话提取和笔记索引脚本处理特殊输入时的问题，复核时仍未合并。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Save corrections and engineering lessons from Claude Code sessions as Markdown notes for later sessions, planning and code review.

`/reflect` extracts lessons from the current conversation and `/meditate` checks for conflicts and stale notes. A startup hook reads `brain/index.md`. The folder can also be opened in Obsidian.

### Requirements and limitations

Use Claude Code with Bash for the bundled hooks. Check the scope of historical conversations before running `/ruminate`. Review notes for credentials, private details and task-specific decisions before sharing.

### Getting started

Follow the [README](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/README.md) to integrate `brain/`, `.agents/skills/` and `.claude/hooks/`. Merge the [hook configuration](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.claude/settings.json) and `CLAUDE.md` with existing rules. Correct a project command, run `/reflect`, inspect the note and `brain/index.md`, then check recall in a new session.

[Usage reference](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/reflect/SKILL.md) · [README](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/README.md)

### Review and sources

Found through [@libhhv’s post](https://x.com/libhhv/status/2137916304212574469). The [GitHub API](https://api.github.com/repos/poteto/brainmaxxing) reported 1,303 stars at 2026-12-31T05:56:12Z, meeting the 1,000-star threshold. The [pull request on 2026-12-28](https://github.com/poteto/brainmaxxing/pull/1) falls within the three-month review window. PR #1 proposed fixes for edge cases in conversation extraction and indexing. It was open at review time. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:59:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "brainmaxxing",
    "name": "Brainmaxxing",
    "repository": "poteto/brainmaxxing",
    "repo_node_id": "R_kgDORaHGhA",
    "category": "ai",
    "summary": {
      "zh-CN": "将 Claude Code 会话中的纠错记录和工程经验保存为 Markdown 笔记，供后续会话、任务规划和代码评审查阅。",
      "en": "Save corrections and engineering lessons from Claude Code sessions as Markdown notes for later sessions, planning and code review."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:59:36Z",
        "en": "2026-12-31T05:59:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "`/reflect` 从当前对话提取值得保留的内容，`/meditate` 检查冲突和过期笔记。启动钩子加载 `brain/index.md`，也可以用 Obsidian 浏览整个目录。",
        "en": "`/reflect` extracts lessons from the current conversation and `/meditate` checks for conflicts and stale notes. A startup hook reads `brain/index.md`. The folder can also be opened in Obsidian."
      },
      "source_url": "https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/reflect/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/poteto/brainmaxxing/pull/1",
        "occurred_at": "2026-12-28T02:20:09Z",
        "reviewed_at": "2026-12-31T05:59:36Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #1 提议修复会话提取和笔记索引脚本处理特殊输入时的问题，复核时仍未合并。",
          "en": "PR #1 proposed fixes for edge cases in conversation extraction and indexing. It was open at review time."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/README.md"
      },
      {
        "title": ".agents/skills/reflect/SKILL.md",
        "url": "https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/reflect/SKILL.md"
      },
      {
        "title": ".agents/skills/brain/SKILL.md",
        "url": "https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/brain/SKILL.md"
      },
      {
        "title": ".agents/skills/ruminate/SKILL.md",
        "url": "https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/ruminate/SKILL.md"
      },
      {
        "title": ".claude/settings.json",
        "url": "https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.claude/settings.json"
      },
      {
        "title": ".claude/hooks/inject-brain.sh",
        "url": "https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.claude/hooks/inject-brain.sh"
      },
      {
        "title": ".claude/hooks/auto-index-brain.sh",
        "url": "https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.claude/hooks/auto-index-brain.sh"
      },
      {
        "title": "CLAUDE.md",
        "url": "https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/CLAUDE.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/poteto/brainmaxxing"
      },
      {
        "title": "发现来源 / Discovery",
        "url": "https://x.com/libhhv/status/2137916304212574469"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-memory-context",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "agent-memory",
        "session-reflection",
        "knowledge-management",
        "code-review"
      ],
      "inputs": [
        "text",
        "markdown"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "/reflect",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "poteto/brainmaxxing",
    "stargazers_count": 1303,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/poteto/brainmaxxing",
    "repo_node_id": "R_kgDORaHGhA",
    "last_success_at": "2026-12-31T05:56:12Z"
  }
}
```

</details>
