# gstack

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[garrytan/gstack](https://github.com/garrytan/gstack)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 146436 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:10.358673Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:03.692480Z |

## 中文

gstack 为 Claude Code 和 Codex CLI 提供开发技能，可从需求生成设计文档、审查分支差异并准备附带测试记录的拉取请求。

智能体可用 `/review` 检查未提交的代码和测试，按严重程度列出问题、文件位置、已修复项和待决定项。

### 主要功能

`/office-hours` 逐项追问需求并比较方案。`/review` 会修复有证据的错误，遇到设计取舍时询问用户。`/gstack-ship` 运行测试，在拉取请求中说明检查结果和回退方法。

### 环境要求

使用已安装 gstack 的编程智能体，在有改动的 Git 工作目录中审查。Claude Code 用斜杠触发技能，Codex CLI 使用 `$` 前缀。

### 使用限制

`/review` 可以改写工作区文件，但不会提交或推送。`/gstack-ship` 会推送并创建拉取请求，只做审查时请停在 `/review`。

### 开始使用

在 Claude Code 中输入 `Install gstack from https://github.com/garrytan/gstack`。打开订单列表分页改动，调用 `/review`。上游示例中，报告定位到第 1 页跳过最新 20 条订单的偏移量错误，还指出测试缺少关键断言。

### 收录与来源

[2026-12-29 · Commit 31a43f6](https://github.com/garrytan/gstack/commit/31a43f67d7315a49919bb3896ba84ff6ba866775) · 更新了 1.116.2.0 版 README 中的技能大小和发布检查说明。

[GitHub API](https://api.github.com/repos/garrytan/gstack) 在 2026-12-30T04:01:03.692480Z 记录了 146436 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。

[README](https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/README.md) · [review/SKILL.md](https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/review/SKILL.md) · [SKILL.md](https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/SKILL.md)

## English

gstack gives Claude Code and Codex CLI skills to turn ideas into design documents, review branch diffs and prepare pull requests with test evidence.

An agent can use `/review` to inspect uncommitted code and tests, then report severity, file locations, fixes and unresolved decisions.

### Features

`/office-hours` asks questions and compares design options. `/review` fixes demonstrated bugs and asks about design choices. `/gstack-ship` runs tests and documents checks and rollback steps in the pull request.

### Requirements

Use a coding agent with gstack installed in a Git working directory with changes. Claude Code uses slash commands and Codex CLI uses the `$` prefix.

### Limitations

`/review` can edit working files without committing or pushing. Stop after the review if that is all you need. `/gstack-ship` pushes changes and opens a pull request.

### Getting started

In Claude Code, enter `Install gstack from https://github.com/garrytan/gstack`. Open an order pagination change and invoke `/review`. In the upstream example, the report locates an offset bug that skips the newest 20 orders on page one and flags missing test assertions.

### Review and sources

[2026-12-29 · Commit 31a43f6](https://github.com/garrytan/gstack/commit/31a43f67d7315a49919bb3896ba84ff6ba866775) · Updated the README for 1.116.2.0 with skill sizes and release checks.

The [GitHub API](https://api.github.com/repos/garrytan/gstack) snapshot at 2026-12-30T04:01:03.692480Z recorded 146436 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/README.md) · [review/SKILL.md](https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/review/SKILL.md) · [SKILL.md](https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/SKILL.md)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:10.358673Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gstack",
    "name": "gstack",
    "repository": "garrytan/gstack",
    "repo_node_id": "R_kgDORkolAw",
    "category": "development",
    "summary": {
      "zh-CN": "gstack 为 Claude Code 和 Codex CLI 提供开发技能，可从需求生成设计文档、审查分支差异并准备附带测试记录的拉取请求。",
      "en": "gstack gives Claude Code and Codex CLI skills to turn ideas into design documents, review branch diffs and prepare pull requests with test evidence."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:10.358673Z",
        "en": "2026-12-30T04:01:10.358673Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可用 `/review` 检查未提交的代码和测试，按严重程度列出问题、文件位置、已修复项和待决定项。",
        "en": "An agent can use `/review` to inspect uncommitted code and tests, then report severity, file locations, fixes and unresolved decisions."
      },
      "source_url": "https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/review/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-29T23:45:18Z",
        "url": "https://github.com/garrytan/gstack/commit/31a43f67d7315a49919bb3896ba84ff6ba866775",
        "detail": "README for 1.116.2.0: size, release checks, and what the command chec…",
        "reviewed_at": "2026-12-30T04:01:10.358673Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新了 1.116.2.0 版 README 中的技能大小和发布检查说明。",
          "en": "Updated the README for 1.116.2.0 with skill sizes and release checks."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/README.md"
      },
      {
        "title": "review/SKILL.md",
        "url": "https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/review/SKILL.md"
      },
      {
        "title": "SKILL.md",
        "url": "https://github.com/garrytan/gstack/blob/31a43f67d7315a49919bb3896ba84ff6ba866775/SKILL.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/garrytan/gstack"
      },
      {
        "title": "X 发现来源 / X discovery 1",
        "url": "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "design-document-drafting",
        "pre-landing-code-review",
        "regression-test-review",
        "pull-request-preparation"
      ],
      "inputs": [
        "natural-language-prompt",
        "git-diff",
        "source-code"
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
    "full_name": "garrytan/gstack",
    "repo_node_id": "R_kgDORkolAw",
    "stargazers_count": 146436,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:03.692480Z",
    "source_url": "https://api.github.com/repos/garrytan/gstack"
  }
}
```

</details>
