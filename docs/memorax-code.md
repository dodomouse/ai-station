# MemoraX Code

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[memorax-ai/memorax-code](https://github.com/memorax-ai/memorax-code)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2306 |
| 评估时间 / Evaluated at | 2026-12-10T16:01:08.725375Z |

## 中文

MemoraX Code 是面向 AI 编码智能体的长期记忆插件，把工程经验、仓库知识和协作偏好保存为后续任务仍可检索的记忆。口号是「Never lose context. Never start over.」。它的目标不是记住一切，而是带回与当前任务相关的少量记忆，让智能体更快进入有效的调查与验证路径。

它帮助 AI 完成具体任务：在跨会话、跨智能体的开发中保留并召回架构约束、失败方案、回归检查和流程偏好，减少重复解释背景。

### 主要功能

- 后台写回：从已完成的对话轮次提取可复用知识，写入 Coding Memory，无需手动说「记住这个」。
- 偏好延续：记录 User Profile 偏好，并按配置节奏注入后续任务。
- 过程记忆（Procedure Memory）：记录可复用的任务流程，在后续任务中按提醒节奏列出主题供智能体读取。
- 仓库记忆（Repo Memory）：维护架构地图、模块归属、入口与 commit/PR/issue 证据，并做后台基线维护。
- 主动记忆控制：通过自带的 skill 或 CLI 搜索、添加、显式遗忘指定记忆。
- 五类记忆边界：Coding Memory、Repo Memory、Work Memory、Personal Memory、Procedure Memory。
- 客户端集成：支持 Codex、Claude Code、CodeBuddy CLI、WorkBuddy、DeepSeek Harness、OpenCode、Trae、Cursor、Qoder、Antigravity、Pi 共 11 个编码客户端。
- 本地可观测：通过本地 trace 与对账记录检查检索与写回状态。

### 环境要求

- Node.js 20+（推荐 24 LTS），并安装至少一个受支持的编码客户端。
- Pi 需要 @earendil-works/pi-coding-agent 1.8.0 且 Node.js 22.19.0+；DeepSeek Harness 当前版本要求 Node.js ^22.19.0 || >=24.0.0，且 npm CLI 安装需 pnpm 在 PATH 中。
- Linux 访客凭据需要 libsecret 的 /usr/bin/secret-tool 以及当前用户会话中可用的 Secret Service。
- Remote SSH、WSL、Dev Container 场景需与编码代理安装在同一环境；记忆搜索与写回需要联网。

### 使用限制

- 安装命令只负责安装包，不会自动启动交互式配置，必须单独执行 setup。
- 不要使用 --ignore-scripts，安装脚本负责安全停止并恢复正在运行的 managed Backend。
- 记忆是参考而非结论：代码持续变化，智能体仍需读取最新代码、运行测试后再决定是否采用；无差别复用旧经验可能导致失败。
- 目标不是记住一切；只有与当前任务相关的少量记忆会被召回。
- Personal Memory 与 Procedure Memory 是用户级全局记忆，位于 $MEMORAX_CODE_HOME/personal-memory/，不属于某个仓库。
- memorax-code status 不发送测试请求；注册账号前需先用 memorax-code account --show-mark-id 取得 Mark ID，注册后无法补绑。
- 配置文件 ~/.memorax-code/config.toml 含 API Key，须保密，不要粘贴到聊天或公开 issue。

### 开始使用

1. 准备 Node.js 20+ 与受支持的编码客户端，执行 npm install -g @memorax/memorax-code。
2. 执行 memorax-code setup --existing-account 连接账号，或直接 memorax-code setup 使用 90 天访客模式。
3. 重启或刷新编码客户端，在项目目录运行 memorax-code --version、memorax-code status、memorax-cli status 验证。
4. 按官方跨会话示例克隆 SWE-agent/test-repo，在新会话依次构建 Repo Memory、复盘历史 issue、记住工程经验，关闭后再开新会话召回经验。

### 收录与来源

AI 任务用途已依据官方 README 与项目描述核对。Star 为 2026-12-10T16:01:08.725375Z 的快照，达到总量 ≥1,000 条件。近期活动：2026-12-10 的合并提交（release 0.1.28）。本次为文档复核，未安装或运行上游项目。许可不作为准入条件。

- [Official README](https://github.com/memorax-ai/memorax-code/blob/main/README.md)
- [Configuration docs](https://github.com/memorax-ai/memorax-code/blob/main/docs/configuration.md)
- [Troubleshooting](https://github.com/memorax-ai/memorax-code/blob/main/docs/troubleshooting.md)

## English

MemoraX Code is a long-term memory plugin for AI coding agents. It saves engineering experience, repository knowledge, and collaboration preferences as memory that stays useful in later tasks. Its slogan is "Never lose context. Never start over." The goal is not to remember everything, but to bring back the small amount of memory relevant to the current task so the agent reaches useful investigation and validation sooner.

It helps AI complete concrete tasks by preserving and recalling architecture constraints, failed approaches, regression checks, and procedure preferences across sessions and agents, reducing repeated re-explanation of context.

### Features

- Background memory writeback: extracts reusable knowledge from completed turns into Coding Memory without a manual "remember this".
- Preference continuity: records User Profile preferences and injects them into future tasks on a configured cadence.
- Procedure Memory: records reusable task procedures and lists saved topics by filename, title, and when to use them on a reminder cadence.
- Repo Memory: maintains architecture maps, module ownership, entry points, and commit/PR/issue evidence with background baseline maintenance.
- Active memory control: search and add memory through the bundled skill or CLI, and explicitly forget named entries.
- Five clear memory boundaries: Coding, Repo, Work, Personal, and Procedure Memory.
- Client integration: supports 11 coding clients — Codex, Claude Code, CodeBuddy CLI, WorkBuddy, DeepSeek Harness, OpenCode, Trae, Cursor, Qoder, Antigravity, and Pi.
- Local observability: inspect retrieval and writeback status through local trace and reconciliation records.

### Requirements

- Node.js 20+ (24 LTS recommended) and at least one supported coding client.
- Pi requires @earendil-works/pi-coding-agent 1.8.0 with Node.js 22.19.0+. DeepSeek Harness currently requires Node.js ^22.19.0 || >=24.0.0, and npm CLI installations need pnpm on PATH.
- Linux guest credentials require /usr/bin/secret-tool from libsecret and an available Secret Service in the current user session.
- For Remote SSH, WSL, or Dev Containers, install in the same environment as the coding agent. Memory search and writeback require network access.

### Limitations

- Installing the package does not start interactive setup; you must run setup separately.
- Do not use --ignore-scripts; npm lifecycle scripts safely stop and restore an existing running managed Backend.
- Memory is a reference, not a conclusion: code keeps changing, so the agent still needs to read current code and run tests before applying past experience; unfiltered reuse can cause failures.
- The goal is not to remember everything; only memory relevant to the current task is recalled.
- Personal and Procedure Memory are user-global under $MEMORAX_CODE_HOME/personal-memory/, not per-repository.
- memorax-code status does not send a test request; obtain a Mark ID with memorax-code account --show-mark-id before registering an account, since it cannot be attached afterward.
- The config file ~/.memorax-code/config.toml contains your API key; keep it private and never paste it into chats or public issues.

### Getting started

1. Prepare Node.js 20+ and a supported coding client, then run npm install -g @memorax/memorax-code.
2. Run memorax-code setup --existing-account to connect an account, or memorax-code setup for 90-day guest mode.
3. Restart or refresh the coding client, then verify in the project directory with memorax-code --version, memorax-code status, and memorax-cli status.
4. Follow the official cross-session example: clone SWE-agent/test-repo, build Repo Memory, review a historical issue, and save an engineering lesson in one session; then start a new session in the same repo and recall the lesson.

### Review and sources

The documented AI task use was reviewed against the official README and project description. The Star snapshot at 2026-12-10T16:01:08.725375Z meets the total-Star threshold of 1,000. Recent activity: a merge commit on 2026-12-10 (release 0.1.28). This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

- [Official README](https://github.com/memorax-ai/memorax-code/blob/main/README.md)
- [Configuration docs](https://github.com/memorax-ai/memorax-code/blob/main/docs/configuration.md)
- [Troubleshooting](https://github.com/memorax-ai/memorax-code/blob/main/docs/troubleshooting.md)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/memorax-ai/memorax-code/commit/24fd5769a2cbb8602d82b07bfadfdc3ecfd8addc) (2026-12-10T02:21:43Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489924&idx=1&sn=74c41a91623c76335bcf293de195f0d8&chksm=e8be0558dfc98c4ed71694fb5d36f7a3bbc1c2acf2c366989f78808580d33beb68eb4847060b)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-10T16:01:08.725375Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "memorax-code",
    "name": "MemoraX Code",
    "repository": "memorax-ai/memorax-code",
    "repo_node_id": "R_kgDOTpy2mA",
    "category": "ai",
    "summary": {
      "zh-CN": "面向 Codex、Claude Code 等 11 款编码客户端的 CLI 与技能记忆插件，支持跨会话自动沉淀并检索仓库架构、流程记忆与工程经验。",
      "en": "CLI and skill plugin providing cross-session, cross-agent engineering memory (repo maps, procedures, preferences, and past fixes) across 11 AI coding harnesses."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-10T16:01:08.725375Z",
        "en": "2026-12-10T16:01:08.725375Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编码智能体提供跨会话、跨智能体的长期项目记忆，保存工程经验与仓库知识供后续任务检索复用。",
        "en": "Provides long-term project memory for AI coding agents, preserving engineering experience and repository knowledge for retrieval in later sessions."
      },
      "source_url": "https://github.com/memorax-ai/memorax-code/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/memorax-ai/memorax-code/commit/24fd5769a2cbb8602d82b07bfadfdc3ecfd8addc",
        "occurred_at": "2026-12-10T02:21:43Z",
        "reviewed_at": "2026-12-10T16:01:08.725375Z",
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
        "url": "https://github.com/memorax-ai/memorax-code/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489924&idx=1&sn=74c41a91623c76335bcf293de195f0d8&chksm=e8be0558dfc98c4ed71694fb5d36f7a3bbc1c2acf2c366989f78808580d33beb68eb4847060b"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-memory-context",
      "interfaces": [
        "cli",
        "agent-skill",
        "ide-plugin"
      ],
      "capabilities": [
        "cross-agent-coding-memory",
        "repository-architecture-recall",
        "reusable-procedure-memory",
        "background-turn-extraction",
        "explicit-memory-search-forget"
      ],
      "inputs": [
        "text",
        "source-code",
        "markdown"
      ],
      "outputs": [
        "text",
        "markdown",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "memorax-code setup",
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "memorax-ai/memorax-code",
    "repo_node_id": "R_kgDOTpy2mA",
    "stargazers_count": 2306,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-10T16:01:08.725375Z",
    "source_url": "https://api.github.com/repos/memorax-ai/memorax-code"
  }
}
```

</details>
