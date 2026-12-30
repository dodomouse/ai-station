# Awesome GameDev Agent Skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 19318 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:10.358666Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:03.692480Z |

## 中文

`awesome-gamedev-agent-skills` 是面向 Claude Code、Codex、Cursor、GitHub Copilot 与 Gemini CLI 等 AI 编码智能体的 Apache-2.0 开源游戏开发技能集（Agent Skills），内置 1 个调度路由技能（`router/SKILL.md`）与横跨 12 款游戏引擎及多游戏品类的 82 项专业开发技能。

项目覆盖 Godot、Unity、Unreal、Bevy、Phaser、three.js、Roblox 等引擎以及 RPG、解谜、卡牌、Roguelike、平台跳跃、FPS 等类型化技能，并在 3.0 起引入 **Game Loop** 工作流：支持从粗略创意出发自动选型引擎、构建可玩原型并通过试玩循环持续迭代，或在既有工程中保持原有引擎及版本规范。

### 主要功能

- **82 项跨引擎与品类技能 + 智能路由（`router`）**：通过 `router/SKILL.md` 按当前游戏工程与任务需求自动分派对应引擎（Godot、Unity、Unreal、Bevy、Phaser、three.js、Roblox 等共 12 款引擎）或游戏类型（`skills/genres/*`）技能。
- **Game Loop 创意到可玩闭环**：引导编码智能体将自然语言想法转化为可运行游戏并通过试玩反馈持续打磨；在存量项目中自动遵循既有引擎与版本约束。
- **一行命令或插件快速接入**：支持通过 `npx skills add gamedev-skills/awesome-gamedev-agent-skills -y` 安装到任意支持 Agent Skills 的工程，同时提供 Claude Code 插件（`.claude-plugin`）在每次会话开始时自动注入路由指令。

### 环境要求

- 通过命令行安装技能包需 Node.js `npx` 环境，以及支持 Agent Skills 规范的编码智能体（如 Claude Code、Codex、Cursor、Gemini CLI、GitHub Copilot 等）。
- 实际编译、预览或试玩具体游戏工程时，本机需安装目标游戏引擎或 Web/语言工具链（如 Godot、Unity、Unreal、Rust/Bevy 或 Node.js/three.js/Phaser）。

### 使用限制

- 本仓库提供的是结构化 `SKILL.md` 领域技能、路由规则、模板（`templates/`）与评测套件（`evals/`），不包含各游戏引擎二进制本体或受版权保护的商业美术/音频素材。
- 使用 `npx skills add` 方式安装后，需在项目的 `AGENTS.md`（Gemini CLI 为 `GEMINI.md`，Claude Code 为 `CLAUDE.md`）中添加加载 `router` 技能的引导行，智能体才会在未显式点名时自动路由技能。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在游戏工程根目录运行 `npx skills add gamedev-skills/awesome-gamedev-agent-skills -y` 安装技能集（Claude Code 用户也可运行 `claude plugin install gamedev --marketplace gamedev-skills/awesome-gamedev-agent-skills`）。
2. 在工程指令文件（`AGENTS.md`、`CLAUDE.md` 或 `GEMINI.md`）中加入官方路由提示：`For any game-development task, load the router skill first and follow the skill it points to.`。
3. 开启新会话向编码智能体描述新游戏创意（触发 Game Loop）或具体引擎功能需求（如手感调优、音频系统、关卡逻辑）。

### 收录与来源

AI 任务用途已依据官方文档与仓库内 `SKILL.md` 文件树核对。Star 为 2026-12-30T04:01:03.692480Z 的 GitHub API 快照（19318），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-27 · commit](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/commit/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1)（`Merge pull request #131 from gamedev-skills/docs/changelog-dec-27`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/README.md)
- [路由技能 / Router Skill (`router/SKILL.md`)](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/router/SKILL.md)
- [技能目录站点 / Browse skills](https://gamedev-skills.github.io/awesome-gamedev-agent-skills/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/gamedev-skills/awesome-gamedev-agent-skills)

## English

`awesome-gamedev-agent-skills` is an Apache-2.0-licensed collection of 82 game-development Agent Skills plus an automatic skill router (`router/SKILL.md`) for Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, and other compatible coding agents across 12 game engines.

Covering Godot, Unity, Unreal, Bevy, Phaser, three.js, Roblox, and five additional engines alongside genre playbooks (RPG, puzzle, card game, roguelike, platformer, FPS), it also introduces **Game Loop** to turn rough game ideas into playable builds refined iteratively through playtests while respecting engine versions in existing projects.

### Features

- **82 skills across 12 engines with automatic routing**: Uses `router/SKILL.md` to select engine-specific and genre-specific (`skills/genres/*`) skills tailored to the active project.
- **Game Loop workflow**: Guides coding agents from an initial concept to engine selection, playable implementation, and playtest-driven iteration.
- **One-command CLI and Claude Code plugin setup**: Installs via `npx skills add gamedev-skills/awesome-gamedev-agent-skills -y` or via `.claude-plugin` (`claude plugin install gamedev --marketplace gamedev-skills/awesome-gamedev-agent-skills`).

### Requirements

- Node.js (`npx`) for command-line skill installation and a compatible AI coding agent supporting the Agent Skills format.
- Target game engine toolchains (such as Godot, Unity, Unreal, Rust/Bevy, or Node.js web tooling for Phaser/three.js) must be installed separately to build and run generated games.

### Limitations

- Ships structured `SKILL.md` instructions, templates (`templates/`), and evaluations (`evals/`), not game engine binaries or commercial 3D/audio asset packs.
- When installed via `npx skills add` rather than the Claude Code plugin, projects need the documented `router` instruction line added to `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md` for automatic skill routing.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Run `npx skills add gamedev-skills/awesome-gamedev-agent-skills -y` in your project folder (or install the Claude Code plugin via `claude plugin install gamedev --marketplace gamedev-skills/awesome-gamedev-agent-skills`).
2. Add the router directive (`For any game-development task, load the router skill first and follow the skill it points to.`) to `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md` as appropriate for your agent.
3. Start a new agent session and describe either a new game concept for Game Loop or a targeted gameplay/engine feature.

### Review and sources

The documented AI task use was reviewed against the official README and `router/SKILL.md`. The Star snapshot at 2026-12-30T04:01:03.692480Z records 19318 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-27 · commit](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/commit/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1) (`Merge pull request #131 from gamedev-skills/docs/changelog-dec-27`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/README.md)
- [路由技能 / Router Skill (`router/SKILL.md`)](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/router/SKILL.md)
- [技能目录站点 / Browse skills](https://gamedev-skills.github.io/awesome-gamedev-agent-skills/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/gamedev-skills/awesome-gamedev-agent-skills)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:10.358666Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "awesome-gamedev-agent-skills",
    "name": "Awesome GameDev Agent Skills",
    "repository": "gamedev-skills/awesome-gamedev-agent-skills",
    "repo_node_id": "R_kgDOTDo3lw",
    "category": "development",
    "summary": {
      "zh-CN": "覆盖 Godot、Unity、Unreal、Bevy、Phaser、three.js 与 Roblox 等 12 款引擎的 82 项开源游戏开发 Agent Skills，内置自动路由技能与 Game Loop 试玩迭代工作流。",
      "en": "Apache-2.0 collection of 82 game-development Agent Skills across 12 engines (Godot, Unity, Unreal, Bevy, Phaser, three.js, Roblox, and more) with a project-aware `router` skill and Game Loop playtest workflow."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:10.358666Z",
        "en": "2026-12-30T04:01:10.358666Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 Claude Code、Codex、Cursor、Gemini CLI 等编码智能体提供可通过 npx skills add 一键安装的 82 项游戏引擎与品类技能、router 自动分发器及 Game Loop 闭环工作流。",
        "en": "Equips Claude Code, Codex, Cursor, Gemini CLI, and Copilot with 82 installable game-engine and genre `SKILL.md` playbooks, an automatic `router` skill, and the Game Loop prototyping workflow."
      },
      "source_url": "https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/gamedev-skills/awesome-gamedev-agent-skills/commit/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1",
        "occurred_at": "2026-12-27T18:47:32Z",
        "reviewed_at": "2026-12-30T04:01:10.358666Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的合并提交（Merge pull request #131），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub merge commit (Merge pull request #131) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/README.md"
      },
      {
        "title": "路由技能 / Router Skill (router/SKILL.md)",
        "url": "https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/router/SKILL.md"
      },
      {
        "title": "技能目录站点 / Browse skills",
        "url": "https://gamedev-skills.github.io/awesome-gamedev-agent-skills/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/gamedev-skills/awesome-gamedev-agent-skills"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "ide-plugin"
      ],
      "capabilities": [
        "multi-engine-gamedev-agent-skills",
        "project-aware-skill-router",
        "iterative-game-loop-playtest-workflow",
        "godot-unity-unreal-bevy-phaser-threejs-playbooks"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code",
        "markdown"
      ],
      "outputs": [
        "source-code",
        "markdown"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx skills add gamedev-skills/awesome-gamedev-agent-skills -y",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "gamedev-skills/awesome-gamedev-agent-skills",
    "repo_node_id": "R_kgDOTDo3lw",
    "stargazers_count": 19318,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:03.692480Z",
    "source_url": "https://api.github.com/repos/gamedev-skills/awesome-gamedev-agent-skills"
  }
}
```

</details>
