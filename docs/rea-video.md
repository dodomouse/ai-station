# rea-video

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 22865 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:29.319463Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:22.601299Z |

## 中文

`rea-video` 是面向 AI 智能体的 Apache-2.0 开源视频逐镜头逆向拆解与复刻规划工具（CLI 与 Agent Skill），能够逐个镜头鉴定视频画面属于实拍、AI 生成、代码渲染还是混合制作，并给出具体复刻方案。

每次拆片同时产出两套结果：面向人类阅读的图文/复刻报告（`report.html` / PDF），以及面向 AI 智能体分层按需读取以节省 Token 的开放标准包 `VIDEO.md`。仓库原生提供适配 Claude Code、Codex 与 Antigravity 的插件及 `skills/rea-video/SKILL.md` 技能。

### 主要功能

- **逐镜头制作方式鉴证与复刻规划**：分析成片的镜头切分、机位/生成批次与制作路线（实拍、AI 视频、3D/代码渲染或混合），可可选接入视频理解大模型（如 Gemini 或豆包）补充更精细的鉴证与逐镜头反推提示词。
- **双通道结构化产物（`VIDEO.md` + `report.html`/PDF）**：基于 `videomd` 生成分层 `VIDEO.md` 拆片包供智能体低 Token 检索，同时生成结构化 HTML/PDF 人类可读报告。
- **本地多模态音画分析管线**：核心集成 OpenCV 与 ONNX Runtime 人声/配乐/音效分离（UVR MDX-Net 与 BandIt v2），并支持可选本地 OCR（`rapidocr`）及多语种本地语音识别与说话人分离（`sherpa-onnx` SenseVoice + pyannote + 3D-Speaker）。
- **多智能体平台插件与技能一键接入**：包含 `.claude-plugin`、`.codex-plugin`、`.agents` 市场清单与 `npx skills add JuneYaooo/rea-video -g -a antigravity -y` 安装入口。

### 环境要求

- 系统需安装 `ffmpeg` 与 `Python >= 3.10`（核心依赖包括 `numpy`、`opencv-python-headless`、`Pillow`、`PyYAML`、`videomd>=1.2` 与 `onnxruntime>=1.16`）。
- 首次启用音频分离或可选 `[ocr]`、`[asr]` 本地扩展时会自动下载对应的 ONNX 模型权重（如 UVR MDX-Net 约 67 MB、BandIt v2 约 149 MB、SenseVoice 约 160 MB）；如需启用云端 VLM 辅助判断，需自行提供对应端点与 API Key。

### 使用限制

- 在 Python `< 3.13` 环境下手动安装可选 `ocr` 依赖时，`rapidocr-onnxruntime` 可能连带安装带 GUI 的 `opencv-python` 并与 `opencv-python-headless` 冲突（官方 `scripts/install_skill.sh` 会自动清理并重装 headless 版，手动安装需留意）。
- 不接入外部视频大模型（VLM）时也可运行并由具备看图能力的智能体自行复查不确定镜头，但启用 VLM 后才能自动产出更精细的逐镜头逆向提示词。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 确保本机已安装 `ffmpeg` 与 Python 3.10+。
2. 按所用智能体安装插件或技能：
   - Antigravity：`npx skills add JuneYaooo/rea-video -g -a antigravity -y`
   - Claude Code：`claude plugin marketplace add JuneYaooo/rea-video` 后执行 `claude plugin install rea-video@rea-video`
   - Codex：`codex plugin marketplace add JuneYaooo/rea-video` 后执行 `codex plugin add rea-video@rea-video`
3. 在智能体对话中指定本地视频路径触发 `rea-video` CLI 拆片流程，获取 `VIDEO.md` 分层包与 `report.html` / PDF 复刻报告。

### 收录与来源

AI 任务用途已依据官方文档、`pyproject.toml` 与技能定义文件核对。Star 为 2026-12-30T04:01:22.601299Z 的 GitHub API 快照（22865），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-28 · commit](https://github.com/JuneYaooo/rea-video/commit/fc2879f92e7392311aa312bbba2fe5c1a7c30362)（`Give a hanging Gemini listener four minutes`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/README.md)
- [Python 构建清单 / pyproject.toml](https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/pyproject.toml)
- [智能体技能 / Agent Skill (`skills/rea-video/SKILL.md`)](https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/skills/rea-video/SKILL.md)
- [CLI 入口源码 / CLI source (`rea_video/cli.py`)](https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/rea_video/cli.py)
- [官方网站 / Official website](https://www.reavideo.ai/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/JuneYaooo/rea-video)

## English

`rea-video` is an Apache-2.0-licensed video reverse-engineering CLI and coding-agent skill that breaks down any video shot by shot, classifies whether each shot was filmed live, AI-generated, code-rendered, or mixed, and produces an actionable remake plan.

Every breakdown outputs both a human-friendly report (`report.html` / PDF) and a layered [`VIDEO.md`](https://videomd.github.io/videomd/) package designed for AI agents to inspect selectively with minimal token overhead, with ready-to-install plugins/skills for Claude Code, Codex, and Antigravity.

### Features

- **Shot-level production forensics and remake planning**: Identifies shot boundaries, production methods (live action, AI video, 3D/code render, or mixed), and remake workflows, with optional Gemini or Doubao VLM integration for higher accuracy and reverse-engineered per-shot prompts.
- **Dual outputs (`VIDEO.md` + `report.html`/PDF)**: Generates token-efficient layered `VIDEO.md` bundles (`videomd>=1.2`) for AI agents alongside structured HTML and PDF reports for humans.
- **Local audio/visual forensics pipeline**: Uses OpenCV and ONNX Runtime for vocal/music/SFX stem separation (UVR MDX-Net and BandIt v2), with optional `[ocr]` (`rapidocr`) and `[asr]` (`sherpa-onnx` SenseVoice + pyannote diarization + 3D-Speaker) extras.
- **Native agent plugins and skills**: Ships `skills/rea-video/SKILL.md`, `.claude-plugin`, `.codex-plugin`, and `.agents` marketplace definitions.

### Requirements

- `ffmpeg` and `Python >= 3.10` (`numpy`, `opencv-python-headless`, `Pillow`, `PyYAML`, `videomd>=1.2`, `onnxruntime>=1.16`).
- First-run stem separation and optional `[ocr]` / `[asr]` extras download local ONNX model weights automatically; optional cloud VLM enrichment (Gemini or Doubao) requires user-supplied API credentials.

### Limitations

- On Python `< 3.13`, manually installing the `[ocr]` extra (`rapidocr-onnxruntime`) pulls in GUI `opencv-python` alongside `opencv-python-headless` unless cleaned up as handled by `scripts/install_skill.sh`.
- Reverse-engineered shot prompts and VLM-assisted disambiguation require configuring an external video-capable model endpoint, though core breakdowns work without one.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Ensure `ffmpeg` and Python 3.10+ are available on your system.
2. Install the skill or plugin for your coding agent (for example `npx skills add JuneYaooo/rea-video -g -a antigravity -y` for Antigravity, or the documented `claude plugin` / `codex plugin` commands).
3. Ask your agent to break down a local video file (driving the `rea-video` CLI workflow) and inspect the resulting `VIDEO.md` package and `report.html` / PDF report.

### Review and sources

The documented AI task use was reviewed against the official README, `pyproject.toml`, and `skills/rea-video/SKILL.md`. The Star snapshot at 2026-12-30T04:01:22.601299Z records 22865 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-28 · commit](https://github.com/JuneYaooo/rea-video/commit/fc2879f92e7392311aa312bbba2fe5c1a7c30362) (`Give a hanging Gemini listener four minutes`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/README.md)
- [Python 构建清单 / pyproject.toml](https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/pyproject.toml)
- [智能体技能 / Agent Skill (`skills/rea-video/SKILL.md`)](https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/skills/rea-video/SKILL.md)
- [CLI 入口源码 / CLI source (`rea_video/cli.py`)](https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/rea_video/cli.py)
- [官方网站 / Official website](https://www.reavideo.ai/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/JuneYaooo/rea-video)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:29.319463Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rea-video",
    "name": "rea-video",
    "repository": "JuneYaooo/rea-video",
    "repo_node_id": "R_kgDOVcA9Ag",
    "category": "media",
    "summary": {
      "zh-CN": "面向 AI 智能体的开源视频逐镜头逆向拆解 CLI 与 Agent Skill，鉴定实拍/AI 生成/代码渲染制作方式并输出分层 VIDEO.md 包与 HTML/PDF 复刻报告。",
      "en": "Apache-2.0 video reverse-engineering CLI and Agent Skill (`rea-video`) performing shot-by-shot live/AI/code production forensics, audio stem separation, and remake planning into layered VIDEO.md and HTML/PDF reports."
    },
    "alternatives": [
      "video-shotcraft"
    ],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:29.319463Z",
        "en": "2026-12-30T04:01:29.319463Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供专为 Claude Code、Codex 与 Antigravity 等编码智能体设计的 rea-video CLI 与技能插件，逐镜头拆解视频制作方式并产出低 Token 分层 VIDEO.md 格式与复刻指南。",
        "en": "Built specifically for AI agents (Claude Code, Codex, Antigravity) with an installable skill and `rea-video` CLI that decomposes videos shot by shot into layered `VIDEO.md` bundles and remake plans."
      },
      "source_url": "https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/JuneYaooo/rea-video/commit/fc2879f92e7392311aa312bbba2fe5c1a7c30362",
        "occurred_at": "2026-12-28T17:20:07Z",
        "reviewed_at": "2026-12-30T04:01:29.319463Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的提交（Give a hanging Gemini listener four minutes），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub commit (Give a hanging Gemini listener four minutes) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/README.md"
      },
      {
        "title": "Python 构建清单 / pyproject.toml",
        "url": "https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/pyproject.toml"
      },
      {
        "title": "智能体技能 / Agent Skill (skills/rea-video/SKILL.md)",
        "url": "https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/skills/rea-video/SKILL.md"
      },
      {
        "title": "CLI 入口源码 / CLI source (rea_video/cli.py)",
        "url": "https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/rea_video/cli.py"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://www.reavideo.ai/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/JuneYaooo/rea-video"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "shot-by-shot-video-reverse-engineering",
        "live-ai-coded-production-forensics",
        "videomd-layered-agent-breakdown",
        "audio-stem-separation-ocr-asr",
        "html-pdf-remake-planning-report"
      ],
      "inputs": [
        "video",
        "audio"
      ],
      "outputs": [
        "markdown",
        "html-css",
        "pdf-document"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "rea-video",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "JuneYaooo/rea-video",
    "repo_node_id": "R_kgDOVcA9Ag",
    "stargazers_count": 22865,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:22.601299Z",
    "source_url": "https://api.github.com/repos/JuneYaooo/rea-video"
  }
}
```

</details>
