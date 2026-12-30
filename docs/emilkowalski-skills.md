# Emil Kowalski’s Skills for Designers and Engineers

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[emilkowalski/skills](https://github.com/emilkowalski/skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 69241 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:00.656482Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:53.972859Z |

## 中文

Emil Kowalski 的 UI 设计技能让编程智能体审查组件和代码差异中的动效，判断是否通过、定位掉帧或中断跳变，并为全站动画编写修复计划。

给智能体一段弹窗的进出场代码，它可以检查缓动曲线和时长，判断用户在动画中途关闭弹窗时是否会出现跳变。

### 主要功能

`emil-design-eng` 帮助选择新组件的动效。`improve-animations` 支持审查、全局排查、查找动效机会、移除多余动画、中断测试和性能诊断。`choreograph` 协调多个元素的先后顺序。

### 环境要求

需要能加载技能的编程智能体及目标组件源码。通用安装命令为 `npx skills@latest add emilkowalski/skills`。示例使用 Claude Code 插件安装方式，命令带 `emil:` 前缀。

### 使用限制

`review` 只给审查结论，不改代码。`audit` 仅向 `plans/` 写入计划。`interrupt` 会修改实现，使用前先确认修改范围。

### 开始使用

在 Claude Code 中依次输入 `/plugin marketplace add emilkowalski/skills` 和 `/plugin install emil@emilkowalski`。提供弹窗组件的 diff，调用 `/emil:improve-animations review`，查看审查理由和最终的 Block 或 Approve 结论。

### 收录与来源

[2026-12-26 · Commit 3ee2f06](https://github.com/emilkowalski/skills/commit/3ee2f065beba5b627beba0217d79d17b9c2a8423) · 合并了来自 readme-no-changelog 分支的 PR #82。

[GitHub API](https://api.github.com/repos/emilkowalski/skills) 在 2026-12-30T04:00:53.972859Z 记录了 69241 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。

[README](https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/README.md) · [skills/improve-animations/SKILL.md](https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/improve-animations/SKILL.md) · [skills/choreograph/SKILL.md](https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/choreograph/SKILL.md)

## English

Emil Kowalski’s UI skills help coding agents review motion in components and diffs, issue a Block or Approve verdict, diagnose dropped frames or interrupted transitions and plan fixes across an app.

Given dialog enter and exit code, an agent can inspect easing and duration and investigate jumps when a user closes the dialog halfway through a transition.

### Features

Use `emil-design-eng` for new components. `improve-animations` covers review, audits, opportunities for motion, removal, interruption tests and performance diagnosis. `choreograph` coordinates timing across elements.

### Requirements

Use a skill-capable coding agent with access to the component source. The general installer is `npx skills@latest add emilkowalski/skills`. The example uses the Claude Code plugin installation and its `emil:` prefix.

### Limitations

`review` leaves the code unchanged. `audit` writes plans only under `plans/`. Confirm the scope before using `interrupt` because it edits the implementation.

### Getting started

In Claude Code, enter `/plugin marketplace add emilkowalski/skills` followed by `/plugin install emil@emilkowalski`. Supply a dialog diff and invoke `/emil:improve-animations review`. Read the findings and the final Block or Approve verdict.

### Review and sources

[2026-12-26 · Commit 3ee2f06](https://github.com/emilkowalski/skills/commit/3ee2f065beba5b627beba0217d79d17b9c2a8423) · Merged PR #82 from the readme-no-changelog branch.

The [GitHub API](https://api.github.com/repos/emilkowalski/skills) snapshot at 2026-12-30T04:00:53.972859Z recorded 69241 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/README.md) · [skills/improve-animations/SKILL.md](https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/improve-animations/SKILL.md) · [skills/choreograph/SKILL.md](https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/choreograph/SKILL.md)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:00.656482Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "emilkowalski-skills",
    "name": "Emil Kowalski’s Skills for Designers and Engineers",
    "repository": "emilkowalski/skills",
    "repo_node_id": "R_kgDORogeyA",
    "category": "development",
    "summary": {
      "zh-CN": "Emil Kowalski 的 UI 设计技能让编程智能体审查组件和代码差异中的动效，判断是否通过、定位掉帧或中断跳变，并为全站动画编写修复计划。",
      "en": "Emil Kowalski’s UI skills help coding agents review motion in components and diffs, issue a Block or Approve verdict, diagnose dropped frames or interrupted transitions and plan fixes across an app."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:00.656482Z",
        "en": "2026-12-30T04:01:00.656482Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "给智能体一段弹窗的进出场代码，它可以检查缓动曲线和时长，判断用户在动画中途关闭弹窗时是否会出现跳变。",
        "en": "Given dialog enter and exit code, an agent can inspect easing and duration and investigate jumps when a user closes the dialog halfway through a transition."
      },
      "source_url": "https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/improve-animations/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-26T23:32:29Z",
        "url": "https://github.com/emilkowalski/skills/commit/3ee2f065beba5b627beba0217d79d17b9c2a8423",
        "detail": "Merge pull request #82 from emilkowalski/readme-no-changelog",
        "reviewed_at": "2026-12-30T04:01:00.656482Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并了来自 readme-no-changelog 分支的 PR #82。",
          "en": "Merged PR #82 from the readme-no-changelog branch."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/README.md"
      },
      {
        "title": "skills/improve-animations/SKILL.md",
        "url": "https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/improve-animations/SKILL.md"
      },
      {
        "title": "skills/choreograph/SKILL.md",
        "url": "https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/choreograph/SKILL.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/emilkowalski/skills"
      },
      {
        "title": "X 发现来源 / X discovery 1",
        "url": "https://x.com/home"
      }
    ],
    "x_sources": [
      "https://x.com/home"
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "ui-motion-review",
        "animation-interruption-testing",
        "animation-performance-audit",
        "gesture-design"
      ],
      "inputs": [
        "source-code",
        "git-diff",
        "html-css",
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "markdown",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "emilkowalski/skills",
    "repo_node_id": "R_kgDORogeyA",
    "stargazers_count": 69241,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:53.972859Z",
    "source_url": "https://api.github.com/repos/emilkowalski/skills"
  }
}
```

</details>
