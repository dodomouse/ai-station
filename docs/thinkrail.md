# ThinkRail

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[thinkrail/thinkrail](https://github.com/thinkrail/thinkrail)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development tools |
| 状态 / Status | 已收录 / Included |
| Star | 8661 |
| 许可证 / License | Apache-2.0 |
| 评估时间 / Evaluated at | 2026-12-30T02:54:04Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T02:51:25.737048+00:00 |

## 中文

在独立 Git 工作区并行运行 pi 编码任务，对照 SPEC.md 和代码差异审查智能体的改动。

### 用途与功能

- 在桌面应用或浏览器中并排查看 pi 对话、工具调用、终端和文件差异。每个独立工作区使用自己的分支和目录，也可以接入已有 worktree。
- 用 `spec_search` 查找相关规格，或在命令面板中输入 `#` 和问题，跳转到对应的 `SPEC.md` 段落。智能体可随代码改动维护这些文件。
- 在项目对话中输入 `/skill:reviewing-a-pr` 并选择拉取请求，获取审查摘要和评论草稿。用户确认文案后，工具才会通过本机 GitHub CLI 发布。

### 环境与限制

系统路径中需有 Git，并需登录 JetBrains AI 或配置 pi 支持的模型提供商。桌面版支持 macOS 14 及以上、Windows x64 和 Linux x64 或 ARM64。Linux 桌面安装还要求 Ubuntu 24.04 或更新版本、glibc 2.38 及以上、GTK 3 和 WebKitGTK 4.1 等依赖。

选择直接在项目目录中工作时，智能体会修改该目录的文件。仓库声明的 MCP 服务须经批准才能启用。

### 开始使用

按[官方 README](https://github.com/thinkrail/thinkrail/blob/b4e666aede90871c673cd7bc0fd9453296a72ee0/README.md)安装 CLI，将 `thinkrail ~/code/my-repo` 中的路径换成已有 Git 仓库，运行后在浏览器连接模型。从已有工作区发起一个小任务，例如根据规格补一条边界测试。检查测试输出和文件差异，再决定保留哪些改动。

### 收录与来源

2026-11-17 的 [GitHub 月榜](https://github.com/trending/typescript?since=monthly)记录新增 7,833 Star，仅作发现线索。 原仓 `JetBrains/thinkrail` 与现仓的 GitHub 节点 ID 一致。

[GitHub 仓库数据](https://api.github.com/repos/thinkrail/thinkrail)于 2026-12-30 记录 8,661 Star，达到1,000 Star 的总量门槛。在[2026-12-29 的提交](https://github.com/thinkrail/thinkrail/commit/b4e666aede90871c673cd7bc0fd9453296a72ee0)中，README 恢复使用旧仓名加载 Star 历史徽章，保留指向新仓库的图表链接。此次更新仅涉及文档。

本次核对了官方文档和提交记录，未安装或运行上游项目。许可沿用历史记录。

## English

Run pi coding tasks in parallel Git worktrees and review the resulting diffs against linked SPEC.md files.

### Uses and features

- Inspect pi conversations, tool calls, terminals and file diffs side by side on desktop or in a browser. Each isolated workspace has a branch and directory. You can also attach existing worktrees.
- Use `spec_search` or type `#` and a question in the command palette to find a relevant `SPEC.md` section. The agent can maintain these files alongside code changes.
- Enter `/skill:reviewing-a-pr` in project chat and select a pull request to get a review brief and draft feedback. Posting through the local GitHub CLI requires your confirmation of the text.

### Requirements and limits

Git must be on your PATH. Sign in with JetBrains AI or configure a provider supported by pi. Desktop builds support macOS 14 or later, Windows x64 and Linux x64 or ARM64. Linux desktop requirements include Ubuntu 24.04 or newer, glibc 2.38 or later, GTK 3 and WebKitGTK 4.1.

Working directly in the project folder lets the agent edit files there. Repository-defined MCP servers stay disabled until you approve them.

### Getting started

Install the CLI following the [README](https://github.com/thinkrail/thinkrail/blob/b4e666aede90871c673cd7bc0fd9453296a72ee0/README.md). Run `thinkrail ~/code/my-repo` with the path to your Git repository and connect a provider in the browser. In an existing workspace, ask pi to add a boundary test from a specification. Inspect the test output and diff before deciding what to keep.

### Review and provenance

The [monthly GitHub Trending chart](https://github.com/trending/typescript?since=monthly) recorded 7,833 added stars on 2026-11-17. That figure served only as a discovery lead. The GitHub node ID matches the former repository `JetBrains/thinkrail`.

The [GitHub snapshot](https://api.github.com/repos/thinkrail/thinkrail) recorded 8,661 stars on 2026-12-30, meeting the 1,000-star threshold. [Commit on 2026-12-29](https://github.com/thinkrail/thinkrail/commit/b4e666aede90871c673cd7bc0fd9453296a72ee0) — The README restores star history badges using the former repository name while keeping the chart link on the new name. This was a documentation update.

This review covered upstream documentation and commit history. The software was not installed or run. License details come from the earlier review.

## Review evidence

<details>
<summary>可核验快照 / Verifiable snapshot</summary>

```json
{
  "evaluated_at": "2026-12-30T02:54:04Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "thinkrail",
    "name": "ThinkRail",
    "repository": "thinkrail/thinkrail",
    "repo_node_id": "R_kgDOTRU_yQ",
    "category": "development",
    "summary": {
      "zh-CN": "在独立 Git 工作区并行运行 pi 编码任务，对照 SPEC.md 和代码差异审查智能体的改动。",
      "en": "Run pi coding tasks in parallel Git worktrees and review the resulting diffs against linked SPEC.md files."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T02:54:04Z",
        "en": "2026-12-30T02:54:04Z"
      },
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "Apache-2.0",
      "osi_approved": true,
      "source_url": "https://github.com/JetBrains/thinkrail/blob/10319b4ad8fc5f75dafd730d84b4a8a9e83f9959/LICENSE",
      "license_sha256": "8634c6a81dfa39860c8a9e508b3dcd8255b242a2c080f3ce59e29afd5f300579",
      "source_commit": "10319b4ad8fc5f75dafd730d84b4a8a9e83f9959",
      "reviewed_at": "2026-11-17T04:07:37.954529+00:00",
      "evidence_pinned_at": "2026-11-17T04:07:37.954529+00:00",
      "evidence_status": "hash_matched",
      "scope_note": "Applies to repository code and documentation; external models, services, data and assets retain their own terms."
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/thinkrail/thinkrail/commit/b4e666aede90871c673cd7bc0fd9453296a72ee0",
        "occurred_at": "2026-12-29T17:40:05Z",
        "reviewed_at": "2026-12-30T02:54:04Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "README 恢复使用旧仓名加载 Star 历史徽章，保留指向新仓库的图表链接。此次更新仅涉及文档。",
          "en": "The README restores star history badges using the former repository name while keeping the chart link on the new name. This was a documentation update."
        },
        "reviewed_files": [
          "README.md"
        ]
      }
    ],
    "sources": [
      {
        "url": "https://api.github.com/repos/thinkrail/thinkrail",
        "accessed_at": "2026-12-30T02:51:25.737048+00:00"
      },
      {
        "url": "https://github.com/thinkrail/thinkrail/blob/b4e666aede90871c673cd7bc0fd9453296a72ee0/README.md",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/thinkrail/thinkrail/commit/b4e666aede90871c673cd7bc0fd9453296a72ee0",
        "accessed_at": "2026-12-30T02:54:04Z"
      }
    ],
    "discovery": {
      "kind": "github_trending",
      "period": "monthly",
      "observed_date": "2026-11-17",
      "stars_gained": 7833,
      "source_url": "https://github.com/trending/typescript?since=monthly",
      "selection_threshold": 1000,
      "ranking_scope": "Selected GitHub Trending language and overall charts; not a global growth ranking."
    },
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "cli",
        "desktop-app",
        "web-ui",
        "agent-skill"
      ],
      "capabilities": [
        "git-worktree-management",
        "parallel-coding-agents",
        "diff-review",
        "specification-search",
        "pull-request-review"
      ],
      "inputs": [
        "source-code",
        "natural-language-prompt",
        "markdown",
        "git-diff"
      ],
      "outputs": [
        "source-code",
        "git-diff",
        "markdown",
        "text"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows",
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": "thinkrail ~/code/my-repo"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 thinkrail 打开 Git 项目后，可让 pi 按规格修改代码，在独立工作区核对文件差异，或让审查技能生成拉取请求审查草稿。",
        "en": "Open a Git project with thinkrail, ask pi to implement a specification, and inspect the diff in its worktree. The review skill can also draft pull request feedback."
      },
      "source_url": "https://github.com/thinkrail/thinkrail/blob/b4e666aede90871c673cd7bc0fd9453296a72ee0/README.md"
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOTRU_yQ",
    "full_name": "thinkrail/thinkrail",
    "stargazers_count": 8661,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "Apache-2.0",
    "license_sha256": "8634c6a81dfa39860c8a9e508b3dcd8255b242a2c080f3ce59e29afd5f300579",
    "last_success_at": "2026-12-30T02:51:25.737048+00:00",
    "default_branch": "main",
    "default_branch_sha": "b4e666aede90871c673cd7bc0fd9453296a72ee0",
    "source_url": "https://api.github.com/repos/thinkrail/thinkrail",
    "api_license_spdx": "Apache-2.0"
  },
  "review_history": [
    {
      "evaluated_at": "2026-11-17T04:07:37.954529+00:00",
      "snapshot": {
        "schema_version": 1,
        "repo_node_id": "R_kgDOTRU_yQ",
        "full_name": "JetBrains/thinkrail",
        "stargazers_count": 8310,
        "archived": false,
        "disabled": false,
        "visibility": "public",
        "license_spdx": "Apache-2.0",
        "license_sha256": "8634c6a81dfa39860c8a9e508b3dcd8255b242a2c080f3ce59e29afd5f300579",
        "last_success_at": "2026-11-17T03:56:39.255037+00:00"
      },
      "activity_evidence": [
        {
          "type": "commit",
          "occurred_at": "2026-11-17T02:00:48Z",
          "reviewed_at": "2026-11-17T04:07:37.954529+00:00",
          "url": "https://github.com/JetBrains/thinkrail/commit/10319b4ad8fc5f75dafd730d84b4a8a9e83f9959",
          "qualifies": true,
          "reason": {
            "zh-CN": "修复提问卡片的焦点可见性，并在用户选择方案后关闭对比浮层。",
            "en": "Keeps question-card focus visible and closes the comparison overlay after an option is chosen."
          },
          "reviewed_files": [
            "thinkrail-extensions/ask-user-question/web/focus.ts",
            "thinkrail-extensions/ask-user-question/web/CompareOverlay.tsx"
          ]
        }
      ],
      "sources": [
        {
          "url": "https://github.com/JetBrains/thinkrail",
          "accessed_at": "2026-11-17T04:07:37.954529+00:00"
        },
        {
          "url": "https://github.com/JetBrains/thinkrail/blob/10319b4ad8fc5f75dafd730d84b4a8a9e83f9959/README.md",
          "accessed_at": "2026-11-17T04:07:37.954529+00:00"
        },
        {
          "url": "https://github.com/JetBrains/thinkrail/blob/10319b4ad8fc5f75dafd730d84b4a8a9e83f9959/LICENSE",
          "accessed_at": "2026-11-17T04:07:37.954529+00:00"
        },
        {
          "url": "https://github.com/JetBrains/thinkrail/commit/10319b4ad8fc5f75dafd730d84b4a8a9e83f9959",
          "accessed_at": "2026-11-17T04:07:37.954529+00:00"
        }
      ],
      "quality_review": {
        "zh-CN": "适合需要同时查看智能体过程、项目意图和代码变更的开发者。",
        "en": "Useful for developers who want to inspect agent work, project intent and code changes together.",
        "verification_level": "docs"
      }
    }
  ]
}
```

</details>
