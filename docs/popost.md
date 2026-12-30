# Popost

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PopostAI/popost](https://github.com/PopostAI/popost)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 13326 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:25.392166Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:02:20.008674Z |

## 中文

Popost 是支持 AI 智能体复刻热门社交媒体视频与图文/轮播帖的本地可运行创作工具与 Agent Skill，可将来自全球 10+ 社交平台（包括 Instagram、TikTok、YouTube、X、Threads、LinkedIn、Reddit、Lemon8、小红书、抖音、微信、微博、Bilibili 与快手）的帖子链接转化为可编辑项目。

仓库内置 `skills/popost`（含 `SKILL.md`、CLI 与 TypeScript 模块）、200+ 热门内容模板及基于 React 19 / Vite 的本地画布编辑器（`packages/canvas-editor`），兼容 Codex、Claude Code 等 20+ 智能体环境。

### 主要功能

- 视频与图文双形态复刻：粘贴社交平台帖子链接，即可把热门短视频或多图轮播帖拆解并重制为可二次编辑的本地项目。
- 200+ 模板与智能体技能集成：提供 `skills/popost/SKILL.md`、npm 包 `popost` 与超过 200 套内容模板，适配 Codex、Claude Code 等 20+ 编程智能体。
- 本地可视化画布编辑器：内置 `packages/canvas-editor`（集成 React 19、CodeMirror、`ag-psd`、`html-to-image`、`pdf-lib` 与 `jszip`），支持本地预览、二次排版与多格式导出。

### 环境要求

- Node.js **^20.19 || >=22.12**（TypeScript 5.9 工程）。
- 通过智能体技能路线运行时，需配置兼容的 AI 编码智能体（如 Codex、Claude Code 等）及对应模型或媒体提供方凭据。
- 解析外部社交媒体链接时需具备相应网络访问条件。

### 使用限制

- 抓取与解析第三方社交平台链接受目标平台页面结构、反爬策略或网络连通性影响。
- `package.json` 将许可标记为 `SEE LICENSE IN LICENSE`（仓库附带 `LICENSE` 与 `NOTICE` 文件），商业或分发使用前应核对上游具体条款；许可不决定本目录收录资格。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 准备满足 `^20.19 || >=22.12` 的 Node.js 环境，按 [官方中文文档](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/README.zh-CN.md) 或 [技能定义](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/skills/popost/SKILL.md) 安装 `popost` 技能（或克隆仓库后执行 `npm install`）。
2. 在智能体中输入目标社交平台视频或图文链接进行复刻，或运行 `npm run dev` 启动本地 `canvas-editor`。
3. 基于内置 200+ 模板调整文案、视觉素材与版式后导出成品。

### 收录与来源

AI 时代任务可用性已依据官方中英文 README、`package.json` 与 `skills/popost` 目录核对。Star 为 2026-12-30T04:02:20.008674Z 的 GitHub API 快照（13326），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/PopostAI/popost/commit/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf)（`docs(readme): update WeChat feedback group QR code in README.zh-CN.md`）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/README.md)
- [中文 README / Chinese README](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/README.zh-CN.md)
- [技能入口 / skills/popost/SKILL.md](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/skills/popost/SKILL.md)
- [包配置清单 / package.json](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/package.json)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/PopostAI/popost)

## English

Popost is a locally runnable AI-agent skill, CLI, and canvas editor for remaking viral social videos and image/carousel posts, turning links from 10+ global social platforms (Instagram, TikTok, YouTube, X, Threads, LinkedIn, Reddit, Lemon8, Xiaohongshu, Douyin, WeChat, Weibo, Bilibili, and Kuaishou) into editable projects.

It combines the `skills/popost` package (`SKILL.md` and TypeScript CLI/providers), 200+ ready-to-use viral content templates, and a React 19 / Vite local canvas editor (`packages/canvas-editor`) supporting 20+ coding agents including Codex and Claude Code.

### Features

- Video and carousel post remaking: converts social media post URLs into editable video or multi-slide image projects.
- 200+ templates and multi-agent skill: ships `skills/popost/SKILL.md`, the `popost` npm workspace package, and over 200 templates compatible with 20+ AI agents including Codex and Claude Code.
- Local canvas editor: includes `packages/canvas-editor` built with React 19, Vite, CodeMirror, `ag-psd`, `html-to-image`, `pdf-lib`, and `jszip` for local editing and export.

### Requirements

- Node.js **^20.19 || >=22.12** (TypeScript 5.9 workspace).
- A compatible AI coding agent (such as Codex or Claude Code) and any configured model/provider credentials when driving remakes through the agent skill.
- Network access when fetching external social platform URLs.

### Limitations

- Importing posts from third-party social platforms depends on upstream link availability, platform layout changes, and network reachability.
- `package.json` specifies `"license": "SEE LICENSE IN LICENSE"` (with `LICENSE` and `NOTICE` in the repository); review upstream terms before redistribution or commercial use. Licensing does not determine catalog admission.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install Node.js (`^20.19` or `>=22.12`), then follow the [official README](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/README.md) and [SKILL.md](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/skills/popost/SKILL.md) to install the `popost` skill or clone the repository and run `npm install`.
2. Paste a supported social link into your coding agent to remake a video or image carousel, or start the local editor with `npm run dev`.
3. Customize copy, templates, and layout in the project and export the final assets.

### Review and sources

The documented AI-era task usability was reviewed against the bilingual READMEs, `package.json`, and `skills/popost` structure. The Star snapshot at 2026-12-30T04:02:20.008674Z is 13326, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/PopostAI/popost/commit/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf) (`docs(readme): update WeChat feedback group QR code in README.zh-CN.md`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/README.md)
- [中文 README / Chinese README](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/README.zh-CN.md)
- [技能入口 / skills/popost/SKILL.md](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/skills/popost/SKILL.md)
- [包配置清单 / package.json](https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/package.json)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/PopostAI/popost)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:25.392166Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "popost",
    "name": "Popost",
    "repository": "PopostAI/popost",
    "repo_node_id": "R_kgDOVz_Ziw",
    "category": "media",
    "summary": {
      "zh-CN": "支持 Codex、Claude Code 等 20+ 智能体的热门社交视频与图文轮播复刻工具（Agent Skill、CLI 与本地画布编辑器），可将 TikTok、小红书、YouTube 等 10+ 平台链接结合 200+ 模板转为可编辑项目。",
      "en": "AI agent skill, TypeScript CLI, and local React/Vite canvas editor compatible with 20+ coding agents (including Codex and Claude Code) that remakes links from 10+ social platforms into editable videos and image carousels across 200+ templates."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:25.392166Z",
        "en": "2026-12-30T04:02:25.392166Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过 skills/popost 技能、TypeScript CLI 与本地画布编辑器，让编码智能体将主流社交平台链接解析并重制为可编辑视频与图文轮播项目。",
        "en": "Equips coding agents via skills/popost, a TypeScript CLI, and a local canvas editor to turn social media links into editable video and image-carousel remakes."
      },
      "source_url": "https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PopostAI/popost/commit/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf",
        "occurred_at": "2026-12-29T16:20:09Z",
        "reviewed_at": "2026-12-30T04:02:25.392166Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新中文 README 的仓库提交，证明近三个日历月复核窗口内有维护活动；不代表实机运行验证。",
          "en": "Commit updating README.zh-CN.md establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/README.md"
      },
      {
        "title": "中文 README / Chinese README",
        "url": "https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/README.zh-CN.md"
      },
      {
        "title": "技能入口 / skills/popost/SKILL.md",
        "url": "https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/skills/popost/SKILL.md"
      },
      {
        "title": "包配置清单 / package.json",
        "url": "https://github.com/PopostAI/popost/blob/bc72d2a579e2e2ca436210b9b468f92e12d8a1bf/package.json"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/PopostAI/popost"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "cli",
        "web-ui",
        "js-ts-sdk"
      ],
      "capabilities": [
        "social-link-to-editable-video-and-carousel-remake",
        "template-driven-social-post-generation",
        "interactive-canvas-editor-preview",
        "multi-platform-viral-post-adaptation"
      ],
      "inputs": [
        "url-webpage",
        "natural-language-prompt",
        "image",
        "video",
        "html-css"
      ],
      "outputs": [
        "video",
        "image",
        "pdf-document",
        "html-css"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "windows",
        "browser"
      ],
      "callable_entrypoint": "npm run dev",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "PopostAI/popost",
    "repo_node_id": "R_kgDOVz_Ziw",
    "stargazers_count": 13326,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:20.008674Z",
    "source_url": "https://api.github.com/repos/PopostAI/popost"
  }
}
```

</details>
