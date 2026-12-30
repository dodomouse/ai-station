# ccusage

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ccusage/ccusage](https://github.com/ccusage/ccusage)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 终端与 Shell / Terminal and shell |
| 状态 / Status | 已收录 / Included |
| Star | 20100 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:21.618109Z |

## 中文

命令行读取 Claude Code、Codex 等智能体的本地使用记录，按天、周、月或会话汇总令牌用量与估算费用，输出表格或 JSON。

比较多个编码智能体的每日消耗，找出用量突增的日期，再切换到会话报表查找来源。也能单独统计一种客户端。

### 开始使用

用 npm 的 `npx ccusage@latest` 查看检测到的客户端日报。装有 Bun 时运行 `bunx ccusage daily --by-agent --json` 获取分客户端数据，或用 `bunx ccusage codex daily` 只看 Codex。

[使用说明](https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/README.md) · [固定版本的 apps/ccusage/README.md](https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/apps/ccusage/README.md) · [构建清单](https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/package.json)

### 环境与限制

只能汇总本机可读的记录。缺失日志和计价数据版本都会影响估算。核账时应对照服务商账单，分享报表前检查会话和项目标识。

### 收录依据

智能体可读取日报 JSON，将用量异常定位到具体客户端，再生成成本复盘。

[GitHub 快照来源](https://api.github.com/repos/ccusage/ccusage)记录了 20,100 星，达到 1,000 星门槛。[2026-12-30 提交](https://github.com/ccusage/ccusage/commit/c6ebd688ba2def462979e20e399c6a455d9deeaf)更新 models.dev 定价快照。

本次为文档复核，未安装或运行上游项目。

## English

Read local Claude Code, Codex and other agent logs from the CLI and summarize token usage and estimated costs by day, week, month or session in tables or JSON.

Compare daily consumption across coding agents, identify spikes and inspect session reports to trace them. Reports can also focus on a single client.

### Getting started

Run `npx ccusage@latest` with npm to view a daily report for detected clients. With Bun, use `bunx ccusage daily --by-agent --json` for machine-readable results by agent or `bunx ccusage codex daily` for Codex alone.

[README](https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/README.md) · [Pinned apps/ccusage/README.md](https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/apps/ccusage/README.md) · [Build manifest](https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/package.json)

### Requirements and limits

Coverage depends on readable local logs. Missing records and the pricing snapshot affect estimates. Reconcile totals with provider invoices and check session and project identifiers before sharing reports.

### Review and sources

Agents can parse the daily JSON, identify which client drove a spike and prepare a cost review.

The [GitHub snapshot](https://api.github.com/repos/ccusage/ccusage) recorded 20,100 stars, meeting the 1,000-star threshold. [Commit on 2026-12-30](https://github.com/ccusage/ccusage/commit/c6ebd688ba2def462979e20e399c6a455d9deeaf) — Refreshed the models.dev pricing snapshot.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:21.618109Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ccusage",
    "name": "ccusage",
    "repository": "ccusage/ccusage",
    "repo_node_id": "R_kgDOOyw9fQ",
    "category": "terminal",
    "summary": {
      "zh-CN": "命令行读取 Claude Code、Codex 等智能体的本地使用记录，按天、周、月或会话汇总令牌用量与估算费用，输出表格或 JSON。",
      "en": "Read local Claude Code, Codex and other agent logs from the CLI and summarize token usage and estimated costs by day, week, month or session in tables or JSON."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:21.618109Z",
        "en": "2026-12-30T04:00:21.618109Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可读取日报 JSON，将用量异常定位到具体客户端，再生成成本复盘。",
        "en": "Agents can parse the daily JSON, identify which client drove a spike and prepare a cost review."
      },
      "source_url": "https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/apps/ccusage/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-30T03:14:35Z",
        "url": "https://github.com/ccusage/ccusage/commit/c6ebd688ba2def462979e20e399c6a455d9deeaf",
        "reviewed_at": "2026-12-30T04:00:21.618109Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新 models.dev 定价快照。",
          "en": "Refreshed the models.dev pricing snapshot."
        }
      }
    ],
    "sources": [
      {
        "title": "apps/ccusage/README.md",
        "url": "https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/apps/ccusage/README.md"
      },
      {
        "title": "README.md",
        "url": "https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/package.json"
      },
      {
        "title": "apps/ccusage/package.json",
        "url": "https://github.com/ccusage/ccusage/blob/c6ebd688ba2def462979e20e399c6a455d9deeaf/apps/ccusage/package.json"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/ccusage/ccusage"
      }
    ],
    "discovery": {
      "kind": "x_search",
      "domains": [
        "x_opensource"
      ],
      "x_sources": [
        "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      ]
    },
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "token-usage-reporting",
        "agent-cost-estimation",
        "session-aggregation",
        "json-report-export"
      ],
      "inputs": [
        "system-metrics"
      ],
      "outputs": [
        "sql-tabular-data",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "bunx ccusage daily --by-agent --json",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ccusage/ccusage",
    "repo_node_id": "R_kgDOOyw9fQ",
    "stargazers_count": 20100,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:15.189531Z",
    "source_url": "https://api.github.com/repos/ccusage/ccusage"
  }
}
```

</details>
