# Motion Design Skill

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 5009 |
| 评估时间 / Evaluated at | 2026-12-25T08:35:00Z |

## 中文

Motion Design Skill 是由 LottieFiles 开源的通用动效设计原则与编排技能（MIT 许可），面向 Claude Code、Codex、Cursor、GitHub Copilot 等 40 余种支持 `skills.sh` 的 AI 编程智能体。

它采用技术栈无关的“动效导演”决策框架，在智能体编写 CSS、Framer Motion、GSAP、Lottie 或 Spring 动画代码前，提供时长与缓动曲线速查表、错落入场（staggered entrances）编排、节奏与情绪映射、微交互状态反馈及动效质量检查清单。

### 主要功能

- 8 步动效决策核心（`SKILL.md`）：定义 4 种品牌动效性格原型、时长与缓动曲线选择规则、属性通信指南及质量门禁。
- 动效导演理论模块（`director/`）：涵盖针对 UI 改编的迪士尼 12 条动画原则、情绪到运动的映射、多元素编排、微叙事结构与无障碍/平台适配。
- 常用交互配方（`patterns/`）：提供入场与退场、状态反馈（加载、成功、错误、悬停）、环境循环动效及多元素错落序列的可复用模式。
- 速查与排障参考（`reference/`）：内置缓动时间表、属性选择表、评估检查单以及常见“机械感/拖沓感”动画异味修复指南。

### 环境要求

- Node.js / `npx`（用于执行 `npx skills add LottieFiles/motion-design-skill`）以及兼容 Agent Skills 的编码智能体。
- 生成前端或动画代码无需额外服务；若需直接由智能体导出渲染好的 MP4、GIF、WebM、dotLottie 或 Lottie JSON 文件，官方 README 指引连接可选的 LottieFiles Creator MCP 远程端点（`https://creator.mcp.lottiefiles.com/mcp`）。

### 使用限制

- 本仓库为纯 Markdown 规则、编排配方与检查清单（位于 `skills/motion-design/`），自身不包含本地渲染引擎或视频编码器。
- 如需直接产出 MP4 / dotLottie 等渲染文件，需配合宿主项目自身的渲染工具链，或额外配置外部托管的 LottieFiles Creator MCP 服务。
- 本次为文档复核，未在本地安装或运行上游项目，不构成实机验证。

### 开始使用

1. 运行 `npx skills add LottieFiles/motion-design-skill` 将动效设计技能安装到当前智能体环境。
2. 在编写或审查 UI 动效、微交互状态切换或仪表盘错落入场动画时，直接向智能体描述交互意图（例如多卡片分层入场或按钮状态过渡）。
3. 如需智能体直接生成并导出 Lottie JSON、dotLottie 或 MP4 文件，可按 README 说明为 Claude Code、Codex 或 Cursor 配置 `creator-mcp` 远程 MCP 服务。

### 收录与来源

AI 时代任务可用性已依据官方 README 与 GitHub 仓库元数据核对。Star 为 2026-12-25T08:33:30Z 的 GitHub API 快照，数值 5009，达到总 Star ≥ 1,000 准入条件。近期活动：[2026-11-19 · commit](https://github.com/LottieFiles/motion-design-skill/commit/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb)（PR #7）。发现渠道包含 X 动效开源工具整理帖（2026-12-20）。本次为文档复核，未在本地安装或运行上游项目；所引提交仅证明复核窗口内有维护活动，不代表实机验证。仓库采用 MIT 许可，许可不作为准入条件。

- [Official README](https://github.com/LottieFiles/motion-design-skill/blob/main/README.md)
- [Creator MCP documentation](https://docs.lottiefiles.com/en/creator-mcp)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

## English

Motion Design Skill is an open-source (MIT-licensed), implementation-agnostic motion-design rules and choreography skill by LottieFiles for AI coding agents (`npx skills add LottieFiles/motion-design-skill`), supporting 40+ agents including Claude Code, Codex, Cursor, and GitHub Copilot.

It teaches coding agents to plan timing, easing curves, staggered entrances, pacing, emotional intent, and micro-interaction feedback before authoring animation code across CSS, Framer Motion, GSAP, Lottie, Spring, or other animation systems.

### Features

- Core 8-step checklist (`SKILL.md`): provides four motion personality archetypes, duration and easing lookup rules, property selection guidance, and quality guardrails.
- Motion director framework (`director/`): covers UI-adapted Disney's 12 animation principles, emotion-to-motion mapping, multi-element choreography, micro-story structure, and accessibility/platform adaptation.
- Ready-to-use recipes (`patterns/`): structured patterns for entrance/exit transitions, state feedback (loading, success, error, hover), ambient looping motion, and staggered sequences.
- Lookup and troubleshooting tables (`reference/`): timing/easing tables, property communication guides, evaluation checklists, and fixes for common animation smells.

### Requirements

- Node.js / `npx` (`npx skills add LottieFiles/motion-design-skill`) and a skill-compatible coding agent.
- No extra service is needed to author or review animation code; exporting rendered MP4, GIF, WebM, dotLottie, or Lottie JSON files via MCP optionally connects to LottieFiles' hosted Creator MCP (`https://creator.mcp.lottiefiles.com/mcp`).

### Limitations

- The repository ships Markdown skill instructions, patterns, and lookup tables (`skills/motion-design/`) rather than a local rendering runtime or video encoder.
- Producing rendered MP4 or dotLottie artifacts requires either pairing the generated animation code with your own app/video toolchain or connecting the external hosted Creator MCP endpoint.
- This is a documentation review; the upstream software was not installed or run locally, so it does not constitute runtime validation.

### Getting started

1. Install the skill with `npx skills add LottieFiles/motion-design-skill`.
2. Ask your coding agent to design or review UI transitions, micro-interactions, loading/success/error state feedback, or multi-element staggered entrances.
3. Optionally register `https://creator.mcp.lottiefiles.com/mcp` in Claude Code, Codex, or Cursor if you want the agent to export rendered Lottie or video files through Creator MCP.

### Review and sources

The documented AI-era task utility was reviewed against the official README and GitHub repository metadata. The Star snapshot at 2026-12-25T08:33:30Z is 5009, meeting the total-Star threshold of 1,000. Recent activity: [2026-11-19 · commit](https://github.com/LottieFiles/motion-design-skill/commit/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb) (PR #7). Discovered via a 2026-12-20 X roundup of open-source motion tools. This is a documentation review; the upstream software was not installed or run locally. The cited commit establishes activity within the review window, not runtime validation. Upstream uses the MIT license; licensing is not an admission criterion.

- [Official README](https://github.com/LottieFiles/motion-design-skill/blob/main/README.md)
- [Creator MCP documentation](https://docs.lottiefiles.com/en/creator-mcp)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

## Review evidence

本次依据 GitHub 官方仓库文档、API 快照与公开线索复核，未在本地安装或运行上游项目。

Reviewed against official GitHub repository documentation, API snapshot, and public discovery post; upstream software was not installed or run locally.

- [GitHub activity](https://github.com/LottieFiles/motion-design-skill/commit/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb) (2026-11-19T09:52:19Z)
- [Official README](https://github.com/LottieFiles/motion-design-skill/blob/main/README.md)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T08:35:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "motion-design-skill",
    "name": "Motion Design Skill",
    "repository": "LottieFiles/motion-design-skill",
    "repo_node_id": "R_kgDORlCGJw",
    "category": "media",
    "summary": {
      "zh-CN": "LottieFiles 开源的编程智能体动效设计技能，提供缓动曲线、错落入场与微交互规范，适配 CSS、GSAP 与 Lottie。",
      "en": "LottieFiles' open-source Agent Skill guiding coding agents on easing curves, staggered entrances, pacing, and micro-interactions across CSS, GSAP, and Lottie."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T08:35:00Z",
        "en": "2026-12-25T08:35:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过 npx skills add LottieFiles/motion-design-skill 向 40+ 编码智能体注入 8 步动效决策清单、缓动时长表与多元素编排模式，提升生成 UI 与动画代码的质量。",
        "en": "Installs via npx skills add LottieFiles/motion-design-skill across 40+ coding agents, providing an 8-step decision framework, timing/easing tables, and choreography patterns for animation code generation."
      },
      "source_url": "https://github.com/LottieFiles/motion-design-skill/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/LottieFiles/motion-design-skill/commit/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb",
        "occurred_at": "2026-11-19T09:52:19Z",
        "reviewed_at": "2026-12-25T08:35:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的具体合并提交（PR #7），证明近三个日历月复核窗口内存在维护活动；不代表实机运行验证。",
          "en": "A specific GitHub merge commit (PR #7) establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/LottieFiles/motion-design-skill/blob/main/README.md"
      },
      {
        "title": "Creator MCP documentation",
        "url": "https://docs.lottiefiles.com/en/creator-mcp"
      },
      {
        "title": "Discovery post (X)",
        "url": "https://x.com/wuyi_ai/status/2134535268153852140"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "ui-motion-choreography-rules",
        "easing-curve-duration-selection",
        "staggered-entrance-transitions",
        "micro-interaction-feedback-patterns"
      ],
      "inputs": [
        "natural-language-prompt",
        "html-css",
        "source-code"
      ],
      "outputs": [
        "source-code",
        "html-css",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "browser"
      ],
      "callable_entrypoint": "npx skills add LottieFiles/motion-design-skill",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "LottieFiles/motion-design-skill",
    "repo_node_id": "R_kgDORlCGJw",
    "stargazers_count": 5009,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T08:33:30Z",
    "source_url": "https://api.github.com/repos/LottieFiles/motion-design-skill"
  }
}
```

</details>
