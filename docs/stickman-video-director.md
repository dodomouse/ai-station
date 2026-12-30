# Stickman Video Director

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 15487 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:00.656450Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:53.972859Z |

## 中文

Stickman Video Director 是面向 Claude Code、Codex 等 AI 编码智能体的开源火柴人动画视频制作技能（MIT 许可），可将任意文本脚本或主题消息转化为带配音、字幕与音效（SFX）的火柴人解说与故事短视频，适用于无真人出镜的 YouTube、Shorts 与 TikTok 频道创作。

仓库以标准 `skills/directing-stickman-videos/SKILL.md` 与 `llms.txt` 组织智能体工作流：用户发送一条创作指令，确认智能体生成的脚本与预览后，即可输出成品动画视频，无需 After Effects 或按月付费的商业视频 SaaS。

### 主要功能

- 端到端智能体导演工作流：围绕“一条消息 → 确认脚本与预览 → 导出成品视频”的交互闭环编排脚本、配音、字幕与音效。
- 20+ 预设视觉风格：内置经典黑白解说（Classic Black & White）、极简手绘线稿（Minimal Line Art）、现代波普（Modern Pop）、彩色手绘（Colorful Hand-Drawn）、史前洞穴故事（Prehistoric Cave）、复古电视（Retro TV）、温馨叙事（Cozy Storytelling）、生存悬疑（Survival Thriller）、历史卡通（Historical Cartoon）等多样风格。
- 标准技能目录与多语文档：提供 `skills/directing-stickman-videos/SKILL.md`、`llms.txt` 及多语种 README 指南。

### 环境要求

- 需要兼容 `SKILL.md` 工作流的 AI 编码智能体宿主（如 Claude Code、Codex 等），对应大模型调用费用由所选模型宿主或提供商决定。
- 本地渲染与合成依赖以仓库 `skills/directing-stickman-videos/SKILL.md` 及官方文档列出的 Python 及音视频工具链为准。

### 使用限制

- 作品质量与节奏依赖智能体宿主模型能力以及用户在“脚本与预览确认”环节的审校。
- 需按所选风格与技能文档准备本地渲染与语音/音效运行环境。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 阅读仓库 [官方 README](https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/README.md) 与 [技能定义文件](https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/skills/directing-stickman-videos/SKILL.md)，将技能目录安装至 Claude Code、Codex 或兼容智能体的技能路径。
2. 在智能体中选择目标火柴人视觉风格（如 `A1`、`B1` 等）并输入视频主题或脚本。
3. 审核生成的分镜脚本与预览画面，确认后导出包含配音、字幕与音效的成片视频。

### 收录与来源

AI 时代任务可用性已依据官方 README、技能路径及 GitHub 元数据核对。Star 为 2026-12-30T04:00:53.972859Z 的 GitHub API 快照（15487），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-28 · commit](https://github.com/doorlessai/stickman-video-director/commit/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88)（`Expand bilingual stickman guides and separate the resource library`，同日发布 [v2026.12.28 release](https://github.com/doorlessai/stickman-video-director/releases/tag/v2026.12.28)）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/README.md)
- [技能入口 / SKILL.md](https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/skills/directing-stickman-videos/SKILL.md)
- [作品展示站点 / Gallery website](https://doorlessai.github.io/stickman-video-director/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/doorlessai/stickman-video-director)

## English

Stickman Video Director is an MIT-licensed AI agent skill (for Claude Code, Codex, and compatible coding agents) that turns prompts or scripts into animated stickman videos complete with voiceover, captions, and sound effects (SFX) for faceless YouTube, Shorts, and TikTok channels.

Packaged around `skills/directing-stickman-videos/SKILL.md` and `llms.txt`, it guides agents through a single-message workflow—drafting and approving the script and preview before rendering the finished stickman animation locally without proprietary video SaaS subscriptions.

### Features

- End-to-end agent video workflow: orchestrates script writing, preview approval, voiceover narration, captions, and sound effects into a finished video from a single prompt.
- 20+ visual styles: includes Classic Black & White (`A1`), Minimal Line Art (`B1`), Modern Pop (`A2`), Colorful Hand-Drawn (`B2`), Prehistoric Cave (`A3`), Retro TV (`B3`), Cozy Storytelling (`A4`), Survival Thriller (`B4`), Historical Cartoon (`A5`), and additional presets.
- Agent-ready skill layout: ships `skills/directing-stickman-videos/SKILL.md`, `llms.txt`, visual assets, and multilingual documentation.

### Requirements

- A `SKILL.md`-compatible AI coding agent (such as Claude Code or Codex); LLM usage or subscription costs depend on the chosen agent provider.
- Local Python and media rendering dependencies as specified in `skills/directing-stickman-videos/SKILL.md` and the upstream quickstart guide.

### Limitations

- Generated scripts, pacing, and scene previews still require human review and approval before final video export.
- Local rendering, voiceover, and SFX tools must be configured according to the skill instructions.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Follow the [official README](https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/README.md) and [skill definition](https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/skills/directing-stickman-videos/SKILL.md) to install `skills/directing-stickman-videos` into Claude Code, Codex, or another compatible agent.
2. Send your agent a topic or script along with a chosen stickman style preset.
3. Approve the generated script and preview to render the final narrated video.

### Review and sources

The documented AI-era task usability was reviewed against the official README, skill layout, and GitHub metadata. The Star snapshot at 2026-12-30T04:00:53.972859Z is 15487, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-28 · commit](https://github.com/doorlessai/stickman-video-director/commit/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88) (`Expand bilingual stickman guides and separate the resource library`, alongside [release v2026.12.28](https://github.com/doorlessai/stickman-video-director/releases/tag/v2026.12.28)).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/README.md)
- [技能入口 / SKILL.md](https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/skills/directing-stickman-videos/SKILL.md)
- [作品展示站点 / Gallery website](https://doorlessai.github.io/stickman-video-director/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/doorlessai/stickman-video-director)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:00.656450Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "stickman-video-director",
    "name": "Stickman Video Director",
    "repository": "doorlessai/stickman-video-director",
    "repo_node_id": "R_kgDOTsMWpQ",
    "category": "media",
    "summary": {
      "zh-CN": "面向 Claude Code 与 Codex 的开源火柴人动画短视频制作 Agent Skill，支持 20+ 视觉风格，将文本脚本或主题自动编排为含配音、字幕与音效的成品动画视频。",
      "en": "MIT-licensed AI agent skill for Claude Code, Codex, and compatible coding agents that turns prompts or scripts into animated stickman videos across 20+ styles with voiceover, captions, and sound effects."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:00.656450Z",
        "en": "2026-12-30T04:01:00.656450Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "以标准 SKILL.md 为编码智能体提供从脚本确认、画面预览到配音字幕音效合成的火柴人解说与故事视频自动化制作流程。",
        "en": "Provides a SKILL.md workflow enabling AI coding agents to direct, preview, voice, caption, and export multi-style animated stickman videos from user scripts."
      },
      "source_url": "https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/doorlessai/stickman-video-director/commit/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88",
        "occurred_at": "2026-12-28T10:02:20Z",
        "reviewed_at": "2026-12-30T04:01:00.656450Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "扩充双语指南并拆分资源库的仓库提交，证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "Commit expanding bilingual guides and separating the resource library establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/README.md"
      },
      {
        "title": "技能入口 / SKILL.md",
        "url": "https://github.com/doorlessai/stickman-video-director/blob/a51dfdf12ddbdf48eae3a9bed0aaaccbf0b2bb88/skills/directing-stickman-videos/SKILL.md"
      },
      {
        "title": "作品展示站点 / Gallery website",
        "url": "https://doorlessai.github.io/stickman-video-director/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/doorlessai/stickman-video-director"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "script-to-stickman-animation-direction",
        "multi-style-faceless-video-production",
        "voiceover-caption-and-sfx-assembly",
        "interactive-script-and-preview-approval"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "video",
        "audio",
        "subtitle-srt"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "doorlessai/stickman-video-director",
    "repo_node_id": "R_kgDOTsMWpQ",
    "stargazers_count": 15487,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:53.972859Z",
    "source_url": "https://api.github.com/repos/doorlessai/stickman-video-director"
  }
}
```

</details>
