# 100x Engineer Skill

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4195 |
| 评估时间 / Evaluated at | 2026-12-04T16:00:27.783757Z |

## 中文

100x Engineer Skill 是给 Claude Code、Cursor、Codex、Pi 等编程 Agent 使用的开发技能，把一句话需求转成经过形式化验证、可上线的代码。它会先展开需求、写清验收标准，再开发、打磨并测试关键部分，默认还会让第二个模型复审代码和页面。

它帮助 AI 编码 Agent 解决最后 10% 的交付问题，把工作拆成小块逐块验证，再检查块与块之间的衔接。

### 主要功能

- 把工作拆成小块，为每块写下状态、转换、前置条件、后置条件、不变量和活性六类属性，并建模穷举检查。
- 用第二个模型分轮复审代码和截图，记录每个问题的修复、暂缓或拒绝理由。
- 仓库内维护 verify/ledger.tsv 验证台账，代码变更后对应记录标记为过期，需重跑检查再同步。
- 提供 100x verify run、100x verify mutate、100x verify cover、100x finish 等命令；100x finish 在证据缺失或检查过期时拒绝写报告。
- 最终报告包含截图、测试结果、复审发现和每个需求的证据，并给出 Ready to ship、Fine 或 Needs work 判定。

### 环境要求

- Node.js 22 或更新版本。
- 需要接入 Claude Code、Cursor、Codex 或 Pi 等 Agent 工具。

### 使用限制

- 验证只覆盖建模范围和写出的规则，不能理解为整个应用绝对没有 Bug。
- 有界（bounded）和抽样（sampled）检查不是证明，活性在有界结果上不做判定。
- 完整流程通常要跑几个小时，并消耗较多模型 token。
- 项目当前为 beta 状态。

### 开始使用

1. 按 README 的两条命令安装后，在 Agent 中运行 /100x-setup。
2. 给 Agent 一个具体任务，例如给现有应用加功能或从零做一个小应用。
3. 用 100x verify run 检查属性，用 100x finish 生成最终报告。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-04T16:00:27Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-12-03 · commit](https://github.com/DeadInternetStudios/100x-engineer-skill/commit/b147169877c1f0036d773163e085feeeb9616174)。合并 PR #48（remove-snyk-badge）。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为本次准入条件。

- [Official README](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/README.md)
- [Verification details](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/docs/verification.md)

## English

100x Engineer Skill is a development skill for coding agents such as Claude Code, Cursor, Codex, and Pi. It turns a one-line request into formally verified, production-ready code. It expands the brief, writes acceptance criteria, builds, polishes, tests the critical part, and by default has a second model review the code and screens.

It helps AI coding agents solve the last 10% of delivery by splitting work into small blocks, verifying each, and checking the seams between blocks.

### Features

- Splits work into small blocks, writes six property types (state, transitions, preconditions, postconditions, invariants, liveness), models them, and checks reachable states exhaustively.
- Has a second model review code and screenshots in rounds, recording whether each finding was fixed, deferred, or rejected with a reason.
- Keeps a verify/ledger.tsv ledger in the repo; changed code marks rows stale until the check is rerun and synced.
- Provides 100x verify run, 100x verify mutate, 100x verify cover, and 100x finish; finish refuses to write the report when evidence is missing or checks are stale.
- Final reports include screenshots, test output, review findings, and evidence per ask, with a Ready to ship, Fine, or Needs work verdict.

### Requirements

- Node.js 22 or newer.
- A connected coding agent such as Claude Code, Cursor, Codex, or Pi.

### Limitations

- Verification covers the modeled scope and written rules, not a guarantee that the whole app is bug-free.
- Bounded and sampled checks are not proofs; liveness is never decided from a bounded result.
- A full run usually takes hours and consumes many model tokens.
- The project is currently beta.

### Getting started

1. Install with the two commands in the README, then run /100x-setup in your agent.
2. Give the agent one concrete job, such as adding a feature to an app or building a small app from scratch.
3. Run 100x verify run to check properties and 100x finish to write the final report.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-04T16:00:27Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-03 · commit](https://github.com/DeadInternetStudios/100x-engineer-skill/commit/b147169877c1f0036d773163e085feeeb9616174), merging PR #48 (remove-snyk-badge).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/README.md)
- [Verification details](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/docs/verification.md)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/DeadInternetStudios/100x-engineer-skill/commit/b147169877c1f0036d773163e085feeeb9616174) (2026-12-03T19:33:56Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538941&idx=1&sn=6c04462ac32a533255973dcb78036af3&chksm=f9a28b34ced50222ef78da88436873f703781bbe9850faf73fb86597063f5adfbb903ef2bdf7)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-04T16:00:27.783757Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "100x-engineer-skill",
    "name": "100x Engineer Skill",
    "repository": "DeadInternetStudios/100x-engineer-skill",
    "repo_node_id": "R_kgDOV4nO1A",
    "category": "development",
    "summary": {
      "zh-CN": "面向 Claude Code、Cursor 与 Codex 的编码技能及 100x 验证 CLI，通过属性建模检查与二次模型复审交付可上线代码。",
      "en": "Coding-agent skill and 100x verification CLI for Claude Code, Cursor, and Codex that builds formally checked, second-model-reviewed production code."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-04T16:00:27.783757Z",
        "en": "2026-12-04T16:00:27.783757Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向 Claude Code/Cursor/Codex 的编码技能，把需求转成经形式化验证与二次模型复审的代码。",
        "en": "A coding skill for Claude Code/Cursor/Codex that turns prompts into formally verified, second-model-reviewed code."
      },
      "source_url": "https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/DeadInternetStudios/100x-engineer-skill/commit/b147169877c1f0036d773163e085feeeb9616174",
        "occurred_at": "2026-12-03T19:33:56Z",
        "reviewed_at": "2026-12-04T16:00:27.783757Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538941&idx=1&sn=6c04462ac32a533255973dcb78036af3&chksm=f9a28b34ced50222ef78da88436873f703781bbe9850faf73fb86597063f5adfbb903ef2bdf7"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "bounded-formal-property-verification",
        "second-model-code-review",
        "verification-ledger-tracking",
        "mutation-and-coverage-checking",
        "ship-readiness-reporting"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code"
      ],
      "outputs": [
        "source-code",
        "markdown",
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "100x verify run",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "DeadInternetStudios/100x-engineer-skill",
    "repo_node_id": "R_kgDOV4nO1A",
    "stargazers_count": 4195,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-04T16:00:27.783757Z",
    "source_url": "https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill"
  }
}
```

</details>
