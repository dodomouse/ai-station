# pixelfx

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[patch-gg/pixelfx](https://github.com/patch-gg/pixelfx)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 9876 |
| 评估时间 / Evaluated at | 2026-11-29T16:00:59.822270Z |

## 中文

pixelfx 是一套 244 种像素风特效与动画，每一种都是一小段代码，涵盖火焰、爆炸、魔法、天气、UI 与拾取物。特效可在线试玩、换色、镜像，用于浏览器游戏，或导出为任意引擎可用的精灵表。项目还附带一个 Claude Code skill，让 Agent 像挑剔的像素画师一样创建特效：起草、渲染、观察、打磨。

涉及角色的特效会演出动作，12 套完整招式把特效串成从蓄力到收招的攻击。

### 主要功能

- 244 个特效按类别组织（火焰、爆炸、水、冰、闪电、科幻、近战、投射物、UI、拾取物等），每个特效是 src/fx 下的一个 JS 文件。
- 浏览器游戏中直接引用代码，无依赖：npm i github:patch-gg/pixelfx；支持 canvas、Phaser、PixiJS、Kaplay、three.js。
- 其它引擎用 node tools/render.mjs 加 --sheet 导出透明 PNG 精灵表与 Aseprite 风格 JSON，供 Godot、Unity、GameMaker 等导入。
- 任意特效可用 palette 换色，不必改代码。
- Claude Code skill：用 /plugin marketplace add patch-gg/pixelfx 与 /plugin install pixelfx@pixelfx 安装，或复制 skills/pixelfx 到 ~/.claude/skills/，让 Agent 查找、使用、导出与新建特效。
- 自建特效：node tools/new.mjs、render.mjs、check.mjs，配合 docs/AUTHORING.md。

### 环境要求

- 浏览器游戏使用需 Node 环境安装依赖；导出精灵表需运行随仓库提供的 Node 脚本（tools/render.mjs、tools/sheets.mjs、tools/act.mjs）。
- Claude Code skill 需 Claude Code 环境，通过插件市场或复制 skills/pixelfx 安装。
- 仓库以 JavaScript 代码存储特效，无图片资源。

### 使用限制

- 导出精灵表的引擎导入依赖目标引擎的 Aseprite/图集导入器（如 Phaser atlas、Godot 与 Unity 的 Aseprite 导入）。
- 在 Patch 上发布浏览器游戏需要 Windows PC 上运行 Patch Desktop，用来先试玩一次再上线。
- 补丁字体（Patch Pixel font）不在 MIT 许可范围内，见 NOTICE.md。

### 开始使用

1. 用 npm i github:patch-gg/pixelfx 安装，在浏览器游戏中按 README 示例用 createFrame、createFx、composite 渲染单个特效。
2. 用 node tools/render.mjs ice/frost-nova --sheet 导出精灵表供其它引擎使用；用 palette 选项换色。
3. 安装 Claude Code skill 后，用自然语言请求 Agent 添加、导出或新建特效，例如添加冰霜新星或导出火焰与爆炸类别。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-11-29T16:00:59.822270Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-11-12 · commit](https://github.com/patch-gg/pixelfx/commit/5294518ce7c72e48b6100a744596e0acf57f2826)，Link pixelfx's page on Patch (#13)。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为准入条件。

- [Official README](https://github.com/patch-gg/pixelfx/blob/main/README.md)
- [Gallery](https://patch-gg.github.io/pixelfx/)
- [Catalog](https://github.com/patch-gg/pixelfx/blob/main/docs/CATALOG.md)

## English

pixelfx is 244 pixel art effects and animations, each a small piece of code, covering fire, explosions, magic, weather, UI and pickups. Play them live, recolor and mirror them, drop them into a browser game, or export sprite sheets for any engine. It also ships a Claude Code skill that makes new effects the way a picky pixel artist would: draft, render, look, refine.

Effects involving a character are acted out, and 12 moves chain effects into attacks from wind-up to recovery.

### Features

- 244 effects organized by category (fire, explosions, water, ice, lightning, sci-fi, melee, projectiles, UI, pickups and more), each a JS file under src/fx.
- In browser games, use the code with no dependencies: npm i github:patch-gg/pixelfx; works with canvas, Phaser, PixiJS, Kaplay and three.js.
- For other engines, run node tools/render.mjs with --sheet to export a transparent PNG sprite sheet and Aseprite-style JSON for Godot, Unity, GameMaker and others.
- Any effect takes a palette so a fire can burn blue without touching its code.
- Claude Code skill: install with /plugin marketplace add patch-gg/pixelfx and /plugin install pixelfx@pixelfx, or copy skills/pixelfx to ~/.claude/skills/, teaching the agent to find, use, export and make effects.
- Authoring: node tools/new.mjs, render.mjs, check.mjs, with docs/AUTHORING.md.

### Requirements

- Browser use needs a Node environment to install the package; sprite export needs the bundled Node scripts (tools/render.mjs, tools/sheets.mjs, tools/act.mjs).
- The Claude Code skill needs Claude Code, installed via the plugin marketplace or by copying skills/pixelfx.
- Effects are stored as JavaScript code with no image assets in the repo.

### Limitations

- Engine import of sprite sheets depends on the target engine's Aseprite/atlas importer (Phaser atlas, Godot and Unity Aseprite importers).
- Publishing a game on Patch needs Patch Desktop running on a Windows PC, which plays the game once before it goes live.
- The Patch Pixel font is not covered by the MIT license; see NOTICE.md.

### Getting started

1. Install with npm i github:patch-gg/pixelfx and render a single effect in a browser game using createFrame, createFx and composite as shown in the README.
2. Export a sprite sheet with node tools/render.mjs ice/frost-nova --sheet for other engines; use the palette option to recolor.
3. Install the Claude Code skill, then ask the agent in plain language to add, export or make effects, for example adding a frost nova or exporting the fire and explosions categories.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-11-29T16:00:59.822270Z meets the total-Star threshold of 1,000.

Recent activity: 2026-11-12 commit Link pixelfx's page on Patch (#13).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/patch-gg/pixelfx/blob/main/README.md)
- [Gallery](https://patch-gg.github.io/pixelfx/)
- [Catalog](https://github.com/patch-gg/pixelfx/blob/main/docs/CATALOG.md)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/patch-gg/pixelfx/commit/5294518ce7c72e48b6100a744596e0acf57f2826) (2026-11-12T08:42:34Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538738&idx=1&sn=b16e91824ec21c44e2fa753ab02f2557&chksm=f9a28bfbced502ed9f5a0b669b3f85cd5477c172b92703b2b0d97da2d16c7b533519a5e62446)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-11-29T16:00:59.822270Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pixelfx",
    "name": "pixelfx",
    "repository": "patch-gg/pixelfx",
    "repo_node_id": "R_kgDOVcsWsA",
    "category": "media",
    "summary": {
      "zh-CN": "内置 244 种代码化像素风动画特效的 JS 库，提供 Node 透明 PNG 精灵表导出脚本（兼容主流游戏引擎）与 Claude Code 特效技能。",
      "en": "JavaScript library of 244 procedural pixel-art animations with a Node sprite-sheet exporter (Aseprite JSON + PNG) and Claude Code skill for game and canvas VFX."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-29T16:00:59.822270Z",
        "en": "2026-11-29T16:00:59.822270Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "244 种代码化像素特效库，附带 Claude Code skill，让 Agent 查找、导出并新建像素特效。",
        "en": "A library of 244 code-based pixel effects with a Claude Code skill that lets agents find, export and create pixel effects."
      },
      "source_url": "https://github.com/patch-gg/pixelfx/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/patch-gg/pixelfx/commit/5294518ce7c72e48b6100a744596e0acf57f2826",
        "occurred_at": "2026-11-12T08:42:34Z",
        "reviewed_at": "2026-11-29T16:00:59.822270Z",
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
        "url": "https://github.com/patch-gg/pixelfx/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538738&idx=1&sn=b16e91824ec21c44e2fa753ab02f2557&chksm=f9a28bfbced502ed9f5a0b669b3f85cd5477c172b92703b2b0d97da2d16c7b533519a5e62446"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk",
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "procedural-pixel-art-vfx",
        "png-spritesheet-aseprite-export",
        "palette-swapping-mirroring",
        "agent-pixel-effect-authoring"
      ],
      "inputs": [
        "source-code",
        "natural-language-prompt"
      ],
      "outputs": [
        "image",
        "json-yaml",
        "source-code"
      ],
      "platforms": [
        "cross-platform",
        "browser",
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "node tools/render.mjs ice/frost-nova --sheet",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "patch-gg/pixelfx",
    "repo_node_id": "R_kgDOVcsWsA",
    "stargazers_count": 9876,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-11-29T16:00:59.822270Z",
    "source_url": "https://api.github.com/repos/patch-gg/pixelfx"
  }
}
```

</details>
