# MengTo Skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[MengTo/Skills](https://github.com/MengTo/Skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 13236 |
| 评估时间 / Evaluated at | 2026-12-23T04:00:17.144272Z |

## 中文

MengTo/Skills（Agent Skills）是从落地页、游戏与影片项目开源出来的技能集合。每个技能以 `SKILL.md` 文件组织，配合目标页面或场景说明交给 Codex、Claude Code、Cursor 等编码代理使用，为具体 AI 构建任务提供可重复的操作步骤、约束、示例与避坑指南。

技能按文件夹与纯 Markdown 组织，覆盖 Web 设计、3D、游戏开发、UI、视频剪辑、程序化影片与工作流等类别，帮助代理完成可复用的设计方向和代码实现。

### 主要功能

- Web 与 3D 交互技能：如 Project Scan UI、Rain on Controls、Hover Particle Dissolve、Interactive Topography、Endless Riding Parallax、Scroll Fisheye Dolly Zoom 等，附带页面效果说明与实现方法。
- 游戏开发技能：Boss 战、视频转动画、程序化地牢、像素游戏与着色器、角色绑定、游戏特效等，部分含可打开试玩且无需安装的起点示例。
- 程序化影片与视频编辑技能：第一人称镜头运动、手部与道具动画、镜头转场、从项目历史规划 YouTube 教程等。
- 提供按类别的技能索引、可运行演示与复现提示（DEMOS.md）、截图画廊（SCREENSHOTS.md）以及从屏幕录制或 HTML 生成提示词的工作流。

### 环境要求

- 基础必需：一个能读取 Markdown 技能文件的 AI 编码代理（如 Codex、Claude Code、Cursor 或其他支持 `SKILL.md` 的代理），以及本项目对应技能文件夹；使用技能本身不需要统一安装某个运行时包，官方未规定单一必需版本。
- 按具体技能所需：部分示例围绕 Three.js、浏览器预览、JavaScript 测试或作者创作时使用的生成工具展开，应按所选技能的说明准备对应前端或浏览器环境，并非所有技能都要求同一套依赖。
- 可选：按代理类型选择接入方式，如 Codex 加载 `SKILL.md`、Claude Code 在 `CLAUDE.md` 中引用或复制到 Claude skills 目录、Cursor 指向特定技能文件夹。

### 使用限制

- 这是一套面向代理的操作规程与代码片段，不是可直接运行的独立应用；效果取决于所用模型、目标项目和代理遵循说明的能力。
- 部分技能说明引用了外部模型、素材或创作工具作为背景参考，并不等于运行该技能必须拥有这些服务或密钥。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 浏览[按类别的技能索引](https://github.com/MengTo/Skills/tree/main/agent-skills)或[官方 README](https://github.com/MengTo/Skills/blob/main/README.md)，选择与目标页面或场景最匹配的 `SKILL.md`。
2. 将该技能链接或文件夹提供给 Codex、Claude Code、Cursor 等代理作为工作上下文，并附上要构建的页面或场景描述；按 [Agent support](https://github.com/MengTo/Skills/blob/main/README.md) 的说明选择对应代理的加载方式。
3. 需要对照效果时参考[可运行演示与复现提示](https://github.com/MengTo/Skills/blob/main/DEMOS.md)和[截图画廊](https://github.com/MengTo/Skills/blob/main/SCREENSHOTS.md)。

### 收录与来源

Star 快照 13236（2026-12-23T04:00:17.144272Z），满足总量 ≥1,000 条件；近期活动：[2026-12-21 · commit](https://github.com/MengTo/Skills/commit/e822e1e038c94172ed35ecf986c81249795bb7a8)（在 Skills 介绍中链接 DesignCode 课程）。许可不作为准入条件。

- [Official README](https://github.com/MengTo/Skills/blob/main/README.md)
- [Skill index](https://github.com/MengTo/Skills/tree/main/agent-skills)
- [Demos and recreation prompts](https://github.com/MengTo/Skills/blob/main/DEMOS.md)

## English

MengTo/Skills (Agent Skills) is an open-source collection of skills distilled from landing pages, games, and films. Each `SKILL.md` gives Codex, Claude Code, Cursor, and other coding agents a repeatable way to tackle a page or scene, with steps, constraints, examples, and guardrails.

Skills are plain Markdown in folders, spanning web design, 3D, game development, UI, video editing, procedural film, and workflows, helping agents deliver reusable design direction and implementation.

### Features

- Web and 3D interaction skills such as Project Scan UI, Rain on Controls, Hover Particle Dissolve, Interactive Topography, Endless Riding Parallax, and Scroll Fisheye Dolly Zoom, with effect descriptions and implementation methods.
- Game development skills covering bosses, video-to-animations, procedural dungeons, pixel games and shaders, character rigs, and game VFX; some include playable starters with no install.
- Procedural filmmaking and video-editing skills for first-person camera motion, hands and props, shot transitions, and turning project history into a tutorial plan.
- A category index, runnable demos and recreation prompts (DEMOS.md), a screenshot gallery (SCREENSHOTS.md), and capture-to-prompt workflows.

### Requirements

- Base requirement: an AI coding agent that can read Markdown skill files (Codex, Claude Code, Cursor, or another `SKILL.md`-compatible agent) plus the relevant skill folder. Using the skills does not require one shared runtime package, and the README does not mandate a single version.
- Per-skill needs: some examples are built around Three.js, browser previews, JavaScript tests, or generation tools used while authoring; prepare only the frontend or browser environment described by the skill you choose, not every dependency across the library.
- Optional integration: load `SKILL.md` in Codex, reference it from `CLAUDE.md` or copy it into a Claude skills setup, or point Cursor rules or chat context at a specific skill folder.

### Limitations

- This is a set of agent procedures and code snippets, not a standalone runnable application; results depend on the model, target project, and how faithfully the agent follows the instructions.
- Creation notes may mention external models, assets, or tools as background context; that does not make those services or keys mandatory to run a skill.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Browse the [category skill index](https://github.com/MengTo/Skills/tree/main/agent-skills) or the [Official README](https://github.com/MengTo/Skills/blob/main/README.md) and pick the `SKILL.md` closest to your target page or scene.
2. Give that skill link or folder to Codex, Claude Code, Cursor, or another agent as working context together with the page or scene brief, following the Agent support guidance in the [Official README](https://github.com/MengTo/Skills/blob/main/README.md).
3. Compare results with the [runnable demos and recreation prompts](https://github.com/MengTo/Skills/blob/main/DEMOS.md) and [screenshot gallery](https://github.com/MengTo/Skills/blob/main/SCREENSHOTS.md).

### Review and sources

Star snapshot 13236 at 2026-12-23T04:00:17.144272Z, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-21 · commit](https://github.com/MengTo/Skills/commit/e822e1e038c94172ed35ecf986c81249795bb7a8), linking to DesignCode courses in the Skills introduction. Licensing is not an admission criterion.

- [Official README](https://github.com/MengTo/Skills/blob/main/README.md)
- [Skill index](https://github.com/MengTo/Skills/tree/main/agent-skills)
- [Demos and recreation prompts](https://github.com/MengTo/Skills/blob/main/DEMOS.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/MengTo/Skills/commit/e822e1e038c94172ed35ecf986c81249795bb7a8) (2026-12-21T09:29:35Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T04:00:17.144272Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "mengto-skills",
    "name": "MengTo Skills",
    "repository": "MengTo/Skills",
    "repo_node_id": "R_kgDORHhxQA",
    "category": "development",
    "summary": {
      "zh-CN": "面向 Codex、Claude Code 与 Cursor 的 Markdown 技能库，覆盖 3D 场景、Web 交互、游戏与程序化视频。",
      "en": "Markdown SKILL.md library for Codex, Claude Code, and Cursor offering reusable playbooks for Three.js 3D scenes, web UI motion, game dev, and procedural film."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T04:00:17.144272Z",
        "en": "2026-12-23T04:00:17.144272Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向 Codex、Claude Code、Cursor 等编码代理的 Markdown 技能库，提供 3D 场景、Web 交互、游戏开发与程序化视频的可复用实现步骤和示例。",
        "en": "A Markdown skill library for coding agents such as Codex, Claude Code, and Cursor, with reusable procedures and examples for 3D scenes, web interaction, game development, and procedural film."
      },
      "source_url": "https://github.com/MengTo/Skills/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/MengTo/Skills/commit/e822e1e038c94172ed35ecf986c81249795bb7a8",
        "occurred_at": "2026-12-21T09:29:35Z",
        "reviewed_at": "2026-12-23T04:00:17.144272Z",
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
        "url": "https://github.com/MengTo/Skills/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "threejs-3d-web-skills",
        "interactive-ui-motion-recipes",
        "game-dev-shader-workflows",
        "procedural-film-choreography"
      ],
      "inputs": [
        "natural-language-prompt",
        "markdown",
        "html-css"
      ],
      "outputs": [
        "source-code",
        "html-css",
        "3d-mesh-scene",
        "video"
      ],
      "platforms": [
        "cross-platform",
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "MengTo/Skills",
    "repo_node_id": "R_kgDORHhxQA",
    "stargazers_count": 13236,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T04:00:17.144272Z",
    "source_url": "https://api.github.com/repos/MengTo/Skills"
  }
}
```

</details>
