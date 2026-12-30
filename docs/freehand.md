# Freehand

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/FreeHand](https://github.com/microsoft/FreeHand)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 11675 |
| 评估时间 / Evaluated at | 2026-12-14T16:01:11.910134Z |

## 中文

Freehand 是一个把决策权交还模型的 Agent Harness：只给模型一个 shell、一份可自行编辑的记忆和一块实时开销仪表盘，其余全部交给模型决定。它面向前沿模型，用于运行编码与工作类智能体任务。

它帮助 AI 完成任务的方式是提供一个极简运行框架：约 200 词的描述性提示词、单个 bash 工具，以及由模型自主管理上下文的机制，让智能体在终端、浏览器或桌面中完成编码与通用任务。

### 主要功能

- 仅约 200 词的描述性 system prompt，只说明循环如何运转、工具与记忆文件位置、状态栏指标含义，不写工作流规则，运行中零提醒注入。
- 向模型暴露的唯一工具是 `bash(command, timeout_s?)`；模型自行决定用 `rg`、`find`、`python -m pytest` 等命令，单次超时由模型设定，也可后台运行任务。
- 完整对话写入会话目录下的 `transcript.json`，模型可用 bash 自行编辑、删减或压缩历史。
- 每轮追加一行资源仪表盘（Meter）：轮次、上下文 token、累计花费与耗时，只报账不下指令。自动压缩可选且默认关闭，仅在上下文即将超限时作为兜底摘要。
- 任务开始前模型仅看到约 0.35K token 与一个工具；人类侧提供桌面应用（Beta）、浏览器界面（`freehand web`）与终端界面，支持流式 Markdown、中断、会话续接、逐轮撤销、模型切换、花费与上下文显示以及 HTML 导出。
- `freehand acp` 可通过 ACP v1 把同一智能体接入编辑器等本地客户端。

### 环境要求

- 官方支持 macOS 与 Linux；CLI 与 Web 界面可在 Windows 的 WSL2 下运行，原生 Windows 标注为 'coming soon'。
- 通过 PyPI 安装需 Python 3.10+；安装脚本会按需安装 uv 并自带 Python 3.12。
- 桌面预览版提供 macOS（Apple Silicon 与 Intel）与 Linux（x64）安装包；从源码构建桌面应用需 Node 22.12 及以上。

### 使用限制

- 项目处于 alpha 阶段，且明确只配前沿模型；中低档模型下第一方 Harness 表现更好。
- 没有沙箱、不弹人工确认框：命令以当前用户权限、文件、网络、凭证与环境变量直接执行。不可信代码应放入容器或虚拟机，AGENTS.md 与项目技能仅在信任目录中加载。
- 当前仅覆盖单智能体循环；多智能体自主拆子任务、显式时间与金额预算留作后续工作。
- macOS 未签名安装包首次打开需先执行 `xattr -cr /Applications/Freehand.app` 解除隔离。

### 开始使用

1. 在 macOS 或 Linux 上执行安装脚本 `curl -LsSf https://raw.githubusercontent.com/microsoft/FreeHand/main/install.sh | sh`，或使用 `pip install freehand-ai`（或 `uv tool install freehand-ai`）。
2. 用 `freehand login` 登录（ChatGPT Plus/Pro、OpenAI API、Anthropic 等），进入项目目录后运行 `freehand` 开启交互会话；`freehand -c` 续接上次会话，`freehand -p 'fix the failing test'` 无头运行，`freehand web` 在浏览器打开。
3. 会话中用 `/model` 切换模型，`/undo` 逐轮撤回，`/cost`、`/config`、`/help` 查看开销与设置；更多命令见官方 usage 文档。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-14T16:01:11Z 的快照，达到总量 ≥1000 条件。近期活动：[2026-12-14 · commit](https://github.com/microsoft/FreeHand/commit/a5e3ebefb17393649549ff855551e4fd74bccadc)（Add copy and save actions to image previews #619）。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/microsoft/FreeHand/blob/main/README.md)
- [Usage](https://github.com/microsoft/FreeHand/blob/main/docs/usage.md)
- [Security](https://github.com/microsoft/FreeHand/blob/main/docs/security.md)
- [Paper](https://arxiv.org/abs/2612.02442)
- [Project page](https://microsoft.github.io/FreeHand/)
- [PyPI](https://pypi.org/project/freehand-ai/)

## English

Freehand is an agent harness that hands decisions back to the model: it gives the model a shell, memory it can edit itself, and a live cost meter, leaving everything else to the model. It is built for frontier models and runs coding and general work-agent tasks.

It helps AI complete tasks by providing a minimal runtime: a roughly 200-word descriptive prompt, a single bash tool, and model-managed context, so the agent can carry out coding and general tasks in a terminal, browser, or desktop app.

### Features

- A descriptive system prompt of about 200 words that only explains how the loop works, where tools and memory files live, and what the meter shows - no workflow rules and no runtime reminders.
- The only tool exposed is `bash(command, timeout_s?)`; the model decides whether to run `rg`, `find`, or `python -m pytest`, sets each command's timeout, and can run jobs detached.
- The full transcript is written to `transcript.json` in the session directory, which the model can edit, prune, or compact with bash.
- A per-turn meter appends one line: turn number, context tokens, cumulative cost, and elapsed time - reporting only, no instructions. Automatic compaction is optional and off by default, with a last-resort summary only when context would no longer fit.
- Before the task the model sees about 0.35K tokens and one tool; on the human side there is a desktop app (beta), a browser interface (`freehand web`), and a terminal interface, with streaming Markdown, interrupt, sessions and resume, per-turn undo, model switching, cost/context display, and HTML export.
- `freehand acp` exposes the same agent over ACP v1 for editors and other local clients.

### Requirements

- Officially supports macOS and Linux. The CLI and web interface run under Windows WSL2; native Windows is 'coming soon'.
- PyPI installation requires Python 3.10+; the install script installs uv if missing and bundles Python 3.12.
- Desktop preview installers target macOS (Apple Silicon and Intel) and Linux (x64); building the desktop app from source requires Node 22.12 or later.

### Limitations

- The project is alpha and explicitly built for frontier models; with mid-tier models, first-party harnesses perform better.
- There is no sandbox and no approval prompt: commands run as you, with your files, network, credentials, and environment variables. Treat untrusted code with a container or VM; AGENTS.md and project skills load only in trusted folders.
- Only a single-agent loop is covered today; multi-agent subtask delegation and explicit time/money budgets are future work.
- Unsigned macOS builds require `xattr -cr /Applications/Freehand.app` before first open.

### Getting started

1. On macOS or Linux run the install script `curl -LsSf https://raw.githubusercontent.com/microsoft/FreeHand/main/install.sh | sh`, or use `pip install freehand-ai` (or `uv tool install freehand-ai`).
2. Sign in with `freehand login` (ChatGPT Plus/Pro, OpenAI API, Anthropic, etc.), then run `freehand` in your project directory. Use `freehand -c` to resume, `freehand -p 'fix the failing test'` for headless mode, and `freehand web` for the browser.
3. In-session, use `/model` to switch models, `/undo` to step back, and `/cost`, `/config`, `/help` for cost and settings. See the official usage docs for all commands.

### Review and sources

The documented AI task use was reviewed against the official README. The Star snapshot at 2026-12-14T16:01:11Z meets the total-Star threshold of 1,000. Recent activity: [2026-12-14 · commit](https://github.com/microsoft/FreeHand/commit/a5e3ebefb17393649549ff855551e4fd74bccadc) (Add copy and save actions to image previews #619). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/microsoft/FreeHand/blob/main/README.md)
- [Usage](https://github.com/microsoft/FreeHand/blob/main/docs/usage.md)
- [Security](https://github.com/microsoft/FreeHand/blob/main/docs/security.md)
- [Paper](https://arxiv.org/abs/2612.02442)
- [Project page](https://microsoft.github.io/FreeHand/)
- [PyPI](https://pypi.org/project/freehand-ai/)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/microsoft/FreeHand/commit/a5e3ebefb17393649549ff855551e4fd74bccadc) (2026-12-14T03:32:44Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490051&idx=1&sn=0e8f1e30428d95b9809f8e79efa125fa&chksm=e8be06dfdfc98fc92b885c9fc75a523d377aaf050174d6966edc288430e6ab6e47084b02a6f2)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-14T16:01:11.910134Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "freehand",
    "name": "Freehand",
    "repository": "microsoft/FreeHand",
    "repo_node_id": "R_kgDOVxeWWg",
    "category": "ai",
    "summary": {
      "zh-CN": "面向前沿模型的极简智能体运行框架，提供 CLI、Web、桌面端与 ACP 接口，仅用约 200 词提示词、单个 bash 工具及模型自管上下文执行任务。",
      "en": "Minimal agent harness with CLI, web, desktop, and ACP interfaces built on a ~200-word prompt, a single bash tool, token/cost metering, and self-edited transcript.json."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-14T16:01:11.910134Z",
        "en": "2026-12-14T16:01:11.910134Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把决策权交还模型的极简 Agent Harness：约 200 词提示、单个 bash 工具与模型自管上下文，用于运行前沿模型的编码与工作智能体任务。",
        "en": "A minimal agent harness that hands decisions back to the model: a ~200-word prompt, a single bash tool and model-managed context for running coding and work agents on frontier models."
      },
      "source_url": "https://github.com/microsoft/FreeHand/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/FreeHand/commit/a5e3ebefb17393649549ff855551e4fd74bccadc",
        "occurred_at": "2026-12-14T03:32:44Z",
        "reviewed_at": "2026-12-14T16:01:11.910134Z",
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
        "url": "https://github.com/microsoft/FreeHand/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490051&idx=1&sn=0e8f1e30428d95b9809f8e79efa125fa&chksm=e8be06dfdfc98fc92b885c9fc75a523d377aaf050174d6966edc288430e6ab6e47084b02a6f2"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "cli",
        "web-ui",
        "desktop-app",
        "ide-plugin"
      ],
      "capabilities": [
        "minimal-bash-agent-harness",
        "self-edited-transcript-context",
        "token-cost-turn-metering",
        "headless-prompt-execution",
        "acp-editor-integration"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code"
      ],
      "outputs": [
        "source-code",
        "json-yaml",
        "html-css"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "freehand web",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "microsoft/FreeHand",
    "repo_node_id": "R_kgDOVxeWWg",
    "stargazers_count": 11675,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-14T16:01:11.910134Z",
    "source_url": "https://api.github.com/repos/microsoft/FreeHand"
  }
}
```

</details>
