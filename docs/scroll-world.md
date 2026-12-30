# scroll-world

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[oso95/scroll-world](https://github.com/oso95/scroll-world)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 12066 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:17.980260Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:02:05.567509Z |

## 中文

`scroll-world` 是面向 Claude Code、Codex 及任意兼容 `SKILL.md` 编码智能体的开源网页生成技能（MIT 许可），可为任意行业或品牌构建“滚动穿越 3D 微缩世界”（fly-through-the-world）沉浸式落地页。

调用该技能时，智能体先访谈梳理品牌视觉、场景序列、是否同步生成原生 `9:16` 移动端竖屏链及预算估算，再生成风格统一的等距微缩景观静态图与首尾帧锁定的无缝镜头穿越视频片段，最后通过无框架依赖的原生 JavaScript 滚动引擎（`scrub-engine.js`）组装成随滚动进度平滑推进的网页。

### 主要功能

- 访谈与预算预确认工作流：先采集行业/卖点、品牌套件（支持从 URL 导入）、场景顺序及移动端选项，并在正式渲染前展示预估额度/费用供用户确认。
- 首尾帧锁定无缝衔接：通过 GPT Image 2（经 Higgsfield 或可选 Codex CLI `image_gen`）生成各场景静帧，并利用首尾帧条件控制（默认经 Monid CLI 调用 Seedance 2.0，或回退至 Higgsfield 上的 Seedance / Kling）生成推进镜头与相邻场景过渡片段，消除切镜跳帧。
- 无框架锁定滚动引擎：配套 `references/scrub-engine.js`、`knockout.py` 与 `index-template.html`，可直接嵌入纯 HTML、Next.js、Vue 或 Python Web 页面，并支持原生 `9:16` 移动端视频链自动切换。

### 环境要求

- 兼容 `SKILL.md` 或 Claude Code 插件机制的智能体环境（支持 Claude Code `/plugin`、`npx skills add oso95/scroll-world` 或手动复制目录）。
- [Monid CLI](https://monid.ai)（配置 API Key 与余额，默认视频链后端）与已登录的 [Higgsfield CLI](https://higgsfield.ai)（`higgsfield auth login`，用于场景静帧及备用视频渲染）；可选配合 Codex CLI 使用内置 `image_gen`。
- 本地需安装 `ffmpeg` / `ffprobe`（抽帧与编码）及含 Pillow 的 Python 3（移动端竖屏画布与透明背景抠图 `knockout.py`）。

### 使用限制

- 强依赖外部付费图像/视频生成云服务（Monid 按片段计费，README 示例 6 场景 1080p 视频链约 27 美元；Higgsfield 消耗账户积分），无法纯离线零成本生成视频素材。
- 仅支持具备精确首尾帧锁定（frame-locking）能力的图生视频模型，否则相邻场景接缝会出现跳变。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在 Claude Code 中执行 `/plugin marketplace add oso95/scroll-world` 与 `/plugin install scroll-world@scroll-world`，或通过 `npx skills add oso95/scroll-world` 安装至 Codex / Cursor 等智能体。
2. 配置并认证 Monid CLI、Higgsfield CLI，确认本机可用 `ffmpeg` / `ffprobe` 与 Python 3 + Pillow。
3. 在智能体中调用 `/scroll-world`（或 `$scroll-world`），完成品牌场景访谈与预算确认后生成可交互的滚动落地页。

### 收录与来源

AI 时代任务可用性已依据官方 README 与 `skills/scroll-world` 引用脚本核对。Star 为 2026-12-30T04:02:05.567509Z 的 GitHub API 快照（12066），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-24 · issue #19](https://github.com/oso95/scroll-world/issues/19)（窗口内 issue 活动）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月内的仓库活动证据，不代表变更已合并或问题已解决。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/README.md)
- [技能入口 / skills/scroll-world/SKILL.md](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/SKILL.md)
- [滚动控制引擎 / scrub-engine.js](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/references/scrub-engine.js)
- [HTML 页面模板 / index-template.html](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/references/index-template.html)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/oso95/scroll-world)

## English

`scroll-world` is an MIT-licensed agent skill for Claude Code, Codex, and any `SKILL.md`-compatible coding agent that turns a brand or industry brief into an immersive, scroll-scrubbed "fly through the world" landing page with continuous camera motion across connected scenes.

When invoked, the skill interviews the user on brand direction, scene order, optional native `9:16` mobile portrait rendering, and estimated render budget, generates isometric diorama stills and frame-locked transition clips, and wires them into a framework-agnostic vanilla-JS scroll engine (`scrub-engine.js`).

### Features

- Guided brief and budget approval: collects brand kit details (or imports from a URL), scene sequence, and portrait-chain preferences, presenting estimated render costs before generating paid media.
- Seamless frame-locked video chaining: synthesizes cohesive diorama stills (GPT Image 2 via Higgsfield or optional Codex CLI `image_gen`) and first/last-frame-conditioned dive-in plus connector clips (Seedance 2.0 via Monid CLI by default, with Seedance/Kling on Higgsfield as fallback).
- Framework-agnostic scrub runtime: delivers `scrub-engine.js`, `knockout.py`, and `index-template.html` that drop into plain HTML, Next.js, Vue, or Python-served apps with optional native `9:16` mobile asset switching.

### Requirements

- A `SKILL.md`-compatible agent or Claude Code plugin support (`/plugin install scroll-world@scroll-world` or `npx skills add oso95/scroll-world`).
- Authenticated [Monid CLI](https://monid.ai) (API key and USD balance for default video-chain rendering) and [Higgsfield CLI](https://higgsfield.ai) (`higgsfield auth login` with credits for stills and fallback video chains); optional Codex CLI.
- Local `ffmpeg` / `ffprobe` and Python 3 with Pillow.

### Limitations

- Depends on paid external generative image and video APIs (Monid pay-per-clip billing—upstream notes ~`$27` for a 6-scene 1080p chain—and/or Higgsfield credits); asset generation cannot run offline for free.
- Seamless transitions rely strictly on image-to-video backends capable of exact first/last-frame conditioning.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install via Claude Code (`/plugin marketplace add oso95/scroll-world` then `/plugin install scroll-world@scroll-world`), via `npx skills add oso95/scroll-world`, or by copying `skills/scroll-world` into your agent's skills directory.
2. Set up Monid CLI, Higgsfield CLI, `ffmpeg` / `ffprobe`, and Python 3 with Pillow.
3. Invoke `/scroll-world` (or `$scroll-world`), approve the proposed scene list and cost estimate, and deploy or embed the resulting scroll-scrubbed landing page.

### Review and sources

The documented AI-era task usability was reviewed against the official README and `skills/scroll-world` reference files. The Star snapshot at 2026-12-30T04:02:05.567509Z is 12066, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-24 · issue #19](https://github.com/oso95/scroll-world/issues/19).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/README.md)
- [技能入口 / skills/scroll-world/SKILL.md](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/SKILL.md)
- [滚动控制引擎 / scrub-engine.js](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/references/scrub-engine.js)
- [HTML 页面模板 / index-template.html](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/references/index-template.html)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/oso95/scroll-world)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:17.980260Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "scroll-world",
    "name": "scroll-world",
    "repository": "oso95/scroll-world",
    "repo_node_id": "R_kgDOTPq93w",
    "category": "development",
    "summary": {
      "zh-CN": "面向 Claude Code 与 Codex 的沉浸式 3D 滚动穿越品牌落地页生成 Agent Skill，自动串联微缩场景生图、首尾帧锁定过渡视频链与无框架原生 JS 滚动引擎。",
      "en": "MIT-licensed agent skill for Claude Code, Codex, and SKILL.md agents that generates scroll-scrubbed fly-through-the-world brand landing pages using AI diorama stills, frame-locked video chains, and a portable vanilla-JS scrub engine."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:17.980260Z",
        "en": "2026-12-30T04:02:17.980260Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为编码智能体提供从品牌访谈、AI 微缩场景与首尾帧锁定视频链生成到原生 JS 滚动驱动网页装配的完整落地页制作技能。",
        "en": "Provides coding agents with a structured SKILL.md pipeline and vanilla-JS scrub engine to generate seamless scroll-driven 3D-world brand landing pages."
      },
      "source_url": "https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/oso95/scroll-world/issues/19",
        "occurred_at": "2026-12-24T23:04:05Z",
        "reviewed_at": "2026-12-30T04:02:17.980260Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #19 在复核窗口内有活动更新，仅用于证明近三个日历月内仓库活跃，不代表问题已解决或实机运行验证。",
          "en": "Activity on issue #19 establishes repository activity within the three-calendar-month review window; it is not runtime validation or proof that an issue was resolved."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/README.md"
      },
      {
        "title": "技能入口 / skills/scroll-world/SKILL.md",
        "url": "https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/SKILL.md"
      },
      {
        "title": "滚动控制引擎 / scrub-engine.js",
        "url": "https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/references/scrub-engine.js"
      },
      {
        "title": "HTML 页面模板 / index-template.html",
        "url": "https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/references/index-template.html"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/oso95/scroll-world"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "scroll-scrubbed-3d-world-landing-page-generation",
        "frame-locked-scene-transition-video-chaining",
        "isometric-diorama-brand-scene-synthesis",
        "framework-agnostic-vanilla-js-scroll-scrubbing"
      ],
      "inputs": [
        "natural-language-prompt",
        "url-webpage",
        "image"
      ],
      "outputs": [
        "html-css",
        "video",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "browser"
      ],
      "callable_entrypoint": "npx skills add oso95/scroll-world",
      "constraints": [
        "requires-api-key",
        "online-service-dependent",
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "oso95/scroll-world",
    "repo_node_id": "R_kgDOTPq93w",
    "stargazers_count": 12066,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:05.567509Z",
    "source_url": "https://api.github.com/repos/oso95/scroll-world"
  }
}
```

</details>
