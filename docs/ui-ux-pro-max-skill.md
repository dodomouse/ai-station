# UI UX Pro Max

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 170348 |
| 评估时间 / Evaluated at | 2026-12-25T04:00:09.698304Z |

## 中文

UI UX Pro Max 是面向 AI 编程助手的设计技能，为跨多个平台与框架构建 UI/UX 提供设计情报与规则检索。它把风格、配色、字体与行业规则整理为可供助手检索的数据，帮助助手输出更一致的界面方案。

v2.0 的核心是设计系统生成器：分析项目需求后给出版式模式、视觉风格、配色、字体搭配、关键效果、反模式与交付前检查清单，供 AI 助手按规则实施界面。

### 主要功能

- 提供 80 种可检索 UI 风格（其中 51 种为常规推荐 active）、194 个行业配色、74 组字体搭配、25 种图表类型，以及 22 个技术栈指南（含 React、Next.js、Vue、SwiftUI、Flutter、HTML+Tailwind、shadcn/ui 等）。
- 内置 194 条行业推理规则与 141 条 UX 指南，使用 BM25 排序按产品类型、风格优先级和反模式生成定制设计系统。
- 覆盖弹性文本、紧凑标签、可见焦点、无障碍与降级动效等生产细节，并给出响应式宽度与对比度检查项。
- 可通过 Claude Code 插件市场、`.agents/plugins/marketplace.json` 或 `uipro` CLI 安装到 Claude Code、Cursor、Codex、Gemini CLI、CodeBuddy 等多种 AI 编程助手。

### 环境要求

- 必需：技能本体为规则数据与检索脚本，未要求单独下载模型权重；README 标注 Python 3.x。推荐的 `uipro` 安装方式通过 npm 包 `ui-ux-pro-max-cli` 分发，因此安装阶段需要 Node.js 与 npm。
- 凭据：技能本身不要求单独 API 密钥；设计与代码生成由所选宿主 AI 助手执行，其登录或 API 凭据按所选助手自行配置。
- 可选：`--ai all` 会安装到全部受支持助手，通常只需按所用助手选一项；`--global` 安装到用户目录供所有项目使用。品牌设计、Logo、企业识别、演示文稿、自定义图标与 AI 图像素材生成属于 README 所述的 Premium 版本，不在本开源仓库内。

### 使用限制

- 本仓库为开源 Basic 版本，仅包含核心 UI/UX 情报与 CLI 设计系统生成；Premium 的品牌识别、Logo、CIP、横幅、幻灯片、自定义图标、AI 图像资产生成、企业级 Design Token 架构与优先支持另行提供。
- 80 种可检索风格中 51 种为 active，29 种为 supplemental（仅在明确指定变体或体系意图时返回），9 种已弃用且不参与常规排名；落地页版式另存于 34 个模式数据集。
- 性能与无障碍标注为条件性风险提示，仍需按实际项目验证；标题平滑换行属于渐进增强，不能保证特定词固定在末行。
- 本次为文档复核，未安装或运行上游技能，也未验证生成结果。

### 开始使用

1. 基础安装：`npm install -g ui-ux-pro-max-cli`。注意包名为 `ui-ux-pro-max-cli`，命令为 `uipro`；旧版 `uipro-cli` 已过时。
2. 在项目目录按所用助手初始化，例如 `uipro init --ai claude`（也可选 cursor、codex、gemini、codebuddy 等，或加 `--global` 安装到用户目录）。
3. 或在 Claude Code 中执行 `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` 与 `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`，随后在对话中调用该技能。

### 收录与来源

Star 快照 170348（2026-12-25T04:00:09.698304Z），达到总量 ≥1,000 条件。近期活动：[2026-12-25 · commit](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commit/b3e87f8afed9e67261a0b35991abff1385977e13)（修复设计系统中中文脚本优先于区域字体默认值的问题）。AI 任务用途依据官方 README 核对，帮助 AI 助手完成界面设计与实现。许可不作为本次准入条件。

- [Official README](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.md)
- [Styles taxonomy](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/styles.csv)
- [IME-safe Enter shortcuts](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/docs/ime-composition.md)

## English

UI UX Pro Max is an AI coding-agent skill that provides design intelligence for building professional UI/UX across platforms and frameworks. It organizes styles, palettes, typography, and industry rules into searchable data an assistant can consult when implementing interfaces.

The flagship v2.0 feature is the Design System Generator: it analyzes project requirements and outputs a layout pattern, visual style, color palette, typography pairing, key effects, anti-patterns, and a pre-delivery checklist for the agent to follow.

### Features

- Offers 80 searchable UI styles (51 active for normal recommendations), 194 color palettes, 74 font pairings, 25 chart types, and guidance for 22 tech stacks including React, Next.js, Vue, SwiftUI, Flutter, HTML+Tailwind, and shadcn/ui.
- Includes 194 industry reasoning rules and 141 UX guidelines; uses BM25 ranking to produce a tailored design system from product type, style priorities, and anti-patterns.
- Covers production details such as resilient text, compact labels, visible focus, accessibility, reduced motion, and responsive/contrast checklists.
- Installs into Claude Code, Cursor, Codex, Gemini CLI, CodeBuddy, and other assistants via the Claude plugin marketplace, `.agents/plugins/marketplace.json`, or the `uipro` CLI.

### Requirements

- Required: the skill ships rule data and search scripts with no separate model weights to download. The README labels Python 3.x. The recommended `uipro` installer is distributed as the npm package `ui-ux-pro-max-cli`, so installation needs Node.js and npm.
- Credentials: the skill itself requires no separate API key. Design and code generation are performed by the host AI assistant, whose login or API credentials are configured for the chosen assistant alone.
- Optional: `--ai all` installs for every supported assistant, while one `--ai` target is normally sufficient; `--global` installs for all projects. Brand identity, logos, corporate identity programs, presentation slides, custom iconography, and AI image asset generation belong to the separate Premium tier described in the README, not this repository.

### Limitations

- This repository is the open-source Basic version with core UI/UX intelligence and CLI design-system generation. Premium brand identity, logos, CIP, banners, slides, iconography, AI image assets, enterprise design-token architecture, and priority support are offered separately.
- Of the 80 searchable styles, 51 are active, 29 are supplemental (returned only for explicit variant or system intent), and 9 are deprecated and excluded from normal ranking. Landing-page structures live in a separate 34-pattern dataset.
- Performance and accessibility annotations are conditional risk notes that still require verification in the target project. Balanced heading wrapping is a progressive enhancement and does not guarantee a specific word stays on the last line.
- This is a documentation review; the upstream skill was not installed or run, and generated output was not validated.

### Getting started

1. Install the CLI (base install): `npm install -g ui-ux-pro-max-cli`. The package `ui-ux-pro-max-cli` provides the `uipro` command; older `uipro-cli` releases are stale.
2. In your project, initialize for your chosen assistant, for example `uipro init --ai claude` (or cursor, codex, gemini, codebuddy, etc.; add `--global` to install for all projects).
3. Alternatively, in Claude Code run `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` followed by `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`, then invoke the skill in the conversation.

### Review and sources

Star snapshot 170348 at 2026-12-25T04:00:09.698304Z meets the total-Star threshold of 1,000. Recent activity: [2026-12-25 · commit](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commit/b3e87f8afed9e67261a0b35991abff1385977e13) (honor explicit Chinese scripts before regional font defaults). The documented AI task use was reviewed against the official README. Licensing is not an admission criterion.

- [Official README](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.md)
- [Styles taxonomy](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/styles.csv)
- [IME-safe Enter shortcuts](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/docs/ime-composition.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commit/b3e87f8afed9e67261a0b35991abff1385977e13) (2026-12-25T01:04:51Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T04:00:09.698304Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ui-ux-pro-max-skill",
    "name": "UI UX Pro Max",
    "repository": "nextlevelbuilder/ui-ux-pro-max-skill",
    "repo_node_id": "R_kgDOQfttOw",
    "category": "development",
    "summary": {
      "zh-CN": "面向 AI 编程助手的 UI/UX 设计技能，提供风格、配色、字体与行业规则检索及设计系统生成，指导助手完成界面设计与实现。",
      "en": "An AI coding-agent skill providing UI/UX design intelligence, searchable style and palette data, and design-system generation for building interfaces."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T04:00:09.698304Z",
        "en": "2026-12-25T04:00:09.698304Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向 AI 编程助手的 UI/UX 设计技能，提供风格、配色、字体与行业规则检索及设计系统生成，指导助手完成界面设计与实现。",
        "en": "An AI coding-agent skill providing UI/UX design intelligence, searchable style and palette data, and design-system generation for building interfaces."
      },
      "source_url": "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commit/b3e87f8afed9e67261a0b35991abff1385977e13",
        "occurred_at": "2026-12-25T01:04:51Z",
        "reviewed_at": "2026-12-25T04:00:09.698304Z",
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
        "url": "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "bm25-ui-style-palette-search",
        "design-system-spec-generation",
        "multi-framework-ux-guidelines",
        "accessibility-responsive-checklists"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "markdown",
        "html-css",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "uipro init",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "nextlevelbuilder/ui-ux-pro-max-skill",
    "repo_node_id": "R_kgDOQfttOw",
    "stargazers_count": 170348,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T04:00:09.698304Z",
    "source_url": "https://api.github.com/repos/nextlevelbuilder/ui-ux-pro-max-skill"
  }
}
```

</details>
