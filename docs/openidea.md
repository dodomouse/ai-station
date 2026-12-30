# OpenIDEA

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[l0ng-ai/openidea](https://github.com/l0ng-ai/openidea)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 12306 |
| 评估时间 / Evaluated at | 2026-12-03T16:01:02.196953Z |

## 中文

OpenIDEA 是用 Rust 重写内核、复刻 IntelliJ IDEA 操作习惯的原生 IDE。它保留 IDEA 的快捷键、工具窗口和全局搜索，内置编辑器、代码提示、调试器、Git、终端、数据库与 HTTP 客户端，支持 60 多种语言。

它帮助 AI 编程任务：通过 ACP 协议在内置面板接入 Claude Code、Codex、Gemini CLI 等主流 CLI Agent；提供隔离 worktree 模式，让 AI 在独立目录改动代码供人工审阅后合并；并可作为 MCP 服务端，让外部终端的 Agent 调用 IDE 的符号索引、查找用法、重命名重构等能力。

### 主要功能

- 复刻 IDEA 快捷键、工具窗口（Git、Run、Terminal、Debug 等）与双击 Shift 全局搜索；支持导入 JetBrains 配置与 Vim 键位。
- 编辑器、代码提示、调试器、Git、终端、数据库与 HTTP 客户端，覆盖 60+ 语言。
- 通过 ACP 协议在内置面板接入 14+ CLI Agent（Claude Code、Codex、Gemini CLI、Copilot、Cursor、Qwen Code、Kimi CLI 等）。
- 隔离 worktree 模式：为 Agent 任务自动创建独立 Git worktree 与分支，AI 在隔离目录改动，人工审阅 diff 后再合并。
- IDE 作为 MCP 服务端：开启后外部终端的 Claude Code、Codex 可调用项目符号索引、查找用法、重命名重构、运行配置、读取报错列表等能力。
- 插件以沙箱 WebAssembly 组件运行，可增加动作、补全、主题、语言等；macOS 支持 Homebrew 安装。

### 环境要求

- 官方提供 macOS、Windows、Linux 安装包；macOS 可用 `brew install --cask l0ng-ai/tap/openidea`。
- 自行编译需要 Rust 1.96、Node 22、pnpm 及 Tauri 前置依赖。
- IDE 不内置语言服务器，需本地安装 Node、Go、.NET 等 SDK 供 LSP 使用；Agent 需自行在终端安装并登录对应 CLI 工具。

### 使用限制

- 不兼容 JetBrains 原生插件；插件运行在 WASM 沙箱，API 处于预览阶段，官方示例插件较少。
- LSP 需本地环境支持；大型 Java/Kotlin、Spring 深度重构场景弱于原生 IDEA 的 PSI 语义分析。
- IDE 本身不自带 AI 模型账号，仅提供 Agent 面板、隔离 worktree 与 MCP 转发。
- 版本处于 0.1.x 早期阶段；官方基准测试中“就绪”对双方的语义分析工作量不同，169MB 为 IDE 本体内存，不含 JDT、TypeScript Server 等 LSP 进程与 WebView 内存。

### 开始使用

1. 从 GitHub Releases 下载对应平台安装包，或从中文官网文档（openidea.sh/zh）获取 CNB 镜像。
2. 首次打开后通过“管理 IDE 设置 → 从 JetBrains IDE 导入设置”迁移配置，并按需安装语言服务器。
3. 通过 `Ctrl+Alt+Shift+I`（macOS：`⇧⌘I`）唤起 Agent 面板；在设置中开启 IDE MCP 服务器。macOS 接入示例：`claude mcp add openidea -- /Applications/OpenIDEA.app/Contents/MacOS/openidea --mcp-stdio`。

### 收录与来源

AI 任务用途依据来源文章对项目 MCP/Agent 功能的描述核对，官方 README 未逐项列明这些 AI 功能。Star 快照为 2026-12-03T16:01:02Z 的 12306，达到总量 ≥1,000 条件。

近期活动：[2026-12-03 · commit](https://github.com/l0ng-ai/openidea/commit/4f2d85007bb3ce06e40d33bdf9ed8bdde3a222bd)（fix(agents): add scheduling to the new task composer #7652）。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为本次准入条件。

- [Official README](https://github.com/l0ng-ai/openidea/blob/main/README.md)
- [中文官网文档](https://openidea.sh/zh)
- [来源文章（AI开源求索，2026-12-03）](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489689&idx=1&sn=733044167e6336a2440e1b9f41b4d9c7)

## English

OpenIDEA is a native IDE with a Rust-rebuilt core that reproduces the IntelliJ IDEA way of working. It keeps IDEA's keymap, tool windows, and search-everywhere, and bundles an editor, code insight, debugger, Git, terminal, database and HTTP clients for 60+ languages.

It supports AI coding tasks: via the ACP protocol its panel hosts 14+ mainstream CLI agents such as Claude Code, Codex and Gemini CLI; an isolated-worktree mode lets AI edit in a separate directory for human diff review before merging; and it can act as an MCP server so external agents can call IDE capabilities such as symbol indexing, find usages, and rename refactoring.

### Features

- Reproduces IDEA keymap, tool windows (Git, Run, Terminal, Debug, etc.) and double-Shift search-everywhere; supports importing JetBrains settings and Vim keybindings.
- Editor, code insight, debugger, Git, terminal, database and HTTP clients covering 60+ languages.
- Hosts 14+ CLI agents (Claude Code, Codex, Gemini CLI, Copilot, Cursor, Qwen Code, Kimi CLI, etc.) through the ACP protocol.
- Isolated worktree mode: automatically creates a separate Git worktree and branch for agent tasks, so AI edits in isolation and a human reviews the diff before merging.
- IDE as MCP server: when enabled, external Claude Code/Codex in a terminal can call project symbol indexing, find usages, rename refactoring, run configurations, and error lists.
- Plugins run as sandboxed WebAssembly components adding actions, completions, themes and languages; Homebrew install available on macOS.

### Requirements

- Official installers for macOS, Windows and Linux; on macOS `brew install --cask l0ng-ai/tap/openidea`.
- Building from source requires Rust 1.96, Node 22, pnpm and Tauri prerequisites.
- The IDE does not bundle language servers; local Node, Go, .NET SDKs are needed for LSP. Agents must be installed and signed in separately in the terminal.

### Limitations

- JetBrains native plugins are not compatible; plugins run in a WASM sandbox with a preview API and few official example plugins.
- LSP needs local SDKs; large Java/Kotlin and deep Spring refactoring are weaker than native IDEA's PSI semantic analysis.
- The IDE provides no AI model accounts of its own; it only offers the agent panel, isolated worktree and MCP forwarding.
- At version 0.1.x; in the official benchmark "ready" does not mean equal semantic-analysis work on both sides, and the 169 MB figure covers only the IDE core, excluding LSP processes such as JDT/TypeScript Server and WebView memory.

### Getting started

1. Download the installer for your platform from GitHub Releases, or use the CNB mirror linked from the Chinese docs (openidea.sh/zh).
2. On first launch, migrate settings via "Manage IDE Settings → Import Settings from JetBrains IDE" and install language servers as needed.
3. Open the agent panel with `Ctrl+Alt+Shift+I` (macOS: `⇧⌘I`) and enable the IDE MCP server in settings. macOS example: `claude mcp add openidea -- /Applications/OpenIDEA.app/Contents/MacOS/openidea --mcp-stdio`.

### Review and sources

The documented AI task use was reviewed from the source article describing the project's MCP/agent features; the official README does not enumerate these AI features individually. The Star snapshot at 2026-12-03T16:01:02Z is 12306, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-03 · commit](https://github.com/l0ng-ai/openidea/commit/4f2d85007bb3ce06e40d33bdf9ed8bdde3a222bd) (fix(agents): add scheduling to the new task composer #7652).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/l0ng-ai/openidea/blob/main/README.md)
- [Chinese docs](https://openidea.sh/zh)
- [Source article (AI开源求索, 2026-12-03)](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489689&idx=1&sn=733044167e6336a2440e1b9f41b4d9c7)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/l0ng-ai/openidea/commit/4f2d85007bb3ce06e40d33bdf9ed8bdde3a222bd) (2026-12-03T15:55:56Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489689&idx=1&sn=733044167e6336a2440e1b9f41b4d9c7&chksm=e8be0445dfc98d532bbb2edd3bc546609f01a4d8be00bb99efa33dd714995fa109c8fabacb95)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-03T16:01:02.196953Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openidea",
    "name": "OpenIDEA",
    "repository": "l0ng-ai/openidea",
    "repo_node_id": "R_kgDOVSLamg",
    "category": "development",
    "summary": {
      "zh-CN": "基于 Rust 内核复刻 IDEA 习惯的原生 IDE，内置 60+ 语言调试、ACP Agent 隔离 worktree 面板与 MCP 符号重构服务。",
      "en": "Rust-core native IDE reproducing IntelliJ IDEA workflows across 60+ languages, featuring ACP coding-agent panels, isolated Git worktrees, and an MCP symbol server."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-03T16:01:02.196953Z",
        "en": "2026-12-03T16:01:02.196953Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 Rust 重写内核、复刻 IDEA 操作习惯的原生 IDE，内置编辑、调试、Git 与终端，并通过 ACP 接入 CLI Agent、作为 MCP 服务端供 AI 调用 IDE 能力。",
        "en": "A native IDE with a Rust core reproducing IDEA habits, bundling editing, debugging, Git and terminal, and exposing MCP/ACP integration for CLI agents."
      },
      "source_url": "https://github.com/l0ng-ai/openidea/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/l0ng-ai/openidea/commit/4f2d85007bb3ce06e40d33bdf9ed8bdde3a222bd",
        "occurred_at": "2026-12-03T15:55:56Z",
        "reviewed_at": "2026-12-03T16:01:02.196953Z",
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
        "url": "https://github.com/l0ng-ai/openidea/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489689&idx=1&sn=733044167e6336a2440e1b9f41b4d9c7&chksm=e8be0445dfc98d532bbb2edd3bc546609f01a4d8be00bb99efa33dd714995fa109c8fabacb95"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "desktop-app",
        "mcp-server"
      ],
      "capabilities": [
        "intellij-style-native-rust-ide",
        "acp-cli-agent-worktree-isolation",
        "mcp-symbol-index-refactoring",
        "lsp-debugger-git-http-workbench"
      ],
      "inputs": [
        "source-code",
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code",
        "git-diff",
        "json-yaml"
      ],
      "platforms": [
        "macos",
        "windows",
        "linux"
      ],
      "callable_entrypoint": "openidea --mcp-stdio",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "l0ng-ai/openidea",
    "repo_node_id": "R_kgDOVSLamg",
    "stargazers_count": 12306,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-03T16:01:02.196953Z",
    "source_url": "https://api.github.com/repos/l0ng-ai/openidea"
  }
}
```

</details>
