# ast-grep

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ast-grep/ast-grep](https://github.com/ast-grep/ast-grep)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 17272 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:52.215195Z |

## 中文

通过命令行用代码样式匹配抽象语法树，定位跨文件的同构代码，按重写模板生成修改或用 YAML 规则检查源码。

例如迁移 TypeScript 的条件调用。模式中的 `$A` 匹配单个语法节点，在两处复用它可查找同一表达式先判断再调用的写法。

### 开始使用

用 `npm install --global @ast-grep/cli` 或 `pip install ast-grep-cli` 安装。先运行 `ast-grep -p '$A && $A()' -l ts` 查看命中，再加 `-r '$A?.()'` 检查可选调用的改写建议。

[使用说明](https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/README.md) · [固定版本的 crates/cli/src/main.rs](https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/crates/cli/src/main.rs) · [构建清单](https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/pyproject.toml)

### 环境与限制

npm 安装要求 Node.js 20+。语法一致并不保证改写后行为相同。尤其要检查空值、其他假值和带副作用的表达式，并运行回归测试。

### 收录依据

编码智能体可先列出结构相同的调用点，再对照测试逐处确认迁移结果。

[GitHub 快照来源](https://api.github.com/repos/ast-grep/ast-grep)记录了 17,272 星，达到 1,000 星门槛。[2026-12-30 提交](https://github.com/ast-grep/ast-grep/commit/f9adf6104ded3e04bdaa6fae27161b1fed3419f0)修复代码大纲对仅由 typedef 命名的 C 类型的列举。

本次为文档复核，未安装或运行上游项目。

## English

Match code patterns against syntax trees across files with a CLI, generate edits from rewrite templates and lint source with YAML rules.

For a TypeScript migration, use the metavariable `$A` to match one syntax node. Repeating it finds an expression that is tested and then called.

### Getting started

Install with `npm install --global @ast-grep/cli` or `pip install ast-grep-cli`. Run `ast-grep -p '$A && $A()' -l ts` to inspect matches, then add `-r '$A?.()'` to review an optional-call rewrite.

[README](https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/README.md) · [Pinned crates/cli/src/main.rs](https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/crates/cli/src/main.rs) · [Build manifest](https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/pyproject.toml)

### Requirements and limits

The npm installer requires Node.js 20+. A syntax match alone cannot establish equivalent behavior. Check nullish values, other falsy values and expressions with side effects, then run regression tests.

### Review and sources

A coding agent can enumerate structurally similar calls and verify each migration against tests.

The [GitHub snapshot](https://api.github.com/repos/ast-grep/ast-grep) recorded 17,272 stars, meeting the 1,000-star threshold. [Commit on 2026-12-30](https://github.com/ast-grep/ast-grep/commit/f9adf6104ded3e04bdaa6fae27161b1fed3419f0) — Fixed outline reporting for C types named only through a typedef.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:52.215195Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ast-grep",
    "name": "ast-grep",
    "repository": "ast-grep/ast-grep",
    "repo_node_id": "R_kgDOHl9dBA",
    "category": "development",
    "summary": {
      "zh-CN": "通过命令行用代码样式匹配抽象语法树，定位跨文件的同构代码，按重写模板生成修改或用 YAML 规则检查源码。",
      "en": "Match code patterns against syntax trees across files with a CLI, generate edits from rewrite templates and lint source with YAML rules."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:52.215195Z",
        "en": "2026-12-30T04:00:52.215195Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编码智能体可先列出结构相同的调用点，再对照测试逐处确认迁移结果。",
        "en": "A coding agent can enumerate structurally similar calls and verify each migration against tests."
      },
      "source_url": "https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-30T01:20:57Z",
        "url": "https://github.com/ast-grep/ast-grep/commit/f9adf6104ded3e04bdaa6fae27161b1fed3419f0",
        "reviewed_at": "2026-12-30T04:00:52.215195Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复代码大纲对仅由 typedef 命名的 C 类型的列举。",
          "en": "Fixed outline reporting for C types named only through a typedef."
        }
      }
    ],
    "sources": [
      {
        "title": "crates/cli/src/main.rs",
        "url": "https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/crates/cli/src/main.rs"
      },
      {
        "title": "README.md",
        "url": "https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/README.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/ast-grep/ast-grep/blob/f9adf6104ded3e04bdaa6fae27161b1fed3419f0/pyproject.toml"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/ast-grep/ast-grep"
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
      "subdomain": "code-search-ast-graph",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "ast-pattern-search",
        "structural-code-rewrite",
        "syntax-linting"
      ],
      "inputs": [
        "source-code",
        "json-yaml"
      ],
      "outputs": [
        "source-code",
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "ast-grep -p '$A && $A()' -l ts",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ast-grep/ast-grep",
    "repo_node_id": "R_kgDOHl9dBA",
    "stargazers_count": 17272,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:43.957959Z",
    "source_url": "https://api.github.com/repos/ast-grep/ast-grep"
  }
}
```

</details>
