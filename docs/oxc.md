# Oxc

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[oxc-project/oxc](https://github.com/oxc-project/oxc)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 24088 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:17.980272Z |

## 中文

用 Oxlint 在命令行检查 JS/TS 源码并输出诊断，用 Oxfmt 格式化文件。Rust 工具库还提供语法解析、JSX 转换、模块解析与代码压缩。

把代码检查放在提交前，先定位规则违规，再单独检查格式变更。编写构建工具时，可以把解析、转换或压缩步骤嵌入已有流程。

### 开始使用

在装有 Node.js 和 npm 的项目目录中运行 `npx oxlint@latest`，按诊断定位文件。需要统一格式时运行 `npx oxfmt@latest` 并复查差异。

[使用说明](https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/README.md) · [固定版本的 apps/oxlint/src/main.rs](https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/apps/oxlint/src/main.rs) · [构建清单](https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/package.json)

### 环境与限制

`@latest` 会随发布变化，持续集成应固定版本。格式化可能改写文件，规则检查也不能代替项目的行为测试。

### 收录依据

智能体改写 TypeScript 后可用 Oxlint 定位新违规，修复后再次检查。

[GitHub 快照来源](https://api.github.com/repos/oxc-project/oxc)记录了 24,088 星，达到 1,000 星门槛。[2026-12-29 提交](https://github.com/oxc-project/oxc/commit/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0)更新压缩器对多次使用且包含临时变量的辅助函数的内联处理。

本次为文档复核，未安装或运行上游项目。

## English

Run Oxlint on JS/TS source for CLI diagnostics or Oxfmt to format files. Rust libraries also parse code, transform JSX, resolve modules and minify JavaScript.

Use the linter before a commit to identify rule violations, then review formatting changes separately. Build-tool authors can integrate parsing, transformation or minification into a pipeline.

### Getting started

From a project directory with Node.js and npm, run `npx oxlint@latest` and inspect the reported files. To format the project, run `npx oxfmt@latest` and review the diff.

[README](https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/README.md) · [Pinned apps/oxlint/src/main.rs](https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/apps/oxlint/src/main.rs) · [Build manifest](https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/package.json)

### Requirements and limits

The `@latest` tag moves with releases. Pin versions in CI and review file changes from formatting. Keep behavioral tests alongside lint checks.

### Review and sources

An agent can lint a TypeScript edit, address the reported violations and rerun the same check.

The [GitHub snapshot](https://api.github.com/repos/oxc-project/oxc) recorded 24,088 stars, meeting the 1,000-star threshold. [Commit on 2026-12-29](https://github.com/oxc-project/oxc/commit/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0) — Updated inlining of reused helpers with temporary variables in the minifier.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:17.980272Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "oxc",
    "name": "Oxc",
    "repository": "oxc-project/oxc",
    "repo_node_id": "R_kgDOI7qa7g",
    "category": "development",
    "summary": {
      "zh-CN": "用 Oxlint 在命令行检查 JS/TS 源码并输出诊断，用 Oxfmt 格式化文件。Rust 工具库还提供语法解析、JSX 转换、模块解析与代码压缩。",
      "en": "Run Oxlint on JS/TS source for CLI diagnostics or Oxfmt to format files. Rust libraries also parse code, transform JSX, resolve modules and minify JavaScript."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:17.980272Z",
        "en": "2026-12-30T04:02:17.980272Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体改写 TypeScript 后可用 Oxlint 定位新违规，修复后再次检查。",
        "en": "An agent can lint a TypeScript edit, address the reported violations and rerun the same check."
      },
      "source_url": "https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-29T23:28:35Z",
        "url": "https://github.com/oxc-project/oxc/commit/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0",
        "reviewed_at": "2026-12-30T04:02:17.980272Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新压缩器对多次使用且包含临时变量的辅助函数的内联处理。",
          "en": "Updated inlining of reused helpers with temporary variables in the minifier."
        }
      }
    ],
    "sources": [
      {
        "title": "apps/oxlint/src/main.rs",
        "url": "https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/apps/oxlint/src/main.rs"
      },
      {
        "title": "README.md",
        "url": "https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/oxc-project/oxc/blob/d791631d40aaac2daa1c6bbf8203d3c05a39c3b0/package.json"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/oxc-project/oxc"
      }
    ],
    "discovery": {
      "kind": "x_search",
      "domains": [
        "x_opensource"
      ],
      "x_sources": [
        "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      ]
    },
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli",
        "rust-crate"
      ],
      "capabilities": [
        "javascript-parsing",
        "typescript-transformation",
        "javascript-minification",
        "module-resolution",
        "code-linting",
        "code-formatting"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx oxlint@latest",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "oxc-project/oxc",
    "repo_node_id": "R_kgDOI7qa7g",
    "stargazers_count": 24088,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:05.567509Z",
    "source_url": "https://api.github.com/repos/oxc-project/oxc"
  }
}
```

</details>
