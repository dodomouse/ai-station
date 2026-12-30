# OpenGame

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[nexu-io/opengame](https://github.com/nexu-io/opengame)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5413 |
| 评估时间 / Evaluated at | 2026-12-04T16:00:30.267614Z |

## 中文

OpenGame 是开源的游戏创作工作台，把 DeepSeek、Claude Code、Codex 或本地编码 Agent 变成游戏开发工作室。它提供 25 款可玩模板和 22 个本地 Agent 接入，让 Agent 写代码、改场景、接入角色和配乐。

它帮助 AI 完成游戏开发任务：一键 Remix 保留已验证机制并替换美术主题，再由 Agent 做逻辑检查、平衡模拟、无头试玩和截图。

### 主要功能

- 25 款带完整源码与设计文档的可玩游戏模板，覆盖 3D、体素、动漫、像素和 9:16 竖屏类型。
- 一键 Remix 与 Re-style：保留玩法机制与通关规则，替换角色、场景和美术风格。
- 自动化逻辑检查、平衡模拟、无头浏览器试玩、封面与试玩视频生成。
- 通过 MCP 暴露 12 个 openmotion_game_* 工具，供 Agent 打开 Game Studio 并执行操作。
- 支持发布到多个游戏平台，并可导出 9:16 试玩广告。

### 环境要求

- Git、Git LFS、npm 与 Node.js 22.18+（CI 固定为 26.11.1）。
- 需要接入一个本地编码 Agent，并通过 Skills CLI 安装 opengame Skill。
- 代码、美术、视频、音乐、配音与 Three.js 3D 开源，采用 BYOA/BYOK 模式，自备 Agent 与 API Key。

### 使用限制

- 首次游玩或 Remix 模板会下载素材；部分模板（如 Tidebreaker）可离线运行。
- 仅安装 Skill 还不够，需完成本地 Studio 与 MCP 配置，Agent 才能调用工具。
- 图片、音乐或配音生成依赖相应服务与 Key；README 提供 OpenDesign Go 作为可选方案。

### 开始使用

1. 按 README 给本地 Agent 一条 setup 指令，并用 npx skills add 安装 opengame Skill。
2. 克隆仓库后依次运行 npm ci、npm run build:studio、npm start 启动本地 Studio。
3. 在 Game Studio 中挑选模板 Remix，或让 Agent 生成新游戏并检查、试玩、截图。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-04T16:00:30Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-12-04 · commit](https://github.com/nexu-io/opengame/commit/096d1ec71368232f56cd7efe906f6c1a15830577)。fix(studio): keep Design Studio workflows separate from OpenAds (#454)。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为本次准入条件。

- [Official README](https://github.com/nexu-io/opengame/blob/main/README.md)

## English

OpenGame is an open-source game-creation workbench that turns DeepSeek, Claude Code, Codex, or local coding agents into a game studio. It ships 25 playable templates and supports 22 local agents, letting agents write code, edit scenes, and add characters and music.

It helps AI complete game-development tasks: one-click Remix keeps proven mechanics while swapping art direction, then agents run logic checks, balance simulation, headless playtesting, and screenshots.

### Features

- 25 playable game templates with full source and design docs, spanning 3D, voxel, anime, pixel, and 9:16 portrait formats.
- One-click Remix and Re-style that preserve mechanics and win/loss rules while changing characters, worlds, and art.
- Automated logic checks, balance simulation, headless browser playtesting, cover art, and gameplay trailers.
- 12 openmotion_game_* tools exposed over MCP so agents can open Game Studio and drive it.
- Publishing to multiple game platforms and export of 9:16 playable ads.

### Requirements

- Git, Git LFS, npm, and Node.js 22.18+ (CI pins 26.11.1).
- A connected local coding agent, with the opengame Skill installed via the Skills CLI.
- Code, art, video, music, voice, and Three.js 3D are open source under a BYOA/BYOK model; bring your own agent and API keys.

### Limitations

- Playing or remixing a template downloads its assets on first use; some templates such as Tidebreaker work offline.
- Installing the Skill alone is insufficient; local Studio and MCP setup are needed before agents can call the tools.
- Image, music, or voice generation depends on external services and keys; the README offers OpenDesign Go as an option.

### Getting started

1. Give your local agent the setup instruction from the README and install the opengame Skill with npx skills add.
2. Clone the repository, then run npm ci, npm run build:studio, and npm start to launch the local Studio.
3. Pick a template in Game Studio to Remix, or ask the agent to build a new game, then check, playtest, and capture screenshots.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-04T16:00:30Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-04 · commit](https://github.com/nexu-io/opengame/commit/096d1ec71368232f56cd7efe906f6c1a15830577), fix(studio): keep Design Studio workflows separate from OpenAds (#454).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/nexu-io/opengame/blob/main/README.md)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/nexu-io/opengame/commit/096d1ec71368232f56cd7efe906f6c1a15830577) (2026-12-04T10:14:04Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538941&idx=1&sn=6c04462ac32a533255973dcb78036af3&chksm=f9a28b34ced50222ef78da88436873f703781bbe9850faf73fb86597063f5adfbb903ef2bdf7)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-04T16:00:30.267614Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "opengame",
    "name": "OpenGame",
    "repository": "nexu-io/opengame",
    "repo_node_id": "R_kgDOV7c0bQ",
    "category": "development",
    "summary": {
      "zh-CN": "集成 Web 工作台、Agent Skill 与 12 项 MCP 工具的开源游戏开发平台，提供 25 款可 Remix 的 2D/3D 模板与无头自动试玩。",
      "en": "Open-source game-creation studio, Agent Skill, and 12-tool MCP server offering 25 remixable 2D/Three.js templates, balance simulation, and headless browser playtesting."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-04T16:00:30.267614Z",
        "en": "2026-12-04T16:00:30.267614Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把编码 Agent 变成游戏创作工作台，提供可 Remix 的游戏模板、MCP 工具与自动测试。",
        "en": "Turns coding agents into a game-creation studio with remixable templates, MCP tools, and automated testing."
      },
      "source_url": "https://github.com/nexu-io/opengame/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/nexu-io/opengame/commit/096d1ec71368232f56cd7efe906f6c1a15830577",
        "occurred_at": "2026-12-04T10:14:04Z",
        "reviewed_at": "2026-12-04T16:00:30.267614Z",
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
        "url": "https://github.com/nexu-io/opengame/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538941&idx=1&sn=6c04462ac32a533255973dcb78036af3&chksm=f9a28b34ced50222ef78da88436873f703781bbe9850faf73fb86597063f5adfbb903ef2bdf7"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "web-ui",
        "mcp-server",
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "agentic-game-studio-workbench",
        "playable-2d-3d-template-remixing",
        "automated-balance-logic-simulation",
        "headless-browser-playtest-capture"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code",
        "image",
        "audio"
      ],
      "outputs": [
        "source-code",
        "html-css",
        "video",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "windows",
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-api-key",
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "nexu-io/opengame",
    "repo_node_id": "R_kgDOV7c0bQ",
    "stargazers_count": 5413,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-04T16:00:30.267614Z",
    "source_url": "https://api.github.com/repos/nexu-io/opengame"
  }
}
```

</details>
