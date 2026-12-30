# Obsidian Skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 56363 |
| 评估时间 / Evaluated at | 2026-12-05T16:00:39.622683Z |

## 中文

Obsidian Skills 是一套遵循 Agent Skills 开放规范的指令集，教会 AI 智能体按 Obsidian 专属语法读写本地知识库文件，覆盖 Obsidian Flavored Markdown、Bases、JSON Canvas 等格式。它让智能体生成的内容可被 Obsidian 直接识别，而不是仅生成普通 Markdown 文本。

它帮助 AI 完成知识库维护任务：新建或修改笔记并补上双向链接与属性、搭建 Bases 数据库视图、绘制 Canvas 画布、经 CLI 检索与运维 vault、清洗网页内容、按模板批量生成笔记。

### 主要功能

- `obsidian-markdown`：创建与编辑 Obsidian Flavored Markdown（.md），支持 wikilink、嵌入、Callout、属性等专属语法。
- `obsidian-bases`：创建与编辑 Obsidian Bases（.base），支持视图、过滤器、公式与汇总。
- `json-canvas`：创建与编辑 JSON Canvas（.canvas）文件，管理节点、边、分组与连接线。
- `obsidian-cli`：通过 Obsidian CLI 与 vault 交互，包括插件与主题开发。
- `obsidian-headless`：从命令行同步与发布 vault，无需桌面应用。
- `defuddle`：借助 Defuddle 从网页提取干净 Markdown，去除杂乱内容以节省 token。
- `knap`：借助 Knap 从 JSON 或 CSV 数据渲染 Markdown 模板，支持批量生成文件。
- 遵循 Agent Skills 规范，可被 Claude Code、Claude、ChatGPT、Cursor、GitHub Copilot、OpenCode 等支持 skills 的智能体使用。

### 环境要求

- 需要一个支持 Agent Skills 规范的智能体。官方 README 列出 Claude Code、Claude、ChatGPT、Antigravity、Cursor、Grok Bot、Hermes Agent、Kiro、Muse、OpenCode、GitHub Copilot 等。
- 安装方式因智能体而异：Claude Code 可从插件目录安装或用 CLI `claude plugin marketplace add obsidianmd/obsidian-skills` 与 `claude plugin install obsidian@obsidian-skills`；其他智能体可用 `npx skills add https://github.com/obsidianmd/obsidian-skills`，或将 `plugins/obsidian/skills/` 下的目录复制到对应 skills 目录（如 GitHub Copilot 的 `~/.copilot/skills/`）。
- 部分技能依赖对应的外部工具：`obsidian-cli` 依赖 Obsidian CLI，`obsidian-headless` 依赖 Obsidian Headless，`defuddle` 依赖 Defuddle，`knap` 依赖 Knap。

### 使用限制

- README 说明 Muse 运行在 Meta 云端，`obsidian-cli` 技能在 Muse 中不可用。
- Gemini CLI 从最新 GitHub release 安装，需为每次版本发布打包含真实技能副本的归档；发布流程有额外维护要求。
- 这些技能不是 Obsidian 插件，不会在界面新增按钮；它们通过约束智能体输出的文件格式起作用。
- 智能体可直接修改本地文件，官方与社区建议先在测试库验证流程并做好备份。
- 项目本身不提供多端同步能力；同步仍需依赖 Obsidian 同步或其他方案。

### 开始使用

1. 按所用智能体选择安装方式：Claude Code CLI 执行 `claude plugin marketplace add obsidianmd/obsidian-skills`，再执行 `claude plugin install obsidian@obsidian-skills`；通用方式为 `npx skills add https://github.com/obsidianmd/obsidian-skills`。
2. 其他智能体把 `plugins/obsidian/skills/` 下的技能目录复制到其 skills 目录（例如 `~/.copilot/skills/`）。
3. 在 vault 内启动智能体，询问可用技能以确认加载；随后可让其新建一篇带 wikilink 与 Callout 的笔记，或生成 `.base`、`.canvas` 文件。
4. 更新：Claude Code 用 `claude plugin update obsidian@obsidian-skills`；手动安装可在仓库目录执行 `git pull`。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-05T16:00:39.622683Z 的快照，56363，达到总量 ≥1,000 条件，因此未另行核对月净增。

近期活动：[2026-11-26 · commit](https://github.com/obsidianmd/obsidian-skills/commit/9c9560a870fd490b0e1a847f2c8401a50e2d931d)：README: Link the Hermes Marketplace。该提交落在以 2026-12-05 为终点向前推 3 个日历月的窗口内。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为本次准入条件。文章给出的 kepano/obsidian-skills 链接重定向到规范仓库 obsidianmd/obsidian-skills（节点 R_kgDOQyvZCA）。

- [Official README](https://github.com/obsidianmd/obsidian-skills/blob/main/README.md)
- [Agent Skills specification](https://agentskills.io/specification)
- [WeChat article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489739&idx=1&sn=273ba3eaa43f7f502e83a0a09a835bd7&chksm=e8be0417dfc98d019957130d9f2489c62f5b5ec9952fd171ed539329c8b736cc6c28fdfa1a4e)

## English

Obsidian Skills is a set of instructions following the Agent Skills specification. It teaches AI agents to read and write local Obsidian vaults using Obsidian-specific syntax, covering Obsidian Flavored Markdown, Bases, and JSON Canvas. The goal is output that Obsidian recognizes directly, rather than plain Markdown text.

It helps AI with knowledge-base maintenance tasks: creating or editing notes with wikilinks and properties, building Bases database views, drawing Canvas diagrams, interacting with vaults via CLI, cleaning web content, and batch-generating notes from templates.

### Features

- `obsidian-markdown`: create and edit Obsidian Flavored Markdown (.md) with wikilinks, embeds, callouts, properties, and other Obsidian-specific syntax.
- `obsidian-bases`: create and edit Obsidian Bases (.base) with views, filters, formulas, and summaries.
- `json-canvas`: create and edit JSON Canvas (.canvas) files with nodes, edges, groups, and connections.
- `obsidian-cli`: interact with Obsidian vaults via the Obsidian CLI, including plugin and theme development.
- `obsidian-headless`: sync and publish vaults from the command line without the desktop app.
- `defuddle`: extract clean Markdown from web pages using Defuddle, removing clutter to save tokens.
- `knap`: render Markdown templates from JSON or CSV data using Knap, including batch file generation.
- Follows the Agent Skills specification and works with agents that support skills, including Claude Code, Claude, ChatGPT, Cursor, GitHub Copilot, and OpenCode.

### Requirements

- An agent that supports the Agent Skills specification. The official README lists Claude Code, Claude, ChatGPT, Antigravity, Cursor, Grok Bot, Hermes Agent, Kiro, Muse, OpenCode, GitHub Copilot, and others.
- Installation varies by agent: Claude Code can install from the plugin directory or via CLI with `claude plugin marketplace add obsidianmd/obsidian-skills` and `claude plugin install obsidian@obsidian-skills`; other agents can use `npx skills add https://github.com/obsidianmd/obsidian-skills`, or copy the folders under `plugins/obsidian/skills/` into the agent's skills folder (for example `~/.copilot/skills/` for GitHub Copilot).
- Some skills depend on external tools: `obsidian-cli` uses the Obsidian CLI, `obsidian-headless` uses Obsidian Headless, `defuddle` uses Defuddle, and `knap` uses Knap.

### Limitations

- The README notes that Muse runs in Meta's cloud, so the `obsidian-cli` skill does not work there.
- Gemini CLI installs from the latest GitHub release, so each version needs a release archive containing real copies of the skills; the release workflow has extra maintenance requirements.
- These skills are not an Obsidian plugin and add no UI buttons; they work by constraining the file formats an agent produces.
- Agents can modify local files, so testing in a scratch vault and keeping backups is advised.
- The project does not provide multi-device sync; synchronization still depends on Obsidian Sync or other solutions.

### Getting started

1. Choose an installation method for your agent: in Claude Code CLI run `claude plugin marketplace add obsidianmd/obsidian-skills`, then `claude plugin install obsidian@obsidian-skills`; the generic option is `npx skills add https://github.com/obsidianmd/obsidian-skills`.
2. For other agents, copy the skill folders under `plugins/obsidian/skills/` into their skills directory (for example `~/.copilot/skills/`).
3. Start the agent inside a vault and ask which skills are available to confirm loading; then have it create a note with a wikilink and callout, or generate a `.base` or `.canvas` file.
4. To update, use `claude plugin update obsidian@obsidian-skills` in Claude Code, or run `git pull` in the repo for manual installs.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-05T16:00:39.622683Z is 56363 and meets the total-Star threshold of 1,000, so monthly net growth was not checked separately.

Recent activity: [2026-11-26 · commit](https://github.com/obsidianmd/obsidian-skills/commit/9c9560a870fd490b0e1a847f2c8401a50e2d931d): README: Link the Hermes Marketplace. This commit falls within the window ending at 2026-12-05 and extending 3 calendar months back.

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion. The article's kepano/obsidian-skills link redirects to the canonical repository obsidianmd/obsidian-skills (node R_kgDOQyvZCA).

- [Official README](https://github.com/obsidianmd/obsidian-skills/blob/main/README.md)
- [Agent Skills specification](https://agentskills.io/specification)
- [WeChat article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489739&idx=1&sn=273ba3eaa43f7f502e83a0a09a835bd7&chksm=e8be0417dfc98d019957130d9f2489c62f5b5ec9952fd171ed539329c8b736cc6c28fdfa1a4e)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/obsidianmd/obsidian-skills/commit/9c9560a870fd490b0e1a847f2c8401a50e2d931d) (2026-11-26T17:43:18Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489739&idx=1&sn=273ba3eaa43f7f502e83a0a09a835bd7&chksm=e8be0417dfc98d019957130d9f2489c62f5b5ec9952fd171ed539329c8b736cc6c28fdfa1a4e)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-05T16:00:39.622683Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "obsidian-skills",
    "name": "Obsidian Skills",
    "repository": "obsidianmd/obsidian-skills",
    "repo_node_id": "R_kgDOQyvZCA",
    "category": "ai",
    "summary": {
      "zh-CN": "Obsidian 官方 Agent Skills 技能集，教 AI 智能体按专属语法读写双向链接笔记、Bases 视图、JSON Canvas 画布与知识库。",
      "en": "Official Agent Skills suite teaching AI coding agents to author Obsidian Flavored Markdown, Bases (.base) views, JSON Canvas (.canvas) diagrams, and CLI vault workflows."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-05T16:00:39.622683Z",
        "en": "2026-12-05T16:00:39.622683Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "教 AI 智能体按 Obsidian 专属语法读写本地知识库文件的 Agent Skills 集合",
        "en": "A set of Agent Skills that teach AI agents to read and write local Obsidian vaults using Obsidian-specific syntax"
      },
      "source_url": "https://github.com/obsidianmd/obsidian-skills/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/obsidianmd/obsidian-skills/commit/9c9560a870fd490b0e1a847f2c8401a50e2d931d",
        "occurred_at": "2026-11-26T17:43:18Z",
        "reviewed_at": "2026-12-05T16:00:39.622683Z",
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
        "url": "https://github.com/obsidianmd/obsidian-skills/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489739&idx=1&sn=273ba3eaa43f7f502e83a0a09a835bd7&chksm=e8be0417dfc98d019957130d9f2489c62f5b5ec9952fd171ed539329c8b736cc6c28fdfa1a4e"
      }
    ],
    "ai_profile": {
      "subdomain": "documents-office-publishing",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "obsidian-flavored-markdown-authoring",
        "obsidian-bases-database-views",
        "json-canvas-diagram-generation",
        "vault-cli-and-template-automation"
      ],
      "inputs": [
        "natural-language-prompt",
        "markdown",
        "json-yaml",
        "url-webpage"
      ],
      "outputs": [
        "markdown",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "npx skills add https://github.com/obsidianmd/obsidian-skills",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "obsidianmd/obsidian-skills",
    "repo_node_id": "R_kgDOQyvZCA",
    "stargazers_count": 56363,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-05T16:00:39.622683Z",
    "source_url": "https://api.github.com/repos/obsidianmd/obsidian-skills"
  }
}
```

</details>
